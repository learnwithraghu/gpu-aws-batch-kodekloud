# 04 — Package the GPU ML Model and Push to Amazon ECR

The restaurant portal is now wired to Amazon S3 (`03-s3-upload/`). The Data Science team has the GPU-powered CLIP scorer ready ([score_menu.py](score_menu.py)), so this step packages that model into a portable Docker image and pushes it to **Amazon ECR** in **Asia Pacific (Tokyo) `ap-northeast-1`** so AWS Batch can pull and run it on `g4dn.xlarge` Spot GPUs in the next section.

## What's inside the image

- **Base image:** `pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime` (matches the NVIDIA T4 driver on `g4dn.xlarge`).
- **Pre-baked CLIP weights:** [Dockerfile](Dockerfile) downloads `openai/clip-vit-base-patch16` (~575 MB `model.safetensors`) into `/app/model` during the image build so live Spot GPU jobs load offline in ~1 second instead of fetching from Hugging Face on every run.
- **Scorer script:** [score_menu.py](score_menu.py) scores each dish photo from `1.0` to `10.0` (`>= 8.0` = `APPROVED`, `< 8.0` = `REJECTED`) using two zero-shot quality prompts.

> **Why `--platform linux/amd64`?** AWS `g4dn.xlarge` runs on `x86_64`. Building on an Apple Silicon Mac without `--platform linux/amd64` causes an immediate `exec format error` when AWS Batch starts the container.

## Runtime environment contract

`score_menu.py` reads four environment variables (and writes `scores.json` back next to the photos):

| Variable | Default | Purpose |
|----------|---------|---------|
| `S3_BUCKET` | `kodefood-menu-uploads-kodekloud` | Bucket containing uploaded dish photos |
| `S3_PREFIX` | `uploads/` | Prefix to score (e.g. `uploads/vendor-101/<batch-id>/`) |
| `VENDOR_ID` | `""` | Vendor label recorded inside `scores.json` |
| `AWS_REGION` | `ap-northeast-1` | AWS region for S3 |

Output: `s3://<S3_BUCKET>/<S3_PREFIX>/scores.json`.

## Build and push to Amazon ECR (`ap-northeast-1`)

> **Demo note:** Building and pushing the ~7 GB CUDA + PyTorch + CLIP image takes several minutes on typical internet connections, so in the course walkthrough we pre-build and push this image ahead of time, then inspect it live in the Amazon ECR console.

Run from inside `04-clip-scorer-ecr/`:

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

## Verify in Amazon ECR

Open **Amazon ECR → Repositories → `kodefood-clip-scorer`** in **Tokyo (`ap-northeast-1`)** and confirm the `:latest` image URI is present — or check with the CLI:

```bash
aws ecr describe-images \
  --repository-name kodefood-clip-scorer \
  --region ap-northeast-1
```

Next: [05 — Run the GPU ML scorer on AWS Batch](../05-aws-batch-gpu/05a-aws-batch-gpu-setup/GUIDE.md).
