# Restaurant portal (S3 upload)

This is the same KodeFood back office from [01 — Restaurant portal](../../01-restaurant-portal/), wired with `boto3` so when a restaurant submits its update with a **Vendor ID**, all dish photos in that update are uploaded to `s3://kodefood-menu-uploads-kodekloud/uploads/<vendor-id>/` in **Tokyo (`ap-northeast-1`)**. For restaurant users, the workflow feels unchanged: they still see the 24-hour Menu Catalog team confirmation message with no AWS or S3 details exposed in the UI.

Complete [03a — Create the S3 bucket](../03a-create-s3-bucket/GUIDE.md) first, and confirm your local AWS credentials are configured (`aws configure`).

## What changed from 01

- `requirements.txt` adds `boto3` (`boto3==1.37.18`).
- `app.py` stages each dish photo locally when you click **Add to this update**, requires a **Vendor ID** when you click **Update our menu**, uploads all photos in the batch to `uploads/<vendor-id>/` in S3 (rolling back partial uploads if an error occurs), shows the same 24-hour Menu Catalog team confirmation message with no S3 details in the browser UI, and leaves S3 objects intact when you click **Start another update**.
- `templates/index.html` adds the **Vendor ID** field above **Update our menu** and displays the 24-hour Menu Catalog team confirmation message; `static/style.css` is an untouched copy from `01-restaurant-portal`.

## Run on the same EC2 instance (recommended)

Reuse the **`kodefood-restaurant-portal`** EC2 instance from Section 01:

1. Ensure the EC2 instance has an IAM role attached with permission to upload to your S3 bucket (keep the current role if it already has S3 access, or attach one via **EC2 → Instances → Actions → Security → Modify IAM role**). No `aws configure` keys are needed on EC2.
2. Connect via **EC2 Instance Connect**, update the repo, and run [`setup.sh`](setup.sh):

```bash
cd ~/gpu-aws-batch-kodekloud && git pull --ff-only && bash 03-s3-upload/03b-restaurant-portal-s3/setup.sh
```

If you chose a custom bucket name in `03a`:

```bash
S3_BUCKET=your-bucket-name bash 03-s3-upload/03b-restaurant-portal-s3/setup.sh
```

`setup.sh` stops the previous `kodefood-restaurant-portal` container to free port `8000`, builds `kodefood-restaurant-portal-s3:latest`, and runs it with `--network host` so `boto3` picks up the EC2 instance's IAM role credentials automatically via IMDSv2.

3. Open `http://<EC2_PUBLIC_IP>:8000` in your browser and follow container logs with:

```bash
sudo docker logs -f kodefood-restaurant-portal-s3
```

## Run locally with Python

```bash
cd 03-s3-upload/03b-restaurant-portal-s3
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

If you chose a custom bucket name in `03a`:

```bash
S3_BUCKET=your-bucket-name python app.py
```

If `01-restaurant-portal` is still running on port `8000`:

```bash
PORT=8001 python app.py
```

## Or run in Docker

From the **repo root**:

```bash
docker build -f 03-s3-upload/03b-restaurant-portal-s3/Dockerfile -t kodefood-restaurant-portal-s3:latest .
```

Run the container, exporting your local AWS CLI credentials at runtime (so no keys are baked into the image):

```bash
eval "$(aws configure export-credentials --format env)"
docker run --rm --name kodefood-restaurant-portal-s3 \
  -p 8000:8000 \
  -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY -e AWS_SESSION_TOKEN \
  -e AWS_DEFAULT_REGION=ap-northeast-1 \
  -e S3_BUCKET=kodefood-menu-uploads-kodekloud \
  kodefood-restaurant-portal-s3:latest
```

Stop and clean up the container and image:

```bash
docker rm -f kodefood-restaurant-portal-s3 2>/dev/null || true
docker rmi -f kodefood-restaurant-portal-s3:latest 2>/dev/null || true
```

## What to click and verify in S3

1. Open `http://<EC2_PUBLIC_IP>:8000` (or http://127.0.0.1:8000 when running locally).
2. Pick a sample photo, or upload your own.
3. Write the name of that photo and choose **Add to this update**. Repeat for any additional dishes (no S3 message appears in the UI).
4. Enter a **Vendor ID** (for example `vendor-101`), then choose **Update our menu**. Confirm the page shows the 24-hour **Menu Catalog team** review message (unchanged from the user's point of view), while your terminal logs show `Uploaded to s3://kodefood-menu-uploads-kodekloud/uploads/vendor-101/...`.
5. Open **Amazon S3** → **`kodefood-menu-uploads-kodekloud`** → **`uploads/vendor-101/`** in the AWS Console (or run `aws s3 ls s3://kodefood-menu-uploads-kodekloud/uploads/vendor-101/ --region ap-northeast-1`) to verify all uploaded photos are stored under that Vendor ID folder.
6. **Start another update** clears the local desk while keeping the uploaded photos in S3, ready for step 04 (AWS Batch GPU-powered ML scoring).
