"""Minimal GPU CLIP menu scorer for AWS Batch."""
from __future__ import annotations

import io
import json
import os
import time

import boto3
import torch
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

MODEL_ID = "openai/clip-vit-base-patch16"
MODEL_PATH = os.environ.get("MODEL_PATH") or ("/app/model" if os.path.isdir("/app/model") else MODEL_ID)
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
THRESHOLD = 8.0
ALLOWED_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif")
PROMPTS = [
    "a bright, sharp, appetizing studio restaurant food photo",
    "a dark, blurry, low quality unappetizing food photo",
]


def score_image(img: Image.Image, processor: CLIPProcessor, model: CLIPModel) -> float:
    """Score a dish photo on 1.0–10.0 using CLIP zero-shot quality prompts."""
    inputs = processor(text=PROMPTS, images=img, return_tensors="pt", padding=True).to(DEVICE)
    with torch.no_grad():
        good_prob = model(**inputs).logits_per_image.softmax(dim=1)[0][0].item()
    return round(1.0 + 9.0 * good_prob, 1)


def main() -> None:
    bucket = os.environ.get("S3_BUCKET", "kodefood-menu-uploads-kodekloud")
    prefix = os.environ.get("S3_PREFIX", "uploads/").lstrip("/")
    vendor_id = os.environ.get("VENDOR_ID", "")
    region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION") or "ap-northeast-1"

    # 1. Check GPU and load pre-baked CLIP model
    if DEVICE == "cuda":
        gpu_name = torch.cuda.get_device_name(0)
        vram_gb = torch.cuda.get_device_properties(0).total_memory / (1024**3)
        device_label = f"{gpu_name} (CUDA)"
        print(f"[GPU CHECK] Device: CUDA | GPU: {gpu_name} ({vram_gb:.1f} GB VRAM)", flush=True)
    else:
        device_label = "CPU"
        print("[GPU CHECK] Device: CPU (no CUDA GPU detected)", flush=True)

    t_load = time.perf_counter()
    local_only = os.path.isdir(MODEL_PATH)
    processor = CLIPProcessor.from_pretrained(MODEL_PATH, local_files_only=local_only)
    model = CLIPModel.from_pretrained(MODEL_PATH, local_files_only=local_only).to(DEVICE).eval()
    print(f"[MODEL] {MODEL_ID} loaded on {DEVICE.upper()} in {time.perf_counter() - t_load:.2f}s", flush=True)

    # 2. List uploaded dish photos under the S3 prefix
    s3 = boto3.client("s3", region_name=region)
    keys = sorted(
        obj["Key"]
        for obj in s3.list_objects_v2(Bucket=bucket, Prefix=prefix).get("Contents", [])
        if obj["Key"].lower().endswith(ALLOWED_EXT)
    )
    if not keys:
        print(f"[INPUT] No images found under s3://{bucket}/{prefix}", flush=True)
        return

    # 3. Download each photo and score with CLIP
    results = []
    total_infer_s = 0.0
    for idx, key in enumerate(keys, start=1):
        filename = key.rsplit("/", 1)[-1]
        body = s3.get_object(Bucket=bucket, Key=key)["Body"].read()
        with Image.open(io.BytesIO(body)) as img:
            rgb = img.convert("RGB")
            if DEVICE == "cuda":
                torch.cuda.synchronize()
            t0 = time.perf_counter()
            score = score_image(rgb, processor, model)
            if DEVICE == "cuda":
                torch.cuda.synchronize()
            infer_s = time.perf_counter() - t0
        total_infer_s += infer_s

        approved = score >= THRESHOLD
        verdict = "APPROVED" if approved else "REJECTED"
        print(f"[{idx}/{len(keys)}] {filename} | {DEVICE.upper()} CLIP: {infer_s:.2f}s | Score: {score:.1f}/10 ({verdict})", flush=True)
        results.append({"s3_key": key, "filename": filename, "score": score, "approved": approved})

    # 4. Write scores.json back to S3 and print summary
    results_key = f"{prefix.rstrip('/')}/scores.json" if prefix.rstrip("/") else "scores.json"
    s3.put_object(
        Bucket=bucket,
        Key=results_key,
        Body=json.dumps({"vendor_id": vendor_id, "device": device_label, "threshold": THRESHOLD, "results": results}, indent=2),
        ContentType="application/json",
    )

    approved_count = sum(1 for r in results if r["approved"])
    print("[GPU RUN SUMMARY]", flush=True)
    print(f"  Device        : {device_label}", flush=True)
    print(f"  Photos scored : {len(results)} ({approved_count} approved, {len(results) - approved_count} rejected)", flush=True)
    print(f"  Total {DEVICE.upper()} CLIP: {total_infer_s:.2f}s", flush=True)
    print(f"  Results saved : s3://{bucket}/{results_key}", flush=True)


if __name__ == "__main__":
    main()
