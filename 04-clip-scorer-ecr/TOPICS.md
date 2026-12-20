# Section 05 — Topics Plan

**Section Name:** `05 — Packaging the GPU ML Model for Amazon ECR`

**Scope:** Bridge from S3 uploads (`03-s3-upload/`) directly to the Data Science team's GPU-powered CLIP model (`openai/clip-vit-base-patch16`), tour the minimal `score_menu.py` worker, explain containerization (`CUDA` + pre-baked weights + `--platform linux/amd64`), and verify the pre-pushed `kodefood-clip-scorer:latest` image in Amazon ECR (`ap-northeast-1`) — ready for Section 06's GPU Job Definition.

## Play order (Theory and Demo)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | From S3 Photos to a GPU Container: The Data Science Handoff | Bridges from Section 04 (photos in `uploads/<vendor-id>/`) to Data Science's ready CLIP model (`openai/clip-vit-base-patch16`, `1.0–10.0` score, `>= 8.0` approved). Explains why AWS Batch runs containers rather than loose `.py` files and introduces the S3-in / env-vars / `scores.json`-out contract. |
| 002 | Demo | `[Demo]` Touring the Minimal GPU ML Scorer (`score_menu.py`) | Quick walkthrough of the 4 small blocks in `04-clip-scorer-ecr/score_menu.py`: GPU check + model load, list/read S3 prefix, zero-shot CLIP scoring (`>= 8.0` gate), and write `scores.json` back to S3. |
| 003 | Video (Theory) | Building a GPU Image and Pushing It to Amazon ECR | Walks through CUDA + PyTorch base image, pre-baking ~575 MB CLIP weights for ~1s offline Spot loads, the `--platform linux/amd64` requirement on Apple Silicon Macs, why we build/push once to private Amazon ECR in Tokyo, and how `ecsInstanceRole` already grants Batch pull access. |
| 004 | Demo | `[Demo]` Dockerfile, Local Build Commands & Verifying the ECR Image | Walks through the short 2-stage `Dockerfile` and the 4 ECR commands (`create-repository`, `docker login`, `docker build --platform linux/amd64`, `docker push`), notes the ~7 GB build/push is pre-completed ahead of time, and inspects the live `kodefood-clip-scorer:latest` image in Amazon ECR. |

## Topic summaries

1. **Video — From S3 Photos to a GPU Container: The Data Science Handoff**  
   Picks up directly after Section 04: dish photos are sitting in private S3, and Data Science hands over their GPU CLIP scorer (`openai/clip-vit-base-patch16`). Explains why AWS Batch needs a self-contained image and defines the simple env-var + `scores.json` interface.

2. **`[Demo]` Touring the Minimal GPU ML Scorer (`score_menu.py`)**  
   Shows only the essential lines of `04-clip-scorer-ecr/score_menu.py` so learners see the exact inputs, GPU check, `>= 8.0` approval decision, and S3 output without wading through boilerplate.

3. **Video — Building a GPU Image and Pushing It to Amazon ECR**  
   Uses the architecture and reference diagrams to explain why pre-baking weights makes the build slow once (~7 GB) but keeps Spot GPU jobs fast (~1s offline load), why `--platform linux/amd64` matters on Apple Silicon, and how `ecsInstanceRole` pulls from private ECR.

4. **`[Demo]` Dockerfile, Local Build Commands & Verifying the ECR Image**  
   Reviews the concise 2-stage `Dockerfile` and copy-paste ECR commands without waiting live on the upload, then verifies the pre-pushed `kodefood-clip-scorer:latest` URI in **Amazon ECR → Repositories** before moving to Section 06's GPU Job Definition.
