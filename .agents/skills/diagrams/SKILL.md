---
name: diagrams
description: Author, update, and validate the minimal draw.io architecture & concept deck in diagrams/kodefood-architecture-evolution.drawio (5 same-canvas evolution tabs + appendix AWS Batch & ECR reference tabs) using official AWS4 stencils and free Iconify/drawio-aws MCP tools whenever course architecture, AWS resources, concepts, or stages change.
---

# Draw.io Architecture & Visual Concept Deck Guide

Apply this skill **every time** you add, modify, rename, or remove a course stage, AWS resource, S3 bucket/prefix, container image, Batch queue/compute environment/job definition, port, concept sheet, or architectural flow in this repository.

## 1. Deck Architecture (Two Tab Classes)

All diagrams live in one file: [`diagrams/kodefood-architecture-evolution.drawio`](../../diagrams/kodefood-architecture-evolution.drawio), indexed in [`diagrams/README.md`](../../diagrams/README.md).

- **Evolution Tabs (`01`–`05`) — locked same-canvas progression:**
  Keep `Restaurant Staff` (left), `AWS Cloud (ap-northeast-1)` (center: Portal Col 1, S3 / Queue / Job Def Col 2, Compute Env / ECR / CloudWatch Col 3), and `Menu Team` / `KodeFood App` (right) at the **exact same coordinates** on every tab so switching tabs reads like animated slides showing what was added, changed, or removed. Never break their layout or insert concept tabs between `01` and `05`.
- **Appendix Reference Tabs (`Ref 01`, `Ref 02`, …) — standalone concept sheets:**
  Append after Tab `05`. Focus solely on the target service, anatomy, lifecycle, or pattern (e.g., pure AWS Batch internals) with **zero unrelated app components** (no Portal, S3, or CLIP clutter unless that service/flow is the subject of the sheet).

## 2. Visual Design System & Hierarchy

- **Canvas & grid:** `1400×760`, `10px` grid, `30px` outer margin.
  - `hdr_title`: `(30, 20, 950–980×36)`, `18pt` bold `#232F3E`, left-aligned.
  - `hdr_pill`: `(1100–1130, 22, 240–270×34)`, `arcSize=50`, `12pt` bold `#FFFFFF`, accent fill.
- **Semantic color tokens:**
  - Neutral card / group: fill `#FAFAFA` / `#F8F9FA`, stroke `#232F3E` / `#5F6368` / `#DADCE0`
  - Primary flow / action (Blue): fill `#E8F0FE`, stroke & text `#1A73E8`
  - Healthy / scale-to-zero / chosen path (Green): fill `#E6F4EA`, stroke & text `#1E8E3E`
  - Compute / highlight / placement boundary (Amber): fill `#FEF7E0`, stroke & text `#E37400`
  - Failure / bottleneck / isolated retry (Red): fill `#FCE8E6`, stroke & text `#D93025`
  - Logs / observability (Magenta): stroke & accent `#E7157B`
- **Sparse delta badges (Evolution Tabs):** Use `NEW` (`#1E8E3E`), `UPDATED` (`#E37400`), and `BOTTLENECK` (`#D93025`) only on components that changed in that tab.
- **Anti-clutter text budget:** Icon labels 1–2 short lines; edge labels 1–4 words; card copy 2–3 short lines max. Never add prose callout walls, dark banner headers, bottom legend bars, or raw VPC/Subnet/SG/CIDR/IAM ARN/Quota ID walls.
- **Zero secrets:** Never embed 12-digit AWS account IDs or `AKIA` keys.

## 3. Reference-Sheet Layout Archetypes

Choose the cleanest layout archetype for the concept instead of inventing a noisy custom layout:

| Archetype | Best For | Visual Structure |
|---|---|---|
| **Progressive Flow Band** | Core architecture & pipelines | Left-to-right AWS4 icons connected by numbered solid/dashed edges |
| **2×2 Component Anatomy Grid** | Zooming inside one resource (e.g., Job Definition) | Dashed container holding 4 equal cards (icon left + 2–3 short lines right) |
| **Left-to-Right Decision Spectrum** | Comparing 3–4 backends or tradeoffs | Top spectrum bar (`Less Ops ↔ Full Control`) over equal cards ordered left-to-right |
| **State-Machine Strip + Diagnostic Bars** | Job lifecycles & debugging boundaries | Horizontal state nodes aligned directly above shaded boundary zones (`No Container Yet` vs. `Container Launched`) |
| **Fan-Out → Fan-In Workflow** | Parallel batch + ordered stages | Single submit → dashed grid of indexed child cards → zero-compute gate → downstream job |

## 4. Edge Routing, Ports & Spacing Geometry

- **Standard orthogonal edge style:**
  ```xml
  edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;
  ```
- **Line meaning:** Solid (`dashed=0`) for primary execution/data flow; dashed (`dashed=1;dashPattern=6 4`) for blueprints, logs, dependencies, zoom-ins, and control-plane links.
- **Explicit ports:** Always set `exitX`, `exitY`, `entryX`, `entryY` (with `Dx=0;Dy=0`) so arrows anchor cleanly.
- **Label clearance:** Never route an edge through a `66×66` icon's bottom label zone (`y+66..y+105`). Connect container-to-container zoom lines from container edges when icons sit nearby.
- **Minimum spacing:** `>= 20px` padding inside containers; `>= 35–40px` horizontal/vertical gap between arrow-connected nodes so edge labels sit cleanly without overlap.

## 5. Verified AWS4 Stencils & Free Icon MCP Workflow

- **`drawio-aws`** and **`iconify`** MCP servers are available for discovering and checking icons.
- **Official flat AWS4 `resourceIcon` template** (`66×66`, or `56×56` inside compact cards):
  ```xml
  style="sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#ED7100;strokeColor=#FFFFFF;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=11;fontStyle=1;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.batch;"
  ```
- **Verified AWS4 icon IDs** (mirrored in `ALLOWED_RES_ICONS` inside `diagrams/scripts/validate_diagrams.py`):
  - Compute (`#ED7100`): `batch`, `ec2`, `ecr`, `ecs`, `fargate`, `eks`, `instance2`
  - Storage (`#3F8624`): `s3`, `bucket`
  - Monitoring (`#E7157B`): `cloudwatch`
  - IAM/Security (`#DD344C`): `iam`
  - Networking (`#8C4FFF`): `vpc`
- **Adding a new AWS4 icon:** First confirm the exact icon ID with `drawio-aws:search_shapes` (`library="aws4"`), then add it to `ALLOWED_RES_ICONS` in `diagrams/scripts/validate_diagrams.py`.
- **Official AWS4 group containers** (`container=1;collapsible=0;pointerEvents=0;`): `group_aws_cloud_alt`, `group_region`, `group_vpc`, `group_subnet`, `group_security_group`.
- **Embedded non-AWS SVGs:** Never put `;base64` inside a draw.io `style` attribute (`;` is mxGraph's delimiter). Always URL-encode SVG markup with `urllib.parse.quote(svg, safe="")` and place `image=data:image/svg+xml,...` as the **last** token in `style`.

## 6. Remotion & Transcript Alignment

Keep left-to-right ordering, state names, version labels, and analogies aligned verbatim with `transcript/` so diagrams double as clean visual storyboards for Remotion video scenes:
- Backends spectrum: `Fargate → ECS Managed Instances → EC2`, then `EKS`
- Revision stack: `v1 → v2` (immutable rollback)
- Lifecycle states: `SUBMITTED → PENDING → RUNNABLE → STARTING → RUNNING → SUCCEEDED / FAILED`
- Array fan-out: `Index 0`, `Index 1`, `Index 2 (Retry)`, `Index … 199`

## 7. Sync Rule & Validation Checklist

Whenever a change affects architecture, concepts, or resource names:
1. Check the **Repo-to-Diagram Sync Matrix** in [`diagrams/README.md`](../../diagrams/README.md).
2. Update only the matching tab(s) inside `diagrams/kodefood-architecture-evolution.drawio` (leave unrelated tabs untouched).
3. Keep `diagrams/README.md`, `diagrams/scripts/validate_diagrams.py`, and `AGENTS.md` aligned whenever tab names, tab counts, or verified AWS4 icons change.
4. Run validation and confirm exit code `0`:
   ```bash
   python3 diagrams/scripts/validate_diagrams.py
   ```
5. Confirm every tab prints `PASS` with zero overlaps, zero bounds violations, zero dangling references, verified AWS4 stencils, and zero security warnings.
