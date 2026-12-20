#!/usr/bin/env python3
"""Validate the multi-tab KodeFood .drawio architecture deck.

Checks performed:
1. Expected file set (kodefood-architecture-evolution.drawio + README.md).
2. Well-formed XML with <mxfile> -> <diagram> -> <mxGraphModel> -> <root> and cells 0 & 1.
3. Expected 5 evolution tabs + 4 reference tabs in exact order.
4. Unique mxCell IDs and valid parent / source / target references per tab.
5. Positive width and height on every vertex <mxGeometry>.
6. Child-within-parent bounds check for vertices inside containers.
7. Official draw.io AWS4 stencil validation (mxgraph.aws4.*).
8. Style safety check (rejects raw ';base64' inside data:image/svg+xml styles).
9. Sibling bounding-box overlap detection within the same parent container.
10. Security guardrail (no 12-digit AWS account IDs or AKIA keys committed).
"""
from __future__ import annotations

import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

EXPECTED_FILES = (
    "kodefood-architecture-evolution.drawio",
    "README.md",
)

EXPECTED_TABS = (
    "01 - Portal (Manual)",
    "02 - Intro to AWS Batch",
    "03 - Add Amazon S3",
    "04 - Model Container & ECR",
    "05 - Batch GPU (Final)",
    "Ref 01 - AWS Batch Anatomy",
    "Ref 02 - Lifecycle & Patterns",
    "Ref 03 - S3 Intermediate Layer",
    "Ref 04 - ML Container to ECR",
)

ALLOWED_RES_ICONS = {
    "batch",
    "s3",
    "bucket",
    "ecr",
    "ec2",
    "ecs",
    "fargate",
    "eks",
    "cloudwatch",
    "iam",
    "vpc",
    "instance2",
}

ALLOWED_GR_ICONS = {
    "group_aws_cloud_alt",
    "group_region",
    "group_vpc",
    "group_subnet",
    "group_security_group",
}

ACCOUNT_ARN_RE = re.compile(r"arn:aws:[^:\s\"']*:[^:\s\"']*:\d{12}")
ACCOUNT_ECR_RE = re.compile(r"\b\d{12}\.dkr\.ecr\.")
AWS_KEY_RE = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
RES_ICON_RE = re.compile(r"resIcon=mxgraph\.aws4\.([a-zA-Z0-9_]+)")
GR_ICON_RE = re.compile(r"grIcon=mxgraph\.aws4\.([a-zA-Z0-9_]+)")
HTML_TAG_RE = re.compile(r"<[^>]+>")


def _parse_style(style: str) -> dict[str, str]:
    pairs: dict[str, str] = {}
    for token in style.split(";"):
        if not token:
            continue
        if "=" in token:
            k, v = token.split("=", 1)
            pairs[k] = v
        else:
            pairs[token] = "1"
    return pairs


def _boxes_overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> bool:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah


def _visible_chars(raw_value: str) -> int:
    text = HTML_TAG_RE.sub(" ", html.unescape(raw_value))
    return len(" ".join(text.split()))


def validate_deck(path: Path) -> tuple[list[str], list[tuple[str, str, int, int, int]]]:
    """Return (errors, [(tab_name, status, nodes, edges, chars), ...])."""
    errors: list[str] = []
    tab_rows: list[tuple[str, str, int, int, int]] = []
    raw_text = path.read_text(encoding="utf-8")

    # 10. Security guardrail
    if ACCOUNT_ARN_RE.search(raw_text) or ACCOUNT_ECR_RE.search(raw_text):
        errors.append("Security guardrail: found 12-digit AWS account ID in ARN or ECR URI (use <account-id>).")
    if AWS_KEY_RE.search(raw_text):
        errors.append("Security guardrail: found AKIA AWS access key literal.")

    # 2. Well-formed XML
    try:
        root_xml = ET.fromstring(raw_text)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"], tab_rows

    if root_xml.tag != "mxfile":
        return [f"Root tag must be <mxfile>, found <{root_xml.tag}>."], tab_rows

    diagrams = root_xml.findall("diagram")
    actual_tabs = tuple(d.get("name", "<unnamed>") for d in diagrams)
    if actual_tabs != EXPECTED_TABS:
        errors.append(f"Expected tabs {list(EXPECTED_TABS)}, found {list(actual_tabs)}.")

    for diagram in diagrams:
        diag_name = diagram.get("name", "<unnamed>")
        tab_errors: list[str] = []
        model = diagram.find("mxGraphModel")
        if model is None:
            tab_errors.append(f"[{diag_name}] Missing <mxGraphModel>.")
            errors.extend(tab_errors)
            tab_rows.append((diag_name, "FAIL", 0, 0, 0))
            continue
        graph_root = model.find("root")
        if graph_root is None:
            tab_errors.append(f"[{diag_name}] Missing <root>.")
            errors.extend(tab_errors)
            tab_rows.append((diag_name, "FAIL", 0, 0, 0))
            continue

        cells = graph_root.findall("mxCell")
        seen_ids: set[str] = set()
        cell_map: dict[str, ET.Element] = {}

        for cell in cells:
            cid = cell.get("id")
            if not cid:
                tab_errors.append(f"[{diag_name}] Found <mxCell> without id attribute.")
                continue
            if cid in seen_ids:
                tab_errors.append(f"[{diag_name}] Duplicate mxCell id '{cid}'.")
            seen_ids.add(cid)
            cell_map[cid] = cell

        if "0" not in seen_ids or "1" not in seen_ids:
            tab_errors.append(f"[{diag_name}] Root cells id='0' and id='1' are required.")

        # Record vertex geometries for bounds and overlap checks
        geom_map: dict[str, tuple[float, float, float, float]] = {}
        siblings_by_parent: dict[str, list[tuple[str, tuple[float, float, float, float]]]] = {}
        nodes = 0
        edges = 0
        chars = 0

        for cid, cell in cell_map.items():
            if cid in {"0", "1"}:
                continue

            parent_id = cell.get("parent")
            if not parent_id or parent_id not in cell_map:
                tab_errors.append(f"[{diag_name}] Cell '{cid}' has missing/invalid parent '{parent_id}'.")

            is_vertex = cell.get("vertex") == "1"
            is_edge = cell.get("edge") == "1"
            style = cell.get("style", "")
            style_map = _parse_style(style)

            # 8. Style safety check
            if "image=data:image/svg+xml;base64" in style:
                tab_errors.append(
                    f"[{diag_name}] Cell '{cid}' uses ';base64' in SVG data URI; use URL-encoded SVG instead."
                )

            # 7. AWS4 stencil validation
            for match in RES_ICON_RE.finditer(style):
                icon_name = match.group(1)
                if icon_name not in ALLOWED_RES_ICONS:
                    tab_errors.append(f"[{diag_name}] Cell '{cid}' uses unverified AWS4 resIcon '{icon_name}'.")
            for match in GR_ICON_RE.finditer(style):
                gr_name = match.group(1)
                if gr_name not in ALLOWED_GR_ICONS:
                    tab_errors.append(f"[{diag_name}] Cell '{cid}' uses unverified AWS4 grIcon '{gr_name}'.")

            raw_val = cell.get("value", "")
            if raw_val.strip():
                chars += _visible_chars(raw_val)

            if is_edge:
                edges += 1
                src = cell.get("source")
                tgt = cell.get("target")
                if src and src not in cell_map:
                    tab_errors.append(f"[{diag_name}] Edge '{cid}' references missing source '{src}'.")
                if tgt and tgt not in cell_map:
                    tab_errors.append(f"[{diag_name}] Edge '{cid}' references missing target '{tgt}'.")

            if is_vertex:
                nodes += 1
                geom = cell.find("mxGeometry")
                if geom is None:
                    tab_errors.append(f"[{diag_name}] Vertex '{cid}' missing <mxGeometry>.")
                    continue
                try:
                    x = float(geom.get("x", "0"))
                    y = float(geom.get("y", "0"))
                    w = float(geom.get("width", "0"))
                    h = float(geom.get("height", "0"))
                except ValueError:
                    tab_errors.append(f"[{diag_name}] Vertex '{cid}' has non-numeric geometry attributes.")
                    continue
                if w <= 0 or h <= 0:
                    tab_errors.append(f"[{diag_name}] Vertex '{cid}' must have positive width/height (got {w}x{h}).")
                    continue

                geom_map[cid] = (x, y, w, h)
                is_container = style_map.get("container") == "1"
                is_badge = cid.startswith("badge_")
                if not is_container and not is_badge and parent_id:
                    siblings_by_parent.setdefault(parent_id, []).append((cid, (x, y, w, h)))

        # 6. Child-within-parent bounds check
        for cid, (x, y, w, h) in geom_map.items():
            parent_id = cell_map[cid].get("parent")
            if not parent_id or parent_id in {"0", "1"} or parent_id not in geom_map:
                continue
            _, _, pw, ph = geom_map[parent_id]
            top_slack = 12.0 if cid.startswith("badge_") else 0.0
            if x < 0 or y < -top_slack or x + w > pw or y + h > ph:
                tab_errors.append(
                    f"[{diag_name}] Bounds violation: '{cid}' ({x},{y},{w},{h}) "
                    f"exceeds parent '{parent_id}' ({pw}x{ph})."
                )

        # 9. Sibling overlap detection
        for parent_id, items in siblings_by_parent.items():
            for idx in range(len(items)):
                cid_a, box_a = items[idx]
                for jdx in range(idx + 1, len(items)):
                    cid_b, box_b = items[jdx]
                    if _boxes_overlap(box_a, box_b):
                        tab_errors.append(
                            f"[{diag_name}] Sibling overlap under parent '{parent_id}': "
                            f"'{cid_a}' {box_a} overlaps '{cid_b}' {box_b}."
                        )

        status = "PASS" if not tab_errors else "FAIL"
        tab_rows.append((diag_name, status, nodes, edges, chars))
        errors.extend(tab_errors)

    return errors, tab_rows


def main() -> int:
    diagrams_dir = Path(__file__).resolve().parent.parent
    actual_drawio = sorted(p.name for p in diagrams_dir.glob("*.drawio"))
    expected_drawio = [name for name in EXPECTED_FILES if name.endswith(".drawio")]

    if actual_drawio != expected_drawio:
        print(f"Expected .drawio files {expected_drawio}, found {actual_drawio}")
        return 1

    deck_path = diagrams_dir / expected_drawio[0]
    errors, tab_rows = validate_deck(deck_path)

    print(f"File: {deck_path.name}")
    print(f"{'Tab':<28} {'Status':<8} {'Nodes':>5} {'Edges':>5} {'Chars':>6}")
    print("-" * 56)
    for tab_name, status, nodes, edges, chars in tab_rows:
        print(f"{tab_name:<28} {status:<8} {nodes:>5} {edges:>5} {chars:>6}")

    if errors:
        print("\nValidation failures:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"\nAll {len(tab_rows)} tabs in {deck_path.name} passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
