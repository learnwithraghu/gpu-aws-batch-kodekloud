# 06a — Build and Push the GPU CLIP Scorer Image to ECR

This folder builds the container image that AWS Batch runs on a **GPU (`g4dn.xlarge`)** instance.

It packages [score_menu.py](score_menu.py) on top of NVIDIA CUDA + PyTorch (`pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime`) and **pre-downloads `openai/clip-vit-base-patch16` (~600 MB) at image build time** so live Batch jobs load the model from container disk in ~1 second instead of downloading from Hugging Face on every Spot run.

## How inputs work

`score_menu.py` reads four environment variables at runtime (so the same image works for manual tests in `06b` and automated portal runs in `06c`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `S3_BUCKET` | `kodefood-menu-uploads-kodekloud` | Bucket containing uploaded dish photos |
| `S3_PREFIX` | `uploads/` | Prefix to score (e.g. `uploads/vendor-101/a1b2c3d4/`) |
| `VENDOR_ID` | `""` | Optional vendor label recorded in `scores.json` |
| `AWS_REGION` | `ap-northeast-1` | AWS region for S3 |

It writes results back to `s3://<S3_BUCKET>/<S3_PREFIX>/scores.json`.

## Optional local CPU smoke test

From inside `06a-clip-scorer-image/` (using photos already uploaded to S3 in an earlier section):

```bash
S3_PREFIX="uploads/<vendor-id>/" uv run score_menu.py
```

## Build and push to Amazon ECR (`ap-northeast-1`)

Run these commands from inside `06-clip-scorer-aws-batch/06a-clip-scorer-image/` (note: the initial `docker push` uploads ~7 GB of PyTorch/CUDA layers):

```bash
REGION="ap-northeast-1"
REPO_NAME="kodefood-clip-scorer"
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_URI="${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com/${REPO_NAME}:latest"

# 1. Create the ECR repository once (safe to re-run)
aws ecr create-repository --repository-name "$REPO_NAME" --region "$REGION" 2>/dev/null || true

# 2. Authenticate Docker to ECR
aws ecr get-login-password --region "$REGION" \
  | docker login --username AWS --password-stdin "${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com"

# 3. Build for linux/amd64 (required on Apple Silicon Macs so g4dn.xlarge can run it)
docker build --platform linux/amd64 -t "${REPO_NAME}:latest" .

# 4. Tag and push to ECR
docker tag "${REPO_NAME}:latest" "$ECR_URI"
docker push "$ECR_URI"

echo "Pushed: $ECR_URI"
```

## You are done when

`docker push` finishes and `${ACCOUNT_ID}.dkr.ecr.ap-northeast-1.amazonaws.com/kodefood-clip-scorer:latest` appears in **Amazon ECR → Repositories → `kodefood-clip-scorer`**.

Next: [06b — Set up AWS Batch GPU resources](../06b-aws-batch-gpu-setup/GUIDE.md).
