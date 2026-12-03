# 06 — Move the CLIP Menu Scorer to AWS Batch GPU

In [05 — Why GPU?](../05-why-gpu-clip-scorer/), running `openai/clip-vit-base-patch16` synchronously on CPU inside the Flask portal froze the web server and showed why CPU inference cannot scale.

This section decouples ML inference from the restaurant portal and runs CLIP on **AWS Batch Spot GPUs (`g4dn.xlarge`, NVIDIA T4)** across three **self-contained** subfolders:

| Step | Folder | What you build |
|------|--------|----------------|
| **06a** | [06a-clip-scorer-image](06a-clip-scorer-image/README.md) | CUDA PyTorch Docker image with pre-baked CLIP weights and env-var parameterized `score_menu.py`, pushed to Amazon ECR. |
| **06b** | [06b-aws-batch-gpu-setup](06b-aws-batch-gpu-setup/GUIDE.md) | Dedicated `kodefood-clip-*` AWS Batch GPU stack (IAM job role, GPU Spot compute environment, job queue, job definition) + manual CloudWatch GPU log check. |
| **06c** | [06c-restaurant-portal-batch](06c-restaurant-portal-batch/README.md) | Lightweight Flask portal (`flask` + `boto3` only) that uploads photos to S3, triggers `batch.submit_job()` in `< 1s`, and reads `scores.json` back via **Refresh status**. |

## Before (05) vs After (06)

| Aspect | Section 05 (`05-why-gpu-clip-scorer`) | Section 06 (`06-clip-scorer-aws-batch`) |
|--------|--------------------------------------|-----------------------------------------|
| Portal dependencies | `flask`, `boto3`, `pillow`, `torch`, `transformers` | `flask`, `boto3` only |
| Compute device | Local CPU | NVIDIA Tesla T4 GPU on AWS Batch (`g4dn.xlarge` Spot) |
| Web request behavior | Blocks HTTP worker during inference | Uploads to S3 + `submit_job()`, returns in `< 1s` |
| Idle GPU cost | N/A | `\$0` (`minvCpus = 0`) |
| Results storage | Local `menu.json` only | `s3://<bucket>/uploads/<vendor>/<batch>/scores.json` |
