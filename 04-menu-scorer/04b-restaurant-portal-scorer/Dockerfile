FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=8000 \
    SAMPLE_DIR=/app/images \
    UPLOAD_DIR=/app/uploads

WORKDIR /app

COPY 04-menu-scorer/04b-restaurant-portal-scorer/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY 04-menu-scorer/04b-restaurant-portal-scorer/app.py ./
COPY 04-menu-scorer/04b-restaurant-portal-scorer/score_menu.py ./
COPY 04-menu-scorer/04b-restaurant-portal-scorer/static ./static
COPY 04-menu-scorer/04b-restaurant-portal-scorer/templates ./templates
COPY images ./images

RUN useradd --create-home --shell /bin/sh appuser \
    && mkdir -p /app/uploads \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["python", "app.py"]
