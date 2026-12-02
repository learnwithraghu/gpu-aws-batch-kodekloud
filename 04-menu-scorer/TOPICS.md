# Section 04 — Topics Plan

**Section Name:** `04 — Building & Integrating the ML Menu Satisfaction Scorer`  
*(Alternative concise name: `04 — Automating Menu Photo Review with an ML Scorer`)*

**Scope:** Build and test a minimal 75-line CPU scoring script (`04-menu-scorer/score_menu.py`) against the top 5 latest dish photos uploaded to S3 (`s3://kodefood-menu-uploads-kodekloud/uploads/`) in Step 03, apply the `8.0` quality gate (`APPROVED` vs `REJECTED`), and integrate it into the restaurant portal (`04b-restaurant-portal-scorer`) with instant scores and 3-hour app reflection before moving to a real CLIP model in Section 05.

## Play order (Theory, Demo, and Lab)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | From 24-Hour Manual Review to Instant Menu Scoring | Why KodeFood replaces manual menu-team checks with an automated photo satisfaction score (24h → 3h). |
| 002 | Video (Theory) | How the Menu Scorer Turns Pixels into a 1–10 Score | Resizing to grayscale, extracting brightness, contrast, and sharpness features, combining with weights + bias, and running on CPU. |
| 003 | Demo | `[Demo]` Scoring the Top 5 Latest S3 Uploads on CPU with `uv` | Walk through `04-menu-scorer/score_menu.py` (`LastModified` top-5 sort, CPU log) and run `uv run 04-menu-scorer/score_menu.py`. |
| 004 | Video (Theory) | Designing the 8.0 Quality Gate: Approved vs Rejected Decisions | Why threshold selection matters in catalog pipelines and how `< 8.0` rejection feedback differs from `>= 8.0` approvals. |
| 005 | Lab | `[Lab]` Upload Dish Photos and Tune the 8.0 Threshold | Learners upload from the 10-photo `images/` set (4 approved, 6 rejected), run `score_menu.py`, and observe how changing `THRESHOLD` shifts outcomes. |
| 006 | Video (Theory) | Plugging the Scorer into the Restaurant Portal Architecture | How `04b-restaurant-portal-scorer` uploads batches to `uploads/<vendor-id>/`, reads photos directly back from S3, and returns instant UI feedback. |
| 007 | Demo | `[Demo]` Instant S3-Backed Menu Scoring in the Restaurant Portal (`04b`) | Run `uv run 04-menu-scorer/04b-restaurant-portal-scorer/app.py`, verify `APPROVED` (3-hour app reflection) vs `REJECTED` badges in the UI, and tee up Section 05 (real CLIP model on CPU). |

## Topic summaries

1. **Video — From 24-Hour Manual Review to Instant Menu Scoring**  
   Connects directly from Step 03 (photos landing under `uploads/<vendor-id>/` in S3). Explains what slows down manual review and how automated scoring cuts the customer-menu wait from 24 hours down to 3 hours for approved photos.

2. **Video — How the Menu Scorer Turns Pixels into a 1–10 Score**  
   Introduces the minimal ML pipeline in plain terms: resizing to grayscale, measuring three visual signals (brightness, contrast, sharpness), and combining them with weights + bias on CPU into a `1.0–10.0` score.

3. **`[Demo]` Scoring the Top 5 Latest S3 Uploads on CPU with `uv`**  
   Walks through the minimal 75-line `04-menu-scorer/score_menu.py`, explains how PEP 723 metadata lets `uv run` handle dependencies automatically, highlights the `[DEVICE] Running on CPU` log, and scores the top 5 latest S3 uploads sorted by `LastModified`.

4. **Video — Designing the 8.0 Quality Gate: Approved vs Rejected Decisions**  
   Explains why a continuous ML score needs a clear business decision boundary (`8.0`) and actionable feedback when a dish photo is rejected (`< 8.0`) vs accepted (`>= 8.0`).

5. **`[Lab]` Upload Dish Photos and Tune the 8.0 Threshold**  
   Hands-on exercise where students upload photos from the 10-photo `images/` set (4 approved, 6 rejected) through the portal, run `uv run 04-menu-scorer/score_menu.py`, and observe how changing `THRESHOLD` shifts approvals and rejections.

6. **Video — Plugging the Scorer into the Restaurant Portal Architecture**  
   Shows how `04b-restaurant-portal-scorer` keeps `score_image()` separate from S3 storage and Flask routes—uploading each batch under `uploads/<vendor-id>/`, reading bytes back from S3, and scoring immediately.

7. **`[Demo]` Instant S3-Backed Menu Scoring in the Restaurant Portal (`04b`)**  
   Runs `uv run 04-menu-scorer/04b-restaurant-portal-scorer/app.py`, submits photos with a Vendor ID, shows instant `APPROVED` (with the 3-hour reflection message) and `REJECTED` badges in the browser, and sets up Section 05: replacing Pillow stats with a real Vision Transformer (CLIP) to see why CPU isn't enough.
