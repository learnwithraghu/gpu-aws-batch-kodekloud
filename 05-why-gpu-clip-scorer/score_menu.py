# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "pillow>=10.0.0",
#     "torch>=2.2.0",
#     "transformers>=4.40.0",
# ]
# ///
"""Real Vision Transformer (CLIP) menu scorer demonstrating CPU bottlenecks."""
from __future__ import annotations

import time

import torch
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

MODEL_ID = "openai/clip-vit-base-patch16"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
THRESHOLD = 8.0
PROMPTS = [
    "a bright, sharp, appetizing studio restaurant food photo",
    "a dark, blurry, low quality unappetizing food photo",
]

_processor: CLIPProcessor | None = None
_model: CLIPModel | None = None


def score_image(img: Image.Image) -> float:
    """Score a dish photo on 1.0-10.0 using CLIP zero-shot quality prompts."""
    global _processor, _model
    if _model is None or _processor is None:
        t0 = time.perf_counter()
        print(f"[MODEL]  Loading {MODEL_ID} on {DEVICE.upper()} (CUDA available: {torch.cuda.is_available()})...", flush=True)
        _processor = CLIPProcessor.from_pretrained(MODEL_ID)
        _model = CLIPModel.from_pretrained(MODEL_ID).to(DEVICE).eval()
        params_m = sum(p.numel() for p in _model.parameters()) / 1e6
        print(
            f"[MODEL]  Loaded in {time.perf_counter() - t0:.2f}s | {params_m:.0f}M params | "
            f"ViT-B/16 (196 image patches, 12 transformer layers) | torch CPU threads: {torch.get_num_threads()}",
            flush=True,
        )

    inputs = _processor(text=PROMPTS, images=img, return_tensors="pt", padding=True).to(DEVICE)
    with torch.no_grad():
        good_prob = _model(**inputs).logits_per_image.softmax(dim=1)[0][0].item()
    return round(1.0 + 9.0 * good_prob, 1)
