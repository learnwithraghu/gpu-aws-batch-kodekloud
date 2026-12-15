# KodeFood Stage-by-Stage Architecture Diagrams (`draw.io`)

This folder contains **12 self-contained `.drawio` architecture diagrams** tracking the complete evolution of **KodeFood on AWS Batch**—from the local 24-hour manual restaurant portal (`01`) to the decoupled, Spot GPU-accelerated CLIP scorer on AWS Batch (`06c`).

> **Maintenance rule:** Whenever any repo change alters architecture, AWS resource names, S3 buckets/prefixes, IAM roles, container images, ports, instance types, Batch queues/CEs/job definitions, or adds/removes/reorders a stage, update the corresponding `.drawio` file(s) below in the same turn and run `python3 diagrams/scripts/validate_diagrams.py`. See [`.agents/skills/diagrams/SKILL.md`](../.agents/skills/diagrams/SKILL.md).

---

## Diagram Catalog

| # | Diagram File | Maps To | What It Illustrates |
|---|---|---|---|
| **00** | [`00-course-evolution-overview.drawio`](00-course-evolution-overview.drawio) | [`syllabus.md`](../syllabus.md) (`01`–`06`) | End-to-end 6-stage progression strip, SLA improvements (`24h` → `3h` → `<1s submit`), and why each stage motivates the next. |
| **01** | [`01-restaurant-portal-manual.drawio`](01-restaurant-portal-manual.drawio) | [`01-restaurant-portal/`](../01-restaurant-portal/) | The Real-World GPU Problem section's starting point: Docker Flask portal (local or EC2 `t3.small` in `ap-northeast-1`, `:8000`), ephemeral container disk (`uploads/menu.json`), and the 24-hour manual Menu Catalog Team bottleneck. |
| **02a** | [`02a-aws-batch-cpu-stack.drawio`](02a-aws-batch-cpu-stack.drawio) | [`02-aws-batch/`](../02-aws-batch/) (`01`–`05`) | Tokyo (`ap-northeast-1`) foundation: IAM roles, VPC/Subnet/SG, `kodefood-ce` (`c6a.large`, `minvCpus=0`), `kodefood-queue`, `kodefood-job`, CloudWatch `/aws/batch/job`, and job lifecycle states. |
| **02b** | [`02b-aws-batch-gpu-spot-stack.drawio`](02b-aws-batch-gpu-spot-stack.drawio) | [`02-aws-batch/`](../02-aws-batch/) (`06`–`08`) | Adds `kodefood-gpu-ce-spot` (`g4dn.xlarge` Spot, NVIDIA Tesla T4, `ECS_AL2023_NVIDIA`), `kodefood-gpu-queue`, and `kodefood-gpu-job` (`nvidia-smi`, `1 GPU`), plus Spot quota & `12288 MiB` memory rules. |
| **03** | [`03-portal-to-s3-upload.drawio`](03-portal-to-s3-upload.drawio) | [`03-s3-upload/`](../03-s3-upload/) (`03a`, `03b`) | Wires `boto3` + **Vendor ID** into the portal (`03b`) to upload batches to private S3 bucket `kodefood-menu-uploads-kodekloud/uploads/<vendor-id>/` while keeping the 24-hour UI unchanged. |
| **04a** | [`04a-cpu-scorer-cli.drawio`](04a-cpu-scorer-cli.drawio) | [`04-menu-scorer/`](../04-menu-scorer/) (`score_menu.py`) | Standalone `uv run` CPU scorer fetching the top-5 latest S3 uploads (`LastModified`), extracting Pillow brightness/contrast/sharpness features, and enforcing the `>= 8.0` quality gate. |
| **04b** | [`04b-portal-integrated-scorer.drawio`](04b-portal-integrated-scorer.drawio) | [`04b-restaurant-portal-scorer/`](../04-menu-scorer/04b-restaurant-portal-scorer/) | Synchronous portal integration: uploads batch to S3, reads images back from S3, scores on CPU, and displays instant `APPROVED` (`3h` app sync) / `REJECTED` UI badges. |
| **05** | [`05-clip-cpu-bottleneck.drawio`](05-clip-cpu-bottleneck.drawio) | [`05-why-gpu-clip-scorer/`](../05-why-gpu-clip-scorer/) | Replaces Pillow with `openai/clip-vit-base-patch16` (`149M` params) inside Flask on CPU, exposing the **2 scaling walls**: sequential CPU matrix math (~99% latency) and synchronous HTTP thread blocking (`Updating menu...` freeze). |
| **06a** | [`06a-ecr-gpu-image-build.drawio`](06a-ecr-gpu-image-build.drawio) | [`06a-clip-scorer-image/`](../06-clip-scorer-aws-batch/06a-clip-scorer-image/) | Keyless AWS CodeBuild (`kodefood-clip-scorer-build` + `kodefood-clip-codebuild-role`) building natively in `ap-northeast-1` on `pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime` with pre-baked CLIP weights (`~600 MB`, `~1s` load) + `score_menu.py`, pushed to Amazon ECR (with local Docker fallback). |
| **06b** | [`06b-batch-gpu-clip-stack.drawio`](06b-batch-gpu-clip-stack.drawio) | [`06b-aws-batch-gpu-setup/`](../06-clip-scorer-aws-batch/06b-aws-batch-gpu-setup/) | Dedicated `kodefood-clip-*` Batch GPU stack: two-role IAM separation (`ecsInstanceRole` vs `kodefood-clip-batch-job-role`), `kodefood-clip-gpu-queue`, `kodefood-clip-scorer-job` (`12288 MiB`, `1 GPU`), Spot Tesla T4 (`~0.03s/photo`), S3 `scores.json`, and CloudWatch `/aws/batch/job`. |
| **06c** | [`06c-end-to-end-decoupled-portal.drawio`](06c-end-to-end-decoupled-portal.drawio) | [`06c-restaurant-portal-batch/`](../06-clip-scorer-aws-batch/06c-restaurant-portal-batch/) | Final production architecture: thin portal (`flask` + `boto3` only) submits to S3 + `batch.submit_job()` in `< 1s` (Flow A), Batch scales `0 → 1 → 0` Spot GPU to write `scores.json` (Flow B), and **Refresh status** polls `describe_jobs()` + renders scores (Flow C). |
| **07** | [`07-aws-stacks-iam-and-network-reference.drawio`](07-aws-stacks-iam-and-network-reference.drawio) | [`docs/aws-batch-setup.md`](../docs/aws-batch-setup.md) & [`AGENTS.md`](../AGENTS.md) | Reference map keeping the 3 AWS stacks isolated (`kodefood-*` Section 02, `kodefood-clip-*` Section 06, and live `gpu-teaching-*`) on the shared Tokyo VPC (`vpc-3f0b1a58`, `subnet-b560b3fd`, `sg-bd00e4f5`). |

---

## Visual Legend

- **Green `NEW` badge:** Components, IAM roles, buckets, queues, or steps introduced in that stage.
- **Amber `UPDATED` badge:** Existing components modified from the previous stage.
- **Red `BOTTLENECK` badge / red callout:** Operational or scaling walls (`24h` manual review in `01`; CPU matrix math & Flask thread freeze in `05`; `16384 MiB` memory trap in `02b`/`06b`/`07`).
- **Solid arrows:** Synchronous calls or direct control flow.
- **Dashed arrows:** Asynchronous background execution, manual handoffs, or log streaming.
- **AWS Icons:** Native draw.io **`mxgraph.aws4.*`** official AWS Architecture Icons (v4). Non-AWS icons use self-contained embedded SVGs so every diagram renders offline without broken links.

---

## How to View & Edit

1. **VS Code / Cursor:** Install the free **Draw.io Integration** extension (`hediet.vscode-drawio`) and click any `.drawio` file to view and edit directly inside the IDE.
2. **Web Browser:** Open [app.diagrams.net](https://app.diagrams.net) → **Open Existing Diagram** → select any `.drawio` file.
3. **Desktop:** Open with the free [Draw.io Desktop](https://www.drawio.com/) app.

---

## Free Icon & Draw.io MCP Setup

This workspace is designed to pair with **two free, open-source, zero-API-key Stdio MCP servers** configured in `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "drawio-aws": {
      "command": "npx",
      "args": [
        "-y",
        "https://github.com/aws-samples/sample-drawio-mcp/releases/latest/download/drawio-mcp-server-latest.tgz",
        "--no-cache"
      ]
    },
    "iconify": {
      "command": "npx",
      "args": [
        "-y",
        "iconify-mcp-server@latest"
      ]
    }
  }
}
```

- **`drawio-aws` (`aws-samples/sample-drawio-mcp`):** Creates and modifies `.drawio` diagrams locally with official AWS Architecture Icons (`mxgraph.aws4.*`) and AWS grouping containers.
- **`iconify` (`iconify-mcp-server`):** Searches 200,000+ open-source vector icons (Docker, Python, Flask, PyTorch, NVIDIA, Browser, Terminal) for non-AWS components.
- After editing `~/.gemini/config/mcp_config.json`, reload servers in Antigravity via **Additional Options (`...`) > MCP Servers**.

---

## Repo-to-Diagram Sync Matrix

Whenever any folder or reference doc below changes, update all mapped diagrams in the same turn:

| Changed Repo Path | Diagrams to Update |
|---|---|
| `01-restaurant-portal/` | `01-restaurant-portal-manual.drawio`, `00-course-evolution-overview.drawio` |
| `02-aws-batch/` (`01`–`05`) | `02a-aws-batch-cpu-stack.drawio`, `07-aws-stacks-iam-and-network-reference.drawio`, `00-course-evolution-overview.drawio` |
| `02-aws-batch/` (`06`–`09`) | `02b-aws-batch-gpu-spot-stack.drawio`, `07-aws-stacks-iam-and-network-reference.drawio`, `00-course-evolution-overview.drawio` |
| `03-s3-upload/` | `03-portal-to-s3-upload.drawio`, `00-course-evolution-overview.drawio` |
| `04-menu-scorer/` (`score_menu.py`) | `04a-cpu-scorer-cli.drawio`, `00-course-evolution-overview.drawio` |
| `04-menu-scorer/04b-restaurant-portal-scorer/` | `04b-portal-integrated-scorer.drawio`, `00-course-evolution-overview.drawio` |
| `05-why-gpu-clip-scorer/` | `05-clip-cpu-bottleneck.drawio`, `00-course-evolution-overview.drawio` |
| `06-clip-scorer-aws-batch/06a-clip-scorer-image/` | `06a-ecr-gpu-image-build.drawio`, `06b-batch-gpu-clip-stack.drawio`, `06c-end-to-end-decoupled-portal.drawio`, `00-course-evolution-overview.drawio` |
| `06-clip-scorer-aws-batch/06b-aws-batch-gpu-setup/` | `06b-batch-gpu-clip-stack.drawio`, `06c-end-to-end-decoupled-portal.drawio`, `07-aws-stacks-iam-and-network-reference.drawio`, `00-course-evolution-overview.drawio` |
| `06-clip-scorer-aws-batch/06c-restaurant-portal-batch/` | `06c-end-to-end-decoupled-portal.drawio`, `00-course-evolution-overview.drawio` |
| `docs/aws-batch-setup.md` or `AGENTS.md` | `07-aws-stacks-iam-and-network-reference.drawio` (plus any affected `02*` / `06*` diagram) |

---

## Automated Validation

Run the zero-dependency validator after creating or editing any `.drawio` file:

```bash
python3 diagrams/scripts/validate_diagrams.py
```

It verifies well-formed XML, unique cell IDs, valid parent/edge references, positive geometry dimensions, verified `mxgraph.aws4.*` stencils, safe URL-encoded SVG data URIs (no raw `;base64` delimiters), zero sibling bounding-box overlaps, and zero leaked 12-digit AWS account IDs or `AKIA` keys.
