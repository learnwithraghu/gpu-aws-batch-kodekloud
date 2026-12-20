# syntax=docker/dockerfile:1
# Stage 1: Download CLIP model files natively on the host CPU (avoids QEMU emulation and prevents
# transformers from downloading both pytorch_model.bin and model.safetensors = 1.2 GB).
FROM --platform=$BUILDPLATFORM alpine:3.21 AS model-dl

RUN apk add --no-cache curl && mkdir -p /model && set -e && \
    BASE="https://huggingface.co/openai/clip-vit-base-patch16/resolve/main" && \
    curl -fsSL "$BASE/config.json" -o /model/config.json && \
    curl -fsSL "$BASE/preprocessor_config.json" -o /model/preprocessor_config.json && \
    curl -fsSL "$BASE/tokenizer_config.json" -o /model/tokenizer_config.json && \
    curl -fsSL "$BASE/special_tokens_map.json" -o /model/special_tokens_map.json && \
    curl -fsSL "$BASE/vocab.json" -o /model/vocab.json && \
    curl -fsSL "$BASE/merges.txt" -o /model/merges.txt && \
    curl -fsSL "$BASE/tokenizer.json" -o /model/tokenizer.json && \
    curl -fsSL "https://huggingface.co/openai/clip-vit-base-patch16/resolve/refs%2Fpr%2F17/model.safetensors" -o /model/model.safetensors && \
    ls -lh /model

# Stage 2: Runtime CUDA + PyTorch image for AWS Batch g4dn.xlarge (linux/amd64)
FROM pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MODEL_PATH=/app/model

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --no-compile --prefer-binary -r requirements.txt

# Copy pre-baked safetensors CLIP weights (~575 MB) so Batch GPU jobs load offline in ~1s
COPY --from=model-dl /model /app/model
COPY score_menu.py .

CMD ["python", "/app/score_menu.py"]
