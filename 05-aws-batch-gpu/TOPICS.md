# Section 06 — Topics Plan

**Section Name:** `06 — Running the GPU ML Scorer on AWS Batch`

**Scope:** Wire the pre-pushed `kodefood-clip-scorer:latest` ECR image (`04-clip-scorer-ecr/`) into a dedicated `kodefood-clip-*` AWS Batch GPU stack (`05a`), run a manual Spot GPU job and inspect CloudWatch logs, and connect the lightweight `flask` + `boto3` restaurant portal (`05b`) that triggers `batch.submit_job()` asynchronously and displays `scores.json` results from S3.

## Play order (Theory, Demo, and Lab)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Wiring the GPU Container into AWS Batch | Connect the `kodefood-clip-scorer:latest` ECR image (`04-clip-scorer-ecr/`) to the thin portal via S3 + AWS Batch Spot GPU (`submit_job()` + `scores.json`). |
| 002 | Demo | `[Demo]` Setting Up the AWS Batch GPU Stack and Job Definition (`05a`) | Create `kodefood-clip-batch-job-role`, `kodefood-clip-gpu-ce-spot` (`g4dn.xlarge`, `minvCpus=0`), `kodefood-clip-gpu-queue`, and `kodefood-clip-scorer-job` (`12288 MiB`, 1 GPU). |
| 003 | Demo | `[Demo]` Running a GPU Batch Job and Reading CloudWatch Logs | Submit a manual test job, watch `RUNNABLE -> SUCCEEDED`, and inspect Tesla T4 timings (`CUDA CLIP: ~0.03s/photo`) and `[GPU RUN SUMMARY]` in `/aws/batch/job`. |
| 004 | Demo | `[Demo]` Triggering AWS Batch GPU from the Restaurant Portal (`05b`) | Run `05b-restaurant-portal-batch/app.py`, upload photos, observe instant `< 1s` submit, and click **Refresh status** once Batch finishes to display scores. |
| 005 | Lab | `[Lab]` End-to-End Portal-to-GPU Batch Run and Log Verification | Submit a multi-photo menu batch from `05b`, track the Batch job to `SUCCEEDED`, verify `[GPU RUN SUMMARY]` in `/aws/batch/job`, and confirm scores in the portal. |

## Topic summaries

1. **Video — Wiring the GPU Container into AWS Batch**  
   Shows how the ECR image from Section 05 plugs into a GPU Job Definition, Spot compute environment, and decoupled portal so HTTP requests stay sub-second while GPU workers scale from zero.

2. **`[Demo]` Setting Up the AWS Batch GPU Stack and Job Definition (`05a`)**  
   Follows `05a-aws-batch-gpu-setup/GUIDE.md` in the Tokyo console to wire IAM least-privilege S3 permissions (`kodefood-clip-batch-job-role`), Spot `g4dn.xlarge` (`ECS_AL2023_NVIDIA`), queue, and `12288 MiB` + 1 GPU job definition pointing to `kodefood-clip-scorer:latest`.

3. **`[Demo]` Running a GPU Batch Job and Reading CloudWatch Logs**  
   Runs one manual Batch job and walks through `/aws/batch/job` (`[GPU CHECK]`, per-photo `CUDA CLIP` seconds, and `[GPU RUN SUMMARY]`).

4. **`[Demo]` Triggering AWS Batch GPU from the Restaurant Portal (`05b`)**  
   Runs the lightweight `05b` portal, submits dish photos with a Vendor ID, shows instant response without blocking, and uses **Refresh status** to load `scores.json` once the Batch job succeeds.

5. **`[Lab]` End-to-End Portal-to-GPU Batch Run and Log Verification**  
   Learners run a full end-to-end submission from the `05b` UI, verify the job in AWS Batch + CloudWatch logs, and confirm `APPROVED` / `REJECTED` badges appear in the browser.
