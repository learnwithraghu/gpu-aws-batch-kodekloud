# KodeFood on AWS Batch — Course Syllabus

End-to-end course progression taking **KodeFood** from a manual 24-hour restaurant photo review portal (`01`) to decoupled, GPU-accelerated CLIP scoring on AWS Batch (`g4dn.xlarge` Spot in `ap-northeast-1` Tokyo) (`06`).

> **Maintenance rule:** Keep this file synchronized whenever any section title, video, demo, lab, or topic is added, removed, renamed, or reordered (see [`.agents/skills/tone/SKILL.md`](.agents/skills/tone/SKILL.md)).

## Summary

| Section | Title | Folder | Videos | Demos | Labs | Total |
|---------|-------|--------|--------|-------|------|-------|
| **01** | The Real-World GPU Problem | [`01-restaurant-portal/`](01-restaurant-portal/) | 3 | 1 | 1 | 5 |
| **02** | GPU Fundamentals: From Silicon to Cloud | [`transcript/002/`](transcript/002/) | 7 | 0 | 0 | 7 |
| **03** | AWS Batch Foundations & CPU Pipeline | [`02-aws-batch/`](02-aws-batch/) | 7 | 5 | 0 | 12 |
| **04** | Uploading Restaurant Portal Photos to Amazon S3 | [`03-s3-upload/`](03-s3-upload/) | 1 | 2 | 1 | 4 |
| **05** | Building & Integrating the ML Menu Satisfaction Scorer | [`04-menu-scorer/`](04-menu-scorer/) | 4 | 2 | 1 | 7 |
| **06** | Why CPU Isn't Enough: Real Vision ML (CLIP) and the Case for GPUs | [`05-why-gpu-clip-scorer/`](05-why-gpu-clip-scorer/) | 3 | 2 | 1 | 6 |
| **07** | Moving CLIP Scoring Out of the Portal into AWS Batch GPU | [`06-clip-scorer-aws-batch/`](06-clip-scorer-aws-batch/) | 1 | 4 | 1 | 6 |
| **Total** | | | **26** | **16** | **5** | **47** |

---

## Section 01 — The Real-World GPU Problem

- **Folder:** [`01-restaurant-portal/`](01-restaurant-portal/)
- **Guide:** [`01-restaurant-portal/README.md`](01-restaurant-portal/README.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | [The Course Approach](transcript/001/001-the-course-approach.md) | Follow the work from manual photo review through AWS Batch fundamentals, storage, scoring, the CPU bottleneck, and GPU processing. |
| 002 | Video (Theory) | [The KodeFood Platform](transcript/001/002-the-kodefood-platform.md) | Trace the portal, image storage, scoring process, and separate batch worker, and understand why each part has a distinct responsibility. |
| 003 | Video (Theory) | [The KodeFood Problem: Processing Vendor Images at Scale](transcript/001/003-processing-vendor-images-at-scale.md) | Focus on the scale problem: a growing human-review queue, limits of simple image checks, and rising effort as richer analysis is applied across more photos. |
| 004 | Demo | `[Demo]` Building and Running the KodeFood Restaurant Portal in Docker | Build and run `01-restaurant-portal/` in Docker, upload dish photos, and observe the 24-hour Menu Catalog team confirmation. |
| 005 | Lab | `[Lab]` Stage and Submit a Dish Photo Batch Locally | Run the portal container locally, stage sample and custom dish photos, submit a menu update, and reset the desk. |

---

## Section 02 — GPU Fundamentals: From Silicon to Cloud

- **Transcripts:** [`transcript/002/`](transcript/002/)
- **Topics:** [`02-gpu-fundamentals/TOPICS.md`](02-gpu-fundamentals/TOPICS.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | [Why Not Just Call OpenAI or Claude for Image Scoring?](transcript/002/001-why-not-call-openai-or-claude-api.md) | Debate using hosted vision APIs (unit economics, rate limits, model drift, data boundaries) vs. owning a focused catalog scorer. |
| 002 | Video (Theory) | [Choosing an In-House Model — And the First Question Data Science Asks](transcript/002/002-building-in-house-and-the-gpu-question.md) | Make the build-vs.-buy engineering decision and arrive at the first question Data Science asks: *"Do we have GPUs?"* |
| 003 | Video (Theory) | [What Is a GPU, Really?](transcript/002/003-what-is-a-gpu-really.md) | Establish a clear mental model of what a GPU is and the role it plays in computing. |
| 004 | Video (Theory) | [Why Our Image Scoring Model Needs a GPU](transcript/002/004-why-our-image-scoring-model-needs-a-gpu.md) | Answer the fundamental question of why KodeFood's image-scoring model needs parallel GPU compute rather than simple sequential checks. |
| 005 | Video (Theory) | [CPU vs GPU: Why We Need Both](transcript/002/005-cpu-vs-gpu-why-we-need-both.md) | Compare the distinct roles of CPUs and GPUs and why systems often use both. |
| 006 | Video (Theory) | [Inside the GPU: Hardware Explained](transcript/002/006-inside-the-gpu-hardware-explained.md) | Introduce the major hardware ideas inside a GPU and how they relate to its role as a processor. |
| 007 | Video (Theory) | [GPUs in the Cloud](transcript/002/007-gpus-in-the-cloud.md) | Compare GPU-backed virtual machines, managed ML environments, and job-based services across cloud providers. |

---

## Section 03 — AWS Batch Foundations & CPU Pipeline

- **Transcripts:** [`transcript/003/`](transcript/003/)
- **Folder:** [`02-aws-batch/`](02-aws-batch/)
- **Guides:** [`02-aws-batch/README.md`](02-aws-batch/README.md) · [`01`](02-aws-batch/01-region-roles-and-network/GUIDE.md) · [`02`](02-aws-batch/02-create-the-compute-environment/GUIDE.md) · [`03`](02-aws-batch/03-create-the-job-queue/GUIDE.md) · [`04`](02-aws-batch/04-create-the-job-definition/GUIDE.md) · [`05`](02-aws-batch/05-submit-the-first-job/GUIDE.md) · [`06`](02-aws-batch/06-create-a-gpu-spot-environment/GUIDE.md) · [`07`](02-aws-batch/07-create-the-gpu-queue-and-job/GUIDE.md) · [`08`](02-aws-batch/08-submit-the-gpu-job/GUIDE.md) · [`09`](02-aws-batch/09-clean-up/GUIDE.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | [Why Not Just Run Jobs on EC2, Lambda, or ECS?](transcript/003/001-why-not-run-jobs-on-ec2-lambda-or-ecs.md) | Compare self-managed EC2, short event-driven Lambda functions, and always-on ECS services to surface the gap for queued finite jobs. |
| 002 | Video (Theory) | [What Is AWS Batch, Really?](transcript/003/002-what-is-aws-batch-really.md) | Introduce AWS Batch for finite, bursty workloads with scale-to-zero, and explain why we validate a clean CPU pipeline foundation first. |
| 003 | Video (Theory) | [Inside AWS Batch: How a Job Gets From Submission to Execution](transcript/003/003-inside-aws-batch-submission-to-execution.md) | Unpack Job Definitions, Jobs, Job Queues, and Compute Environments using the KodeFood kitchen model. |
| 004 | Video (Theory) | [Where Your Jobs Actually Run: Choosing a Compute Environment](transcript/003/004-choosing-a-compute-environment.md) | Weigh infrastructure control against operational overhead across Fargate, EC2, ECS Managed Instances, and EKS behind one Batch queue interface. |
| 005 | Demo | `[Demo]` Verify Region, IAM Roles, Network, and Log Group | Confirm Tokyo (`ap-northeast-1`), `ecsInstanceRole`, `AWSServiceRoleForBatch`, VPC/subnet/SG, and `/aws/batch/job` (`02-aws-batch/01-region-roles-and-network/GUIDE.md`). |
| 006 | Demo | `[Demo]` Create a CPU Compute Environment | Build the managed CPU compute environment (`kodefood-ce`, `minvCpus=0`) in the AWS Console (`02-aws-batch/02-create-the-compute-environment/GUIDE.md`). |
| 007 | Demo | `[Demo]` Create a Job Queue | Create `kodefood-queue` and wire it to the CPU compute environment (`02-aws-batch/03-create-the-job-queue/GUIDE.md`). |
| 008 | Video (Theory) | [Anatomy of a Job Definition](transcript/003/008-anatomy-of-a-job-definition.md) | Unpack container image, CPU/memory scheduling contract, split IAM permissions, logging, timeouts/retries, and immutable revisions. |
| 009 | Demo | `[Demo]` Create a CPU Job Definition | Register `kodefood-job` in the AWS Console with container image, resource limits, and logging (`02-aws-batch/04-create-the-job-definition/GUIDE.md`). |
| 010 | Video (Theory) | [How Batch Schedules Your Jobs](transcript/003/010-how-batch-schedules-your-jobs.md) | Trace lifecycle states (`SUBMITTED`, `PENDING`, `RUNNABLE`, `STARTING`, `RUNNING`, `SUCCEEDED`/`FAILED`) and placement vs. application debugging. |
| 011 | Demo | `[Demo]` Submit Your First CPU Job and Read Logs | Submit a job to `kodefood-queue`, observe state transitions, and inspect output in `/aws/batch/job` (`02-aws-batch/05-submit-the-first-job/GUIDE.md`). |
| 012 | Video (Theory) | [More AWS Batch Features: Array Jobs and Job Dependencies](transcript/003/012-array-jobs-and-job-dependencies.md) | Lightweight overview of two built-in AWS Batch features beyond single jobs—Array Jobs for parallel fan-out and Job Dependencies for ordered stages—when workloads grow past KodeFood's single-job pipeline. |

---

## Section 04 — Uploading Restaurant Portal Photos to Amazon S3

- **Transcript:** [`transcript/004/`](transcript/004/)
- **Folder:** [`03-s3-upload/`](03-s3-upload/)
- **Guides:** [`03-s3-upload/README.md`](03-s3-upload/README.md) · [`03a-create-s3-bucket/GUIDE.md`](03-s3-upload/03a-create-s3-bucket/GUIDE.md) · [`03b-restaurant-portal-s3/README.md`](03-s3-upload/03b-restaurant-portal-s3/README.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | [Where Do the Photos Live? Adding S3 as the Intermediate Layer](transcript/004/001-where-do-the-photos-live-s3.md) | Explain why direct portal-to-Batch uploads fail, why private S3 (`uploads/<vendor-id>/`) bridges portal and compute, and how frontend work proceeds in parallel with Data Science. |
| 002 | Demo | `[Demo]` Creating the Private S3 Bucket in Tokyo (`03a`) | Create `kodefood-menu-uploads-kodekloud` in `ap-northeast-1` with Block All Public Access and verify CLI access (`03a-create-s3-bucket/GUIDE.md`). |
| 003 | Demo | `[Demo]` Running the S3-Wired Restaurant Portal on EC2 (`03b`) | Reuse the same EC2 instance via `setup.sh` (with its attached IAM role, `--network host`), add Vendor ID + `boto3` upload to `uploads/<vendor-id>/`, and keep the 24-hour UI unchanged. |
| 004 | Lab | `[Lab]` Submit Vendor Dish Batches and Verify S3 Keys | Run `03b` on the same EC2 instance (or locally/Docker), submit photos with a Vendor ID, and verify objects under `s3://kodefood-menu-uploads-kodekloud/uploads/<vendor-id>/`. |

---

## Section 05 — Building & Integrating the ML Menu Satisfaction Scorer

- **Folder:** [`04-menu-scorer/`](04-menu-scorer/)
- **Topics & Guides:** [`04-menu-scorer/TOPICS.md`](04-menu-scorer/TOPICS.md) · [`04-menu-scorer/README.md`](04-menu-scorer/README.md) · [`04b-restaurant-portal-scorer/README.md`](04-menu-scorer/04b-restaurant-portal-scorer/README.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | From 24-Hour Manual Review to Instant Menu Scoring | Why KodeFood replaces manual menu-team checks with an automated photo satisfaction score (24h → 3h). |
| 002 | Video (Theory) | How the Menu Scorer Turns Pixels into a 1–10 Score | Resizing to grayscale, extracting brightness, contrast, and sharpness features, combining with weights + bias, and running on CPU. |
| 003 | Demo | `[Demo]` Scoring the Top 5 Latest S3 Uploads on CPU with `uv` | Walk through `04-menu-scorer/score_menu.py` (`LastModified` top-5 sort, CPU log) and run `uv run 04-menu-scorer/score_menu.py`. |
| 004 | Video (Theory) | Designing the 8.0 Quality Gate: Approved vs Rejected Decisions | Why threshold selection matters in catalog pipelines and how `< 8.0` rejection feedback differs from `>= 8.0` approvals. |
| 005 | Lab | `[Lab]` Upload Dish Photos and Tune the 8.0 Threshold | Learners upload from the 10-photo `images/` set (4 approved, 6 rejected), run `score_menu.py`, and observe how changing `THRESHOLD` shifts outcomes. |
| 006 | Video (Theory) | Plugging the Scorer into the Restaurant Portal Architecture | How `04b-restaurant-portal-scorer` uploads batches to `uploads/<vendor-id>/`, reads photos directly back from S3, and returns instant UI feedback. |
| 007 | Demo | `[Demo]` Instant S3-Backed Menu Scoring in the Restaurant Portal (`04b`) | Run `uv run 04-menu-scorer/04b-restaurant-portal-scorer/app.py`, verify `APPROVED` (3-hour app reflection) vs `REJECTED` badges in the UI, and tee up Section 05 (real CLIP model on CPU). |

---

## Section 06 — Why CPU Isn't Enough: Real Vision ML (CLIP) and the Case for GPUs

- **Folder:** [`05-why-gpu-clip-scorer/`](05-why-gpu-clip-scorer/)
- **Topics & Guide:** [`05-why-gpu-clip-scorer/TOPICS.md`](05-why-gpu-clip-scorer/TOPICS.md) · [`05-why-gpu-clip-scorer/README.md`](05-why-gpu-clip-scorer/README.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Beyond Brightness and Contrast: Why Real Catalogs Need Deep Vision Models | Why simple Pillow heuristics fall short and how Vision Transformers (`openai/clip-vit-base-patch16`, 150M params, 196 patches, 12 layers) evaluate photo quality semantically. |
| 002 | Video (Theory) | Zero-Shot Quality Scoring with CLIP and PyTorch | Walk through `05-why-gpu-clip-scorer/score_menu.py`: quality prompts, softmax → `1.0–10.0`, and `DEVICE = "cuda" if torch.cuda.is_available() else "cpu"`. |
| 003 | Demo | `[Demo]` Running CLIP Inside the Restaurant Portal on CPU | Run `uv run 05-why-gpu-clip-scorer/app.py`, submit photos with a Vendor ID, and observe the portal pausing on `Updating menu...` while keeping the browser UI clean for users. |
| 004 | Demo | `[Demo]` Reading the Terminal Logs to Diagnose the CPU Bottleneck | Walk through `[MODEL]` (150M params, load time, CPU threads), `[PHOTO i/N]` (`S3 upload`/`S3 read` vs `CLIP CPU inference`), and `[CPU BOTTLENECK SUMMARY]` (`Total request blocked`, `Total S3 I/O time`, `Total CLIP CPU time`). |
| 005 | Video (Theory) | Why You Can't Just Use CPU (or Run ML Inside Your Web Server) | Two scaling walls shown in the logs: sequential CPU matrix math vs parallel GPU compute, and synchronous HTTP worker blocking — motivating decoupled **AWS Batch GPU** workers next. |
| 006 | Lab | `[Lab]` Benchmark Multi-Photo CLIP Batches on CPU and Measure Blocking Time | Submit 1, 3, and 5 photos in `05-why-gpu-clip-scorer`, compare `Total S3 I/O time` vs `Total CLIP CPU time` and `Total request blocked`, and observe linear latency growth on CPU. |

---

## Section 07 — Moving CLIP Scoring Out of the Portal into AWS Batch GPU

- **Folder:** [`06-clip-scorer-aws-batch/`](06-clip-scorer-aws-batch/)
- **Topics & Guides:** [`06-clip-scorer-aws-batch/TOPICS.md`](06-clip-scorer-aws-batch/TOPICS.md) · [`06-clip-scorer-aws-batch/README.md`](06-clip-scorer-aws-batch/README.md) · [`06a`](06-clip-scorer-aws-batch/06a-clip-scorer-image/README.md) · [`06b`](06-clip-scorer-aws-batch/06b-aws-batch-gpu-setup/GUIDE.md) · [`06c`](06-clip-scorer-aws-batch/06c-restaurant-portal-batch/README.md)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Decoupling ML Inference from the Web App | Architecture shift from Section 05: moving PyTorch/CLIP out of Flask into S3 + AWS Batch GPU (`submit_job()` + `scores.json`). |
| 002 | Demo | `[Demo]` Packaging the GPU CLIP Scorer and Pushing to ECR (`06a`) | Walk through `06a-clip-scorer-image/` (`pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime`, pre-baked weights, `S3_BUCKET`/`S3_PREFIX`/`VENDOR_ID` env vars) and build/push `linux/amd64` to Amazon ECR with local Docker. |
| 003 | Demo | `[Demo]` Setting Up the AWS Batch GPU Stack (`06b`) | Create `kodefood-clip-batch-job-role`, `kodefood-clip-gpu-ce-spot` (`g4dn.xlarge`, `minvCpus=0`), `kodefood-clip-gpu-queue`, and `kodefood-clip-scorer-job` (`12288 MiB`, 1 GPU). |
| 004 | Demo | `[Demo]` Running a GPU Batch Job and Reading CloudWatch Logs | Submit a manual test job, watch `RUNNABLE -> SUCCEEDED`, and compare Tesla T4 CloudWatch timings (`CUDA CLIP: ~0.03s/photo`) against Section 05 CPU logs. |
| 005 | Demo | `[Demo]` Triggering AWS Batch GPU from the Restaurant Portal (`06c`) | Run `06c-restaurant-portal-batch/app.py`, upload photos, observe instant `< 1s` submit, and click **Refresh status** once Batch finishes to display scores. |
| 006 | Lab | `[Lab]` End-to-End Portal-to-GPU Batch Run and Log Verification | Submit a multi-photo menu batch from `06c`, track the Batch job to `SUCCEEDED`, verify `[GPU RUN SUMMARY]` in `/aws/batch/job`, and confirm scores in the portal. |
