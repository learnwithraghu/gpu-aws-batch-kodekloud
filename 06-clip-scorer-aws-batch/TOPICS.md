# Section 06 — Topics Plan

**Section Name:** `06 — Moving CLIP Scoring Out of the Portal into AWS Batch GPU`

**Scope:** Decouple `openai/clip-vit-base-patch16` from the Flask restaurant portal (`05`) into a containerized GPU worker pushed to Amazon ECR (`06a`), configure dedicated `kodefood-clip-*` AWS Batch GPU resources (`06b`), and wire a lightweight `flask` + `boto3` portal (`06c`) that triggers `batch.submit_job()` asynchronously and inspects GPU CloudWatch logs and S3 `scores.json` results.

## Play order (Theory, Demo, and Lab)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Decoupling ML Inference from the Web App | Architecture shift from Section 05: moving PyTorch/CLIP out of Flask into S3 + AWS Batch GPU (`submit_job()` + `scores.json`). |
| 002 | Demo | `[Demo]` Packaging the GPU CLIP Scorer and Pushing to ECR (`06a`) | Walk through `06a-clip-scorer-image/` (`pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime`, pre-baked weights, `S3_BUCKET`/`S3_PREFIX`/`VENDOR_ID` env vars) and build/push to ECR via keyless AWS CodeBuild (`buildspec.yml`, `kodefood-clip-codebuild-role`). |
| 003 | Demo | `[Demo]` Setting Up the AWS Batch GPU Stack (`06b`) | Create `kodefood-clip-batch-job-role`, `kodefood-clip-gpu-ce-spot` (`g4dn.xlarge`, `minvCpus=0`), `kodefood-clip-gpu-queue`, and `kodefood-clip-scorer-job` (`12288 MiB`, 1 GPU). |
| 004 | Demo | `[Demo]` Running a GPU Batch Job and Reading CloudWatch Logs | Submit a manual test job, watch `RUNNABLE -> SUCCEEDED`, and compare Tesla T4 CloudWatch timings (`CUDA CLIP: ~0.03s/photo`) against Section 05 CPU logs. |
| 005 | Demo | `[Demo]` Triggering AWS Batch GPU from the Restaurant Portal (`06c`) | Run `06c-restaurant-portal-batch/app.py`, upload photos, observe instant `< 1s` submit, and click **Refresh status** once Batch finishes to display scores. |
| 006 | Lab | `[Lab]` End-to-End Portal-to-GPU Batch Run and Log Verification | Submit a multi-photo menu batch from `06c`, track the Batch job to `SUCCEEDED`, verify `[GPU RUN SUMMARY]` in `/aws/batch/job`, and confirm scores in the portal. |

## Topic summaries

1. **Video — Decoupling ML Inference from the Web App**  
   Shows the before/after architecture between Section 05 and Section 06: removing `torch` and `transformers` from the web server so HTTP requests stay sub-second while GPU workers scale independently.

2. **`[Demo]` Packaging the GPU CLIP Scorer and Pushing to ECR (`06a`)**  
   Walks through the minimal `score_menu.py` worker and `Dockerfile` that bakes in `openai/clip-vit-base-patch16` weights and reads `S3_BUCKET`, `S3_PREFIX`, and `VENDOR_ID` from environment variables.

3. **`[Demo]` Setting Up the AWS Batch GPU Stack (`06b`)**  
   Follows `06b-aws-batch-gpu-setup/GUIDE.md` in the Tokyo console to wire IAM least-privilege S3 permissions (`kodefood-clip-batch-job-role`), Spot `g4dn.xlarge` (`ECS_AL2023_NVIDIA`), queue, and `12288 MiB` + 1 GPU job definition.

4. **`[Demo]` Running a GPU Batch Job and Reading CloudWatch Logs**  
   Runs one manual Batch job and walks through `/aws/batch/job` (`[GPU CHECK]`, per-photo `CUDA CLIP` seconds, `Peak GPU memory`, and `[GPU RUN SUMMARY]`) to showcase the GPU speedup over CPU.

5. **`[Demo]` Triggering AWS Batch GPU from the Restaurant Portal (`06c`)**  
   Runs the lightweight `06c` portal, submits dish photos with a Vendor ID, shows instant response without blocking, and uses **Refresh status** to load `scores.json` once the Batch job succeeds.

6. **`[Lab]` End-to-End Portal-to-GPU Batch Run and Log Verification**  
   Learners run a full end-to-end submission from the `06c` UI, verify the job in AWS Batch + CloudWatch logs, and confirm `APPROVED` / `REJECTED` badges appear in the browser.
