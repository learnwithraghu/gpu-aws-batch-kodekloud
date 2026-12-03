---
name: diagrams
description: Author, update, and validate stage-by-stage draw.io architecture diagrams in diagrams/ using official AWS4 stencils and free Iconify/drawio-aws MCP tools whenever course architecture, AWS resources, or stages change.
---

# Stage-by-Stage Draw.io Architecture Diagrams

Apply this skill **every time** you add, modify, rename, or remove a course stage, AWS resource, S3 bucket/prefix, IAM role, container image, Batch queue/compute environment/job definition, port, or architectural flow in this repository.

## 1. Sync Rule & Matrix

All diagrams live in [`diagrams/`](../../diagrams/) and are indexed in [`diagrams/README.md`](../../diagrams/README.md).

Whenever a change affects architecture or resource names:
1. Check the **Repo-to-Diagram Sync Matrix** in [`diagrams/README.md`](../../diagrams/README.md).
2. Update every affected `diagrams/*.drawio` file (plus `diagrams/00-course-evolution-overview.drawio` if a stage summary/SLA/component changes, and `diagrams/README.md` if files are added/renamed).
3. Run `python3 diagrams/scripts/validate_diagrams.py` and confirm exit code `0`.

## 2. Using the Free Icon & Draw.io MCP Servers

Global MCP servers (`drawio-aws` and `iconify`) are configured in `~/.gemini/config/mcp_config.json`:
- **`drawio-aws` (`aws-samples/sample-drawio-mcp`)**: Use to draft, inspect, or edit `.drawio` diagrams with official AWS Architecture Icons (`mxgraph.aws4.*`) and AWS grouping containers.
- **`iconify` (`iconify-mcp-server`)**: Use to search open-source SVG icons (Docker, Python, Flask, PyTorch, NVIDIA, Terminal, Browser) for non-AWS components.

If editing `.drawio` XML directly:
- **Official AWS4 resource icons** (`66x66` or `68x68`):
  ```xml
  style="sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#ED7100;strokeColor=#FFFFFF;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=11;fontStyle=1;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.batch;"
  ```
  - Compute (`#ED7100`): `batch`, `ec2`, `ecr`, `ecs`, `instance2`
  - Storage (`#3F8624`): `s3`, `bucket`
  - Monitoring (`#E7157B`): `cloudwatch`
  - IAM/Security (`#DD344C`): `iam`
  - Networking (`#8C4FFF`): `vpc`
- **Official AWS4 group containers** (`container=1;collapsible=0;pointerEvents=0;`):
  `group_aws_cloud_alt`, `group_region`, `group_vpc`, `group_subnet`, `group_security_group`.
- **Embedded non-AWS SVGs**: Never put `;base64` inside a draw.io `style` attribute (`;` is mxGraph's property delimiter). Always URL-encode SVG markup with `urllib.parse.quote(svg, safe="")` and place `image=data:image/svg+xml,...` as the **last** token in `style`.

## 3. Visual & Course Conventions

- **Consistent left-to-right spatial zones:** User/Portal on the left → S3/ECR/Batch Queue & Job Def in the center → VPC/Subnet/SG/Compute Environment & CloudWatch on the right.
- **Stage delta badges:** Use `NEW` (`#1E8E3E`), `UPDATED` (`#E37400`), `BOTTLENECK` (`#D93025`), and `REFERENCE` (`#5F6368`) badges so learners immediately see what changed from the prior stage.
- **Stack isolation:** Keep Section `02` (`kodefood-*`), Section `06` (`kodefood-clip-*`), and the live reference stack (`gpu-teaching-*`) strictly distinct.
- **Memory & Quota accuracy:** Keep `g4dn.xlarge` memory at `12288 MiB` (never `16384 MiB`), and keep Spot vs On-Demand G/VT quota notes accurate (`L-3819A6DF` vs `L-DB2E81BA`).
- **Zero secrets:** Never embed 12-digit AWS account IDs or `AKIA` keys; always use `<account-id>`.

## 4. Validation Checklist

Always run after any diagram edit:
```bash
python3 diagrams/scripts/validate_diagrams.py
```
Confirm all `.drawio` files print `PASS` with zero overlap errors, zero dangling references, and zero security warnings.
