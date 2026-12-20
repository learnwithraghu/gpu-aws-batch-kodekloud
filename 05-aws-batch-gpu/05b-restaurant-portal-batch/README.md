# 05b — Decoupled Restaurant Portal (Submits to AWS Batch GPU)

This folder runs the same KodeFood restaurant portal, now **completely decoupled from PyTorch and CLIP**:
- [requirements.txt](requirements.txt) contains only **`flask`** and **`boto3`** (no `torch`, no `transformers`, no `pillow`).
- When staff click **Update our menu**, [app.py](app.py) uploads the batch to `s3://kodefood-menu-uploads-kodekloud/uploads/<vendor-id>/<batch-id>/`, calls `batch.submit_job(...)` on `kodefood-clip-gpu-queue` with `S3_BUCKET`, `S3_PREFIX`, and `VENDOR_ID` overrides, and returns in **< 1 second**.
- Clicking **Refresh status** checks `batch.describe_jobs()` and, once the GPU job hits `SUCCEEDED`, loads `scores.json` from S3 to display `APPROVED` / `REJECTED` badges.

## Prerequisites

1. Completed [04-clip-scorer-ecr](../../04-clip-scorer-ecr/README.md) (`kodefood-clip-scorer:latest` pushed to ECR).
2. Completed [05a](../05a-aws-batch-gpu-setup/GUIDE.md) (`kodefood-clip-gpu-queue` and `kodefood-clip-scorer-job` active in `ap-northeast-1`).
3. Local AWS credentials configured (`aws configure`) with permissions for S3 + `batch:SubmitJob` / `batch:DescribeJobs`.

## Run with `uv`

From inside `05-aws-batch-gpu/05b-restaurant-portal-batch/`:

```bash
uv run app.py
```

## Or run with Python `venv`

```bash
cd 05-aws-batch-gpu/05b-restaurant-portal-batch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Or run in Docker

From inside `05-aws-batch-gpu/05b-restaurant-portal-batch/`:

```bash
docker build -t kodefood-portal-batch:latest .
eval "$(aws configure export-credentials --format env)"
docker run --rm --name kodefood-portal-batch \
  -p 8000:8000 \
  -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY -e AWS_SESSION_TOKEN \
  -e AWS_DEFAULT_REGION=ap-northeast-1 \
  kodefood-portal-batch:latest
```

## Optional environment variables

| Variable | Default |
|----------|---------|
| `S3_BUCKET` | `kodefood-menu-uploads-kodekloud` |
| `S3_PREFIX` | `uploads` |
| `AWS_REGION` | `ap-northeast-1` |
| `BATCH_JOB_QUEUE` | `kodefood-clip-gpu-queue` |
| `BATCH_JOB_DEFINITION` | `kodefood-clip-scorer-job` |

## What to show students

1. **Zero ML inside the web app**: Open `requirements.txt` (`flask`, `boto3` only) — all PyTorch/CLIP dependencies stay inside the ECR container (`04-clip-scorer-ecr/`).
2. **Instant non-blocking submit**: Add the 3 sample photos, enter a **Vendor ID** (e.g. `vendor-201`), and click **Update our menu**. Point out the terminal log (`Request returned in 0.4xs`) — the browser never freezes.
3. **Watch AWS Batch GPU execute**: Open **AWS Batch → Jobs → `kodefood-clip-gpu-queue`** to show the job moving through `RUNNABLE → STARTING → RUNNING → SUCCEEDED`, then open CloudWatch `/aws/batch/job` to show **Tesla T4** scoring each photo in milliseconds.
4. **Refresh status in the portal**: Click **Refresh status** in the browser (`http://127.0.0.1:8000`) to pull `scores.json` from S3 and reveal the `APPROVED` / `REJECTED` scores.
