# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "boto3>=1.35.0",
#     "pillow>=10.0.0",
#     "torch>=2.2.0",
#     "transformers>=4.46.0",
# ]
# ///
"""GPU CLIP menu scorer for AWS Batch."""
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
    """Score a dish photo on 1.0-10.0 using CLIP zero-shot quality prompts."""
    inputs = processor(text=PROMPTS, images=img, return_tensors="pt", padding=True).to(DEVICE)
    with torch.no_grad():
        good_prob = model(**inputs).logits_per_image.softmax(dim=1)[0][0].item()
    return round(1.0 + 9.0 * good_prob, 1)


def main() -> None:
    bucket = os.environ.get("S3_BUCKET", "kodefood-menu-uploads-kodekloud")
    prefix = os.environ.get("S3_PREFIX", "uploads/").lstrip("/")
    vendor_id = os.environ.get("VENDOR_ID", "")
    region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION") or "ap-northeast-1"

    print("=" * 68, flush=True)
    if DEVICE == "cuda":
        gpu_name = torch.cuda.get_device_name(0)
        vram_gb = torch.cuda.get_device_properties(0).total_memory / (1024**3)
        device_label = f"{gpu_name} (CUDA)"
        torch.cuda.reset_peak_memory_stats()
        print(f"[GPU CHECK] Device: CUDA | GPU: {gpu_name} ({vram_gb:.1f} GB VRAM) | PyTorch {torch.__version__}", flush=True)
    else:
        device_label = "CPU"
        print(f"[GPU CHECK] Device: CPU (no CUDA GPU detected) | PyTorch {torch.__version__}", flush=True)

    t_load = time.perf_counter()
    local_only = os.path.isdir(MODEL_PATH)
    processor = CLIPProcessor.from_pretrained(MODEL_PATH, local_files_only=local_only)
    model = CLIPModel.from_pretrained(MODEL_PATH, local_files_only=local_only).to(DEVICE).eval()
    print(f"[MODEL]     {MODEL_ID} loaded on {DEVICE.upper()} in {time.perf_counter() - t_load:.2f}s", flush=True)

    s3 = boto3.client("s3", region_name=region)
    objs = sorted(
        (
            obj
            for obj in s3.list_objects_v2(Bucket=bucket, Prefix=prefix).get("Contents", [])
            if obj["Key"].lower().endswith(ALLOWED_EXT)
        ),
        key=lambda o: o["Key"],
    )

    if not objs:
        print(f"[INPUT]     No images found under s3://{bucket}/{prefix}", flush=True)
        print("=" * 68, flush=True)
        return

    print(f"[INPUT]     s3://{bucket}/{prefix} ({len(objs)} photos)", flush=True)
    print("-" * 68, flush=True)

    results = []
    total_s3_s = 0.0
    total_infer_s = 0.0
    for idx, obj in enumerate(objs, start=1):
        key = obj["Key"]
        filename = key.rsplit("/", 1)[-1]

        t_s3 = time.perf_counter()
        body = s3.get_object(Bucket=bucket, Key=key)["Body"].read()
        s3_s = time.perf_counter() - t_s3
        total_s3_s += s3_s

        with Image.open(io.BytesIO(body)) as img:
            rgb = img.convert("RGB")
            if DEVICE == "cuda":
                torch.cuda.synchronize()
            t_inf = time.perf_counter()
            score = score_image(rgb, processor, model)
            if DEVICE == "cuda":
                torch.cuda.synchronize()
            infer_s = time.perf_counter() - t_inf
        total_infer_s += infer_s

        approved = score >= THRESHOLD
        verdict = "APPROVED" if approved else "REJECTED"
        print(f"[{idx}/{len(objs)}] {filename} | S3: {s3_s:.2f}s | {DEVICE.upper()} CLIP: {infer_s:.2f}s | Score: {score:.1f}/10 ({verdict})", flush=True)
        results.append({"s3_key": key, "filename": filename, "score": score, "approved": approved})

    results_key = f"{prefix.rstrip('/')}/scores.json" if prefix.rstrip("/") else "scores.json"
    s3.put_object(
        Bucket=bucket,
        Key=results_key,
        Body=json.dumps({"vendor_id": vendor_id, "device": device_label, "threshold": THRESHOLD, "results": results}, indent=2),
        ContentType="application/json",
    )

    approved_count = sum(1 for r in results if r["approved"])
    avg_infer_s = total_infer_s / len(results)
    print("-" * 68, flush=True)
    print("[GPU RUN SUMMARY]", flush=True)
    print(f"  Device          : {device_label}", flush=True)
    print(f"  Photos scored   : {len(results)} ({approved_count} approved, {len(results) - approved_count} rejected)", flush=True)
    print(f"  Total S3 read   : {total_s3_s:.2f}s", flush=True)
    print(f"  Total {DEVICE.upper()} CLIP  : {total_infer_s:.2f}s (avg {avg_infer_s:.2f}s / photo)", flush=True)
    if DEVICE == "cuda":
        peak_gb = torch.cuda.max_memory_allocated() / (1024**3)
        print(f"  Peak GPU memory : {peak_gb:.2f} GB / {vram_gb:.1f} GB", flush=True)
    print(f"  Results saved   : s3://{bucket}/{results_key}", flush=True)
    print("=" * 68, flush=True)


if __name__ == "__main__":
    main()
