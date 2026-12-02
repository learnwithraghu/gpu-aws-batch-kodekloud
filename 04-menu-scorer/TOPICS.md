# Section 04 — Topics Plan

**Section Name:** `04 — Building the ML Menu Satisfaction Scorer`  
*(Alternative concise name: `04 — Automating Menu Photo Review with an ML Scorer`)*

**Scope:** Build and test a minimal ML scoring script (`score_menu.py`) on CPU against the top 5 latest dish photos uploaded to S3 (`s3://kodefood-menu-uploads-kodekloud/uploads/`) in Step 03, apply the `8.0` satisfaction threshold (`APPROVED` vs `REJECTED`), and prepare to move this workload onto GPU on AWS Batch in Section 05.

## Play order (Theory, Demo, and Lab)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | From Manual 24-Hour Review to Automated Menu Scoring | Why KodeFood replaces manual menu-team checks with an automated photo satisfaction score. |
| 002 | Video (Theory) | How the Menu Satisfaction Model Turns Pixels into a 1–10 Score | Extracting brightness, contrast, and sharpness features from an image and scoring with weights and bias. |
| 003 | Demo | `[Demo]` Building and Running the ML Menu Scorer with `uv` | Walk through `04-menu-scorer/score_menu.py` and run `uv run 04-menu-scorer/score_menu.py` against the top 5 latest uploads in S3. |
| 004 | Video (Theory) | Designing the 8.0 Quality Gate: Approved vs Rejected Decisions | Why threshold selection matters in catalog pipelines and how `< 8.0` rejection messages differ from `>= 8.0` approvals. |
| 005 | Lab | `[Lab]` Score Uploaded Dish Photos and Tune the 8.0 Threshold | Learners run the scorer with `uv`, inspect `< 8.0` vs `>= 8.0` outcomes, and test their own photos uploaded via the portal. |
| 006 | Video (Theory) | From CPU to GPU: Why We Run Locally on CPU Before AWS Batch | Keeping `score_image()` independent of storage and compute so moving from local CPU to GPU on AWS Batch in Step 05 is seamless. |
| 007 | Demo | `[Demo]` Scoring the Top 5 Latest Vendor Photos in S3 on CPU | Run `uv run 04-menu-scorer/score_menu.py` against `kodefood-menu-uploads-kodekloud` and preview the handoff to GPU on AWS Batch in Section 05. |

## Topic summaries

1. **Video — From Manual 24-Hour Review to Automated Menu Scoring**  
   Connects directly from Step 03 (photos landing in S3). Explains what slows down manual review and why a fast, consistent ML quality score unblocks restaurant onboarding.

2. **Video — How the Menu Satisfaction Model Turns Pixels into a 1–10 Score**  
   Introduces the minimal ML pipeline in plain terms: resizing to grayscale, measuring three visual signals (brightness, contrast, sharpness), and combining them with learned weights + bias into a `1.0–10.0` score.

3. **`[Demo]` Building and Running the ML Menu Scorer with `uv`**  
   Shows `04-menu-scorer/score_menu.py`, explains how PEP 723 metadata lets `uv run` handle dependencies automatically, and runs the script against the top 5 latest S3 uploads to show both `[REJECTED]` and `[APPROVED]` outputs.

4. **Video — Designing the 8.0 Quality Gate: Approved vs Rejected Decisions**  
   Explains why a continuous ML score needs a clear business decision boundary (`8.0`) and actionable feedback when a dish photo is rejected (`< 8.0`) vs accepted (`>= 8.0`).

5. **`[Lab]` Score Uploaded Dish Photos and Tune the 8.0 Threshold**  
   Hands-on exercise where students run `uv run 04-menu-scorer/score_menu.py`, upload new food photos through the portal, and observe how changing `THRESHOLD` shifts which photos are approved or rejected.

6. **Video — From CPU to GPU: Why We Run Locally on CPU Before AWS Batch**  
   Highlights why `score_menu.py` logs CPU execution today while keeping `score_image()` clean and modular—ready to scale onto GPU containers on AWS Batch in Section 05.

7. **`[Demo]` Scoring the Top 5 Latest Vendor Photos in S3 on CPU**  
   Runs `uv run 04-menu-scorer/score_menu.py` against the S3 bucket created in Step 03 (`kodefood-menu-uploads-kodekloud`) and hands off to Section 05: running this scorer automatically on GPU in AWS Batch.
