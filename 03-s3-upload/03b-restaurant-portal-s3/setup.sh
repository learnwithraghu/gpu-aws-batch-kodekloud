#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/learnwithraghu/gpu-aws-batch-kodekloud.git}"
REPO_DIR="${REPO_DIR:-$HOME/gpu-aws-batch-kodekloud}"
IMAGE_NAME="kodefood-restaurant-portal-s3:latest"
CONTAINER_NAME="kodefood-restaurant-portal-s3"
OLD_CONTAINER_NAME="kodefood-restaurant-portal"
PORT="${PORT:-8000}"
AWS_REGION="${AWS_REGION:-ap-northeast-1}"
S3_BUCKET="${S3_BUCKET:-kodefood-menu-uploads-kodekloud}"
S3_PREFIX="${S3_PREFIX:-uploads}"

echo "==> Ensuring git and Docker are installed..."
if ! command -v git >/dev/null 2>&1 || ! command -v docker >/dev/null 2>&1; then
  sudo dnf install -y git docker
fi

echo "==> Ensuring Docker service is running..."
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER" || true

echo "==> Cloning or updating repository in $REPO_DIR..."
if [ -d "$REPO_DIR/.git" ]; then
  git -C "$REPO_DIR" pull --ff-only
else
  git clone "$REPO_URL" "$REPO_DIR"
fi

cd "$REPO_DIR"

echo "==> Stopping existing portal containers to free port $PORT..."
sudo docker rm -f "$OLD_CONTAINER_NAME" 2>/dev/null || true
sudo docker rm -f "$CONTAINER_NAME" 2>/dev/null || true

echo "==> Building $IMAGE_NAME..."
sudo docker build -f 03-s3-upload/03b-restaurant-portal-s3/Dockerfile -t "$IMAGE_NAME" .

echo "==> Starting $CONTAINER_NAME on port $PORT (--network host for EC2 IAM role)..."
sudo docker run -d \
  --restart unless-stopped \
  --network host \
  --name "$CONTAINER_NAME" \
  -e PORT="$PORT" \
  -e AWS_REGION="$AWS_REGION" \
  -e S3_BUCKET="$S3_BUCKET" \
  -e S3_PREFIX="$S3_PREFIX" \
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
echo "S3 target: s3://${S3_BUCKET}/${S3_PREFIX}/<vendor-id>/ (${AWS_REGION})"
echo "Logs: sudo docker logs -f ${CONTAINER_NAME}"
