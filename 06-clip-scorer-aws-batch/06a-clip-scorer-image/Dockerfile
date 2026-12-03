FROM pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Pre-download CLIP weights (~600 MB) so AWS Batch GPU jobs start fast without Hugging Face downloads
RUN python -c "from transformers import CLIPModel, CLIPProcessor; CLIPProcessor.from_pretrained('openai/clip-vit-base-patch16'); CLIPModel.from_pretrained('openai/clip-vit-base-patch16')"

COPY score_menu.py .

CMD ["python", "/app/score_menu.py"]
