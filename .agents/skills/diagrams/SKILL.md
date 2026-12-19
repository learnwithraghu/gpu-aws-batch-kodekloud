---
name: diagrams
description: Author, update, and validate the minimal, same-canvas 6-tab draw.io architecture deck in diagrams/kodefood-architecture-evolution.drawio using official AWS4 stencils and free Iconify/drawio-aws MCP tools whenever course architecture, AWS resources, or stages change.
---

# Same-Canvas Incremental Draw.io Architecture Deck

Apply this skill **every time** you add, modify, rename, or remove a course stage, AWS resource, S3 bucket/prefix, container image, Batch queue/compute environment/job definition, port, or architectural flow in this repository.

## 1. Sync Rule & Matrix

All architecture diagrams live in a single **6-tab** file: [`diagrams/kodefood-architecture-evolution.drawio`](../../diagrams/kodefood-architecture-evolution.drawio), indexed in [`diagrams/README.md`](../../diagrams/README.md).

Whenever a change affects architecture or resource names:
1. Check the **Repo-to-Diagram Sync Matrix** in [`diagrams/README.md`](../../diagrams/README.md).
2. Update the matching tab(s) inside `diagrams/kodefood-architecture-evolution.drawio` (and `diagrams/README.md` if tab titles or mappings change).
3. Run `python3 diagrams/scripts/validate_diagrams.py` and confirm exit code `0`.

## 2. Minimal-Text, Same-Canvas Design Rules

- **Locked layout across all 6 tabs:** Keep `Restaurant Staff` (left), `AWS Cloud (ap-northeast-1)` (center: Portal Col 1, S3 / Queue / Job Def Col 2, Compute Env / ECR / CloudWatch Col 3), and `Menu Team` / `KodeFood App` (right) in the **exact same coordinates** on every tab so switching tabs visually shows what was added, changed, or removed.
- **No text clutter:** Do **not** add prose callout boxes, dark banner headers, multi-line subtitles, bottom legend bars, or VPC/Subnet/SG/CIDR/IAM ARN/Quota ID walls of text. Keep icon labels to 1–2 short lines and edge labels to 1–4 words.
- **Sparse delta badges:** Use `NEW` (`#1E8E3E`), `UPDATED` (`#E37400`), and `BOTTLENECK` (`#D93025`) only on components that changed in that tab.
- **Zero secrets:** Never embed 12-digit AWS account IDs or `AKIA` keys.

## 3. AWS4 Stencils & Free Icon MCP Servers

- **`drawio-aws`** and **`iconify`** MCP servers are available for inspecting/fetching icons.
- **Official AWS4 resource icons** (`66x66`):
  ```xml
  style="sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#ED7100;strokeColor=#FFFFFF;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=11;fontStyle=1;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.batch;"
  ```
  - Compute (`#ED7100`): `batch`, `ec2`, `ecr`, `ecs`, `instance2`
  - Storage (`#3F8624`): `s3`, `bucket`
  - Monitoring (`#E7157B`): `cloudwatch`
  - IAM/Security (`#DD344C`): `iam`
  - Networking (`#8C4FFF`): `vpc`
- **Official AWS4 group containers** (`container=1;collapsible=0;pointerEvents=0;`): `group_aws_cloud_alt` (plus `group_region`, `group_vpc`, `group_subnet`, `group_security_group` if ever needed).
- **Embedded non-AWS SVGs:** Never put `;base64` inside a draw.io `style` attribute (`;` is mxGraph's delimiter). Always URL-encode SVG markup with `urllib.parse.quote(svg, safe="")` and place `image=data:image/svg+xml,...` as the **last** token in `style`.

## 4. Validation Checklist

Always run after any diagram edit:
```bash
python3 diagrams/scripts/validate_diagrams.py
```
Confirm all 6 tabs print `PASS` with zero overlaps, zero bounds violations, zero dangling references, and zero security warnings.
