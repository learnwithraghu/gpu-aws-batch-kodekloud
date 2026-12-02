# Restaurant portal with instant S3 menu scoring

Self-contained demo combining the KodeFood back office with [score_menu.py](score_menu.py). When you click **Update our menu**, every dish photo is uploaded to `s3://kodefood-menu-uploads-kodekloud/uploads/<vendor-id>/`, read directly back from S3, and scored immediately on CPU (`1.0–10.0`) right in front of the user.

Confirm your local AWS credentials are configured (`aws configure`) and the bucket `kodefood-menu-uploads-kodekloud` exists in `ap-northeast-1`.

## Run with `uv`

From the **repo root**:

```bash
uv run 04-menu-scorer/04b-restaurant-portal-scorer/app.py
```

## Or run with Python `venv`

```bash
cd 04-menu-scorer/04b-restaurant-portal-scorer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Or run in Docker

From the **repo root**:

```bash
docker build -f 04-menu-scorer/04b-restaurant-portal-scorer/Dockerfile -t kodefood-portal-scorer:latest .
eval "$(aws configure export-credentials --format env)"
docker run --rm --name kodefood-portal-scorer \
  -p 8000:8000 \
  -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY -e AWS_SESSION_TOKEN \
  -e AWS_DEFAULT_REGION=ap-northeast-1 \
  kodefood-portal-scorer:latest
```

## What to click

1. Open http://127.0.0.1:8000.
2. Pick a sample photo (or upload one from `images/`) and write its name, then click **Add to this update**.
3. Enter a **Vendor ID** (for example `vendor-101`) and click **Update our menu**.
4. Each dish immediately displays its S3-scored badge (`APPROVED · 10.0/10` or `REJECTED · 7.0/10`) directly in the UI, and approved images state that they will automatically reflect on the KodeFood app within 3 hours.
5. Click **Start another update** to clear the local desk while leaving the uploaded photos in S3.
