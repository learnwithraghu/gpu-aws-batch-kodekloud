# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "pillow>=10.0.0",
#     "boto3>=1.35.0",
# ]
# ///
"""Minimal ML menu satisfaction scorer for KodeFood dish photos.

Scores each image on a 1.0-10.0 scale using visual quality features
(brightness, contrast, sharpness) and decides whether it can be used
in the KodeFood app (>= 8.0) or should be rejected (< 8.0).
"""
from __future__ import annotations

import io

import boto3
from PIL import Image, ImageFilter, ImageStat

THRESHOLD = 8.0
TOP_N = 5
S3_BUCKET = "kodefood-menu-uploads-kodekloud"
S3_PREFIX = "uploads/"
AWS_REGION = "ap-northeast-1"
ALLOWED_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif")

# Linear model weights (brightness, contrast, sharpness) + bias
WEIGHTS = (3.0, 4.5, 2.5)
BIAS = 1.0


def score_image(img: Image.Image) -> float:
    """Predict a menu satisfaction score from 1.0 to 10.0."""
    gray = img.convert("L").resize((256, 256))
    brightness = min(ImageStat.Stat(gray).mean[0] / 120.0, 1.0)
    contrast = min(ImageStat.Stat(gray).stddev[0] / 60.0, 1.0)
    sharpness = min(ImageStat.Stat(gray.filter(ImageFilter.FIND_EDGES)).mean[0] / 15.0, 1.0)
    raw = WEIGHTS[0] * brightness + WEIGHTS[1] * contrast + WEIGHTS[2] * sharpness + BIAS
    return round(max(1.0, min(10.0, raw)), 1)


def main() -> None:
    print("[DEVICE] Running on CPU (no GPU yet — later we will move this workload to GPU on AWS Batch)")
    print(f"Fetching top {TOP_N} latest images from s3://{S3_BUCKET}/{S3_PREFIX} ({AWS_REGION})")

    s3 = boto3.client("s3", region_name=AWS_REGION)
    objs = [
        obj
        for obj in s3.list_objects_v2(Bucket=S3_BUCKET, Prefix=S3_PREFIX).get("Contents", [])
        if obj["Key"].lower().endswith(ALLOWED_EXT)
    ]
    latest = sorted(objs, key=lambda o: o["LastModified"], reverse=True)[:TOP_N]

    if not latest:
        print("No images found to score.")
        return

    approved = 0
    for obj in latest:
        key = obj["Key"]
        body = s3.get_object(Bucket=S3_BUCKET, Key=key)["Body"].read()
        with Image.open(io.BytesIO(body)) as img:
            score = score_image(img.convert("RGB"))
        if score >= THRESHOLD:
            approved += 1
            print(f"[APPROVED | score {score:.1f}/10] {key} -> High menu satisfaction (>= {THRESHOLD:.1f}). Dish photo can be used in the KodeFood app.")
        else:
            print(f"[REJECTED | score {score:.1f}/10] {key} -> Low menu satisfaction (< {THRESHOLD:.1f}). Dish photo cannot be used in the app — please upload a brighter, clearer photo.")

    print(f"Summary: {approved} approved (>= {THRESHOLD:.1f}), {len(latest) - approved} rejected (< {THRESHOLD:.1f})")


if __name__ == "__main__":
    main()
