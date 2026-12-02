# 04 — ML menu satisfaction scorer

A minimal ML scoring script ([score_menu.py](score_menu.py)) that fetches the **top 5 latest** dish photos uploaded to `s3://kodefood-menu-uploads-kodekloud/uploads/` in step 03 and evaluates each on a **1.0–10.0** menu satisfaction scale using three visual quality features: **brightness**, **contrast**, and **sharpness**.

In module **05**, this same scoring code moves onto **AWS Batch with GPU**. In this module, the scorer runs on **CPU** (highlighted in the logs) so we can build and test it first.

## Decision rule

- **Score `>= 8.0` (`APPROVED`)**: High menu satisfaction — dish photo can be used in the KodeFood app.
- **Score `< 8.0` (`REJECTED`)**: Low menu satisfaction — dish photo cannot be used in the app and needs a brighter, clearer photo.

## Run with `uv`

From the repo root (make sure your AWS credentials are configured with `aws configure` and you uploaded photos in step 03):

```bash
uv run 04-menu-scorer/score_menu.py
```

Or create a virtual environment in `04-menu-scorer/` with `uv`:

```bash
cd 04-menu-scorer
uv venv
uv pip install -r requirements.txt
uv run score_menu.py
```

## Frontend portal integration

To run the restaurant portal with instant S3-backed scoring directly in the browser UI, see [04b-restaurant-portal-scorer](04b-restaurant-portal-scorer/README.md).
