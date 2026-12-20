# KodeFood Architecture Evolution (`draw.io`)

A single, clean **9-tab** architecture deck (**5 same-canvas evolution tabs + 4 reference tabs**): [`kodefood-architecture-evolution.drawio`](kodefood-architecture-evolution.drawio).

Every evolution tab (`01`–`05`) uses the **same fixed AWS Cloud layout** and **minimal text** (icons, short labels, simple arrows—no prose boxes, no legend clutter, no VPC/SG/quota ID walls) so students can click through tabs `01` → `05` like slides and immediately see what was **added**, **changed**, or **removed**. Four standalone reference tabs sit at the end so they never break that slide flow.

---

## Evolution Tabs (`01`–`05`)

| Tab | Maps To | What Changes on the Same Canvas |
|---|---|---|
| **`01 - Portal (Manual)`** | [`01-restaurant-portal/`](../01-restaurant-portal/) | Baseline: `Restaurant Staff` → `EC2 · Flask :8000` → `Local Disk` → *(bottleneck)* `Menu Team (24h)` → `KodeFood App`. |
| **`02 - Intro to AWS Batch`** | [`02-aws-batch/`](../02-aws-batch/) (`01`–`05`) | Keeps the Portal faded for context and introduces the 3 Batch pieces inside AWS: `Job Queue`, `Job Definition`, `Compute Env (CPU, 0 → 1 → 0)`, and `CloudWatch`. |
| **`03 - Add Amazon S3`** | [`03-s3-upload/`](../03-s3-upload/) | Removes local disk and adds `Amazon S3` (`uploads/<vendor>/`). Manual review still takes 24h. |
| **`04 - Model Container & ECR`** | [`04-clip-scorer-ecr/`](../04-clip-scorer-ecr/) | Keeps Portal → S3 intact and adds `Data Science (Local)` (`linux/amd64` + pre-baked CLIP) pushing once to `Amazon ECR` (`kodefood-clip-scorer:latest`), ready for Section 06's GPU Job Definition. |
| **`05 - Batch GPU (Final)`** | [`05-aws-batch-gpu/`](../05-aws-batch-gpu/) | Moves scoring onto `Spot GPU (g4dn.xlarge · T4)` on AWS Batch pulling from `Amazon ECR`. Portal submits in `< 1s` and reads `scores.json`. |

---

## Appendix Reference Tabs (Sections 03–05)

Standalone concept sheets appended after Tab `05`:

| Tab | Maps To | What It Shows |
|---|---|---|
| **`Ref 01 - AWS Batch Anatomy`** | [`transcript/003/`](../transcript/003/) (`002`–`004`, `008`) | Core 4-block flow (`Job Definition → Job → Job Queue → Compute Env 0→Burst→0 → CloudWatch`), 2×2 anatomy inside the Job Definition (`Image/Command`, `CPU/Memory`, `Split IAM`, `Inputs/Logs/v1→v2`), and the left-to-right compute backend spectrum (`Fargate → ECS Managed Instances → EC2`, plus `EKS`). |
| **`Ref 02 - Lifecycle & Patterns`** | [`transcript/003/`](../transcript/003/) (`010`, `012`) | 6-state scheduling lifecycle (`SUBMITTED → PENDING → RUNNABLE → STARTING → RUNNING → SUCCEEDED / FAILED`) over placement vs. runtime debugging zones, plus Fan-Out (`Index 0..199`, isolated retries) → `PENDING ($0)` Dependency → Fan-In summary job. |
| **`Ref 03 - S3 Intermediate Layer`** | [`transcript/004/`](../transcript/004/) (`001`) | Why direct portal-to-Batch uploads fail (`~8 KiB` API limit, no worker in `RUNNABLE`, local disk trapped on EC2), and how private S3 (`uploads/<vendor-id>/`) decouples the Frontend Track (Now) from the Data Science Track (Next). |
| **`Ref 04 - ML Container to ECR`** | [`04-clip-scorer-ecr/`](../04-clip-scorer-ecr/) (`transcript/005/`) | Anatomy of the GPU container (`CUDA + PyTorch`, pre-baked CLIP weights `~575 MB`, minimal `score_menu.py`, S3 env-var contract) and the local build (`--platform linux/amd64`, pre-built once) → private `Amazon ECR` → Section 06 AWS Batch handoff. |

---

## How to View & Edit

1. **VS Code / Cursor:** Install **Draw.io Integration** (`hediet.vscode-drawio`), open [`kodefood-architecture-evolution.drawio`](kodefood-architecture-evolution.drawio), and click the tabs at the bottom (`01` → `05`).
2. **Web Browser:** Open [app.diagrams.net](https://app.diagrams.net) → **Open Existing Diagram** → select `kodefood-architecture-evolution.drawio`.
3. **Desktop:** Open with [Draw.io Desktop](https://www.drawio.com/).

---

## Repo-to-Diagram Sync Matrix

Whenever any folder below changes, update the matching tab(s) inside [`kodefood-architecture-evolution.drawio`](kodefood-architecture-evolution.drawio) and re-run the validator:

| Changed Repo Path | Tab(s) to Update |
|---|---|
| `01-restaurant-portal/` | `01 - Portal (Manual)` |
| `02-aws-batch/` | `02 - Intro to AWS Batch` |
| `03-s3-upload/` | `03 - Add Amazon S3` |
| `04-clip-scorer-ecr/` | `04 - Model Container & ECR`, `Ref 04 - ML Container to ECR` |
| `05-aws-batch-gpu/` | `05 - Batch GPU (Final)` |
| `transcript/003/` | `Ref 01 - AWS Batch Anatomy`, `Ref 02 - Lifecycle & Patterns` |
| `transcript/004/` | `Ref 03 - S3 Intermediate Layer` |
| `transcript/005/` | `Ref 04 - ML Container to ECR` |

---

## Validation

Run after every edit:

```bash
python3 diagrams/scripts/validate_diagrams.py
```

Checks well-formed XML, exact 9 tabs (5 evolution + 4 reference), unique IDs, valid parent/edge references, positive geometry, child-within-parent bounds, zero sibling overlaps, verified `mxgraph.aws4.*` stencils, safe URL-encoded SVGs (no raw `;base64`), zero leaked AWS account IDs or `AKIA` keys, and prints per-tab visible character counts.
