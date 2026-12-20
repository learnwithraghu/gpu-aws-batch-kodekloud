# 05 — Run the GPU ML Scorer on AWS Batch

In [04 — Package the GPU ML Model for Amazon ECR](../04-clip-scorer-ecr/), we packaged `openai/clip-vit-base-patch16` into `kodefood-clip-scorer:latest` and verified it in Amazon ECR (`ap-northeast-1`).

This section wires that container image into **AWS Batch Spot GPUs (`g4dn.xlarge`, NVIDIA T4)** and connects the thin restaurant portal across two **self-contained** subfolders:

| Step | Folder | What you build |
|------|--------|----------------|
| **05a** | [05a-aws-batch-gpu-setup](05a-aws-batch-gpu-setup/GUIDE.md) | Dedicated `kodefood-clip-*` AWS Batch GPU stack (IAM job role, GPU Spot compute environment, job queue, GPU job definition) + manual CloudWatch GPU log check. |
| **05b** | [05b-restaurant-portal-batch](05b-restaurant-portal-batch/README.md) | Lightweight Flask portal (`flask` + `boto3` only) that uploads photos to S3, triggers `batch.submit_job()` in `< 1s`, and reads `scores.json` back via **Refresh status**. |

## Decoupled Portal Summary

| Aspect | Detail |
|--------|--------|
| Portal dependencies | `flask`, `boto3` only (no `torch`, `transformers`, or `pillow`) |
| Compute device | NVIDIA Tesla T4 GPU on AWS Batch (`g4dn.xlarge` Spot) |
| Web request behavior | Uploads to S3 + `submit_job()`, returns in `< 1s` |
| Idle GPU cost | `\$0` (`minvCpus = 0`) |
| Results storage | `s3://<bucket>/uploads/<vendor>/<batch>/scores.json` |
