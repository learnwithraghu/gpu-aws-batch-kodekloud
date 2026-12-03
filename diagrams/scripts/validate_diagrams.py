#!/usr/bin/env python3
"""Validate all stage-by-stage .drawio architecture diagrams.

Checks performed per .drawio file:
1. Well-formed XML with <mxfile> -> <diagram> -> <mxGraphModel> -> <root> and cells 0 & 1.
2. Unique mxCell IDs and valid parent / source / target references.
3. Positive width and height on every vertex <mxGeometry>.
4. Official draw.io AWS4 stencil validation (mxgraph.aws4.*).
5. Style safety check (rejects raw ';base64' inside data:image/svg+xml styles).
6. Sibling bounding-box overlap detection within the same parent container.
7. Security guardrail (no 12-digit AWS account IDs or AKIA keys committed).
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

EXPECTED_FILES = (
    "00-course-evolution-overview.drawio",
    "01-restaurant-portal-manual.drawio",
    "02a-aws-batch-cpu-stack.drawio",
    "02b-aws-batch-gpu-spot-stack.drawio",
    "03-portal-to-s3-upload.drawio",
    "04a-cpu-scorer-cli.drawio",
    "04b-portal-integrated-scorer.drawio",
    "05-clip-cpu-bottleneck.drawio",
    "06a-ecr-gpu-image-build.drawio",
    "06b-batch-gpu-clip-stack.drawio",
    "06c-end-to-end-decoupled-portal.drawio",
    "07-aws-stacks-iam-and-network-reference.drawio",
    "README.md",
)

EXPECTED_DIAGRAMS = tuple(name for name in EXPECTED_FILES if name.endswith(".drawio"))

ALLOWED_RES_ICONS = {
    "batch",
    "s3",
    "bucket",
    "ecr",
    "ec2",
    "ecs",
    "cloudwatch",
    "iam",
    "vpc",
    "instance2",
    "codebuild",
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


def validate_file(path: Path) -> tuple[list[str], int, int]:
    """Return (errors, vertex_count, edge_count) for a single .drawio file."""
    errors: list[str] = []
    raw_text = path.read_text(encoding="utf-8")

    # 7. Security guardrail
    if ACCOUNT_ARN_RE.search(raw_text) or ACCOUNT_ECR_RE.search(raw_text):
        errors.append("Security guardrail: found 12-digit AWS account ID in ARN or ECR URI (use <account-id>).")
    if AWS_KEY_RE.search(raw_text):
        errors.append("Security guardrail: found AKIA AWS access key literal.")

    # 1. Well-formed XML
    try:
        root_xml = ET.fromstring(raw_text)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"], 0, 0

    if root_xml.tag != "mxfile":
        errors.append(f"Root tag must be <mxfile>, found <{root_xml.tag}>.")
        return errors, 0, 0

    diagrams = root_xml.findall("diagram")
    if not diagrams:
        errors.append("No <diagram> element found inside <mxfile>.")
        return errors, 0, 0

    total_vertices = 0
    total_edges = 0

    for diagram in diagrams:
        diag_name = diagram.get("name", "<unnamed>")
        model = diagram.find("mxGraphModel")
        if model is None:
            errors.append(f"[{diag_name}] Missing <mxGraphModel>.")
            continue
        graph_root = model.find("root")
        if graph_root is None:
            errors.append(f"[{diag_name}] Missing <root>.")
            continue

        cells = graph_root.findall("mxCell")
        seen_ids: set[str] = set()
        cell_map: dict[str, ET.Element] = {}

        for cell in cells:
            cid = cell.get("id")
            if not cid:
                errors.append(f"[{diag_name}] Found <mxCell> without id attribute.")
                continue
            if cid in seen_ids:
                errors.append(f"[{diag_name}] Duplicate mxCell id '{cid}'.")
            seen_ids.add(cid)
            cell_map[cid] = cell

        if "0" not in seen_ids or "1" not in seen_ids:
            errors.append(f"[{diag_name}] Root cells id='0' and id='1' are required.")

        # Track non-container sibling bounding boxes by parent for overlap detection
        siblings_by_parent: dict[str, list[tuple[str, tuple[float, float, float, float]]]] = {}

        for cid, cell in cell_map.items():
            if cid in {"0", "1"}:
                continue

            parent_id = cell.get("parent")
            if not parent_id or parent_id not in cell_map:
                errors.append(f"[{diag_name}] Cell '{cid}' has missing/invalid parent '{parent_id}'.")

            is_vertex = cell.get("vertex") == "1"
            is_edge = cell.get("edge") == "1"
            style = cell.get("style", "")
            style_map = _parse_style(style)

            # 5. Style safety check
            if "image=data:image/svg+xml;base64" in style:
                errors.append(
                    f"[{diag_name}] Cell '{cid}' uses ';base64' in SVG data URI; use URL-encoded SVG instead."
                )

            # 4. AWS4 stencil validation
            for match in RES_ICON_RE.finditer(style):
                icon_name = match.group(1)
                if icon_name not in ALLOWED_RES_ICONS:
                    errors.append(f"[{diag_name}] Cell '{cid}' uses unverified AWS4 resIcon '{icon_name}'.")
            for match in GR_ICON_RE.finditer(style):
                gr_name = match.group(1)
                if gr_name not in ALLOWED_GR_ICONS:
                    errors.append(f"[{diag_name}] Cell '{cid}' uses unverified AWS4 grIcon '{gr_name}'.")

            if is_edge:
                total_edges += 1
                src = cell.get("source")
                tgt = cell.get("target")
                if src and src not in cell_map:
                    errors.append(f"[{diag_name}] Edge '{cid}' references missing source '{src}'.")
                if tgt and tgt not in cell_map:
                    errors.append(f"[{diag_name}] Edge '{cid}' references missing target '{tgt}'.")

            if is_vertex:
                total_vertices += 1
                geom = cell.find("mxGeometry")
                if geom is None:
                    errors.append(f"[{diag_name}] Vertex '{cid}' missing <mxGeometry>.")
                    continue
                try:
                    x = float(geom.get("x", "0"))
                    y = float(geom.get("y", "0"))
                    w = float(geom.get("width", "0"))
                    h = float(geom.get("height", "0"))
                except ValueError:
                    errors.append(f"[{diag_name}] Vertex '{cid}' has non-numeric geometry attributes.")
                    continue
                if w <= 0 or h <= 0:
                    errors.append(f"[{diag_name}] Vertex '{cid}' must have positive width/height (got {w}x{h}).")
                    continue

                # Containers intentionally enclose children or nest; check overlaps among
                # non-badge leaf/panel siblings that share the same parent.
                is_container = style_map.get("container") == "1"
                is_badge = cid.startswith("badge_") or cid.startswith("note_overlay_")
                if not is_container and not is_badge and parent_id:
                    siblings_by_parent.setdefault(parent_id, []).append((cid, (x, y, w, h)))

        # 6. Sibling overlap detection
        for parent_id, items in siblings_by_parent.items():
            for idx in range(len(items)):
                cid_a, box_a = items[idx]
                for jdx in range(idx + 1, len(items)):
                    cid_b, box_b = items[jdx]
                    if _boxes_overlap(box_a, box_b):
                        errors.append(
                            f"[{diag_name}] Sibling overlap under parent '{parent_id}': "
                            f"'{cid_a}' {box_a} overlaps '{cid_b}' {box_b}."
                        )

    return errors, total_vertices, total_edges


def main() -> int:
    diagrams_dir = Path(__file__).resolve().parent.parent
    actual_drawio = {p.name for p in diagrams_dir.glob("*.drawio")}

    missing = [name for name in EXPECTED_DIAGRAMS if name not in actual_drawio]
    if missing:
        print(f"MISSING expected diagram files ({len(missing)}): {', '.join(missing)}")
        return 1

    extra = sorted(actual_drawio - set(EXPECTED_DIAGRAMS))
    if extra:
        print(f"Note: extra .drawio files present: {', '.join(extra)}")

    print(f"{'Diagram':<42} {'Status':<8} {'Nodes':>5} {'Edges':>5}")
    print("-" * 64)

    all_errors: list[tuple[str, list[str]]] = []
    for name in EXPECTED_DIAGRAMS:
        path = diagrams_dir / name
        errs, nodes, edges = validate_file(path)
        status = "PASS" if not errs else "FAIL"
        print(f"{name:<42} {status:<8} {nodes:>5} {edges:>5}")
        if errs:
            all_errors.append((name, errs))

    if all_errors:
        print("\nValidation failures:")
        for name, errs in all_errors:
            for err in errs:
                print(f"  - {name}: {err}")
        return 1

    print(f"\nAll {len(EXPECTED_DIAGRAMS)} stage-by-stage .drawio diagrams passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
