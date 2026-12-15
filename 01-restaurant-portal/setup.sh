#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/learnwithraghu/gpu-aws-batch-kodekloud.git}"
REPO_DIR="${REPO_DIR:-$HOME/gpu-aws-batch-kodekloud}"
IMAGE_NAME="kodefood-restaurant-portal:latest"
CONTAINER_NAME="kodefood-restaurant-portal"
PORT="${PORT:-8000}"

echo "==> Installing git and Docker..."
sudo dnf install -y git docker

echo "==> Enabling and starting Docker..."
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER" || true

echo "==> Cloning or updating repository in $REPO_DIR..."
if [ -d "$REPO_DIR/.git" ]; then
  git -C "$REPO_DIR" pull --ff-only
else
  git clone "$REPO_URL" "$REPO_DIR"
fi

cd "$REPO_DIR"

echo "==> Building $IMAGE_NAME..."
sudo docker rm -f "$CONTAINER_NAME" 2>/dev/null || true
sudo docker build -f 01-restaurant-portal/Dockerfile -t "$IMAGE_NAME" .

echo "==> Starting $CONTAINER_NAME on port $PORT..."
sudo docker run -d \
  --restart unless-stopped \
  --name "$CONTAINER_NAME" \
  -p "${PORT}:8000" \
  "$IMAGE_NAME"

# Fetch EC2 public IPv4 via IMDSv2 if running on EC2
IMDS_TOKEN=$(curl -fsS -m 2 -X PUT "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60" 2>/dev/null || true)
PUBLIC_IP=""
if [ -n "$IMDS_TOKEN" ]; then
  PUBLIC_IP=$(curl -fsS -m 2 -H "X-aws-ec2-metadata-token: $IMDS_TOKEN" \
    "http://169.254.169.254/latest/meta-data/public-ipv4" 2>/dev/null || true)
fi

echo ""
sudo docker ps --filter "name=^/${CONTAINER_NAME}$"
echo ""
if [ -n "$PUBLIC_IP" ]; then
  echo "Portal is running: http://${PUBLIC_IP}:${PORT}"
else
  echo "Portal is running on port ${PORT} (open http://<EC2_PUBLIC_IP>:${PORT})"
fi
echo "Tip: run 'newgrp docker' (or reconnect) to run docker commands without sudo."
