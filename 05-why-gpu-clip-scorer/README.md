# 05 — Why GPU? (CLIP menu scorer on CPU)

This step replaces the lightweight Pillow heuristic in `04-menu-scorer` with a real Vision Transformer ([`openai/clip-vit-base-patch16`](https://huggingface.co/openai/clip-vit-base-patch16)) running inside the restaurant portal ([app.py](app.py) + [score_menu.py](score_menu.py)).

For restaurant users, the browser UI stays clean (instant scores + 3-hour reflection notice, with no internal CPU/S3/model details shown). All bottleneck diagnostics are printed in the **terminal logs** so you can walk students through why CPU cannot simply be used in production.

## Why CPU can't simply be used

1. **Heavy matrix compute per image**: A CLIP ViT-B/16 forward pass has ~149M parameters and transforms 196 image patches through 12 transformer layers. On CPU, compute dominates the request instead of S3 I/O.
2. **Synchronous web-server blocking**: Running inference inside Flask (`POST /update-menu`) freezes the HTTP worker thread while photos are scored sequentially.
3. **Peak upload scale**: When hundreds of restaurants upload 10–30 photos at once, CPU queues back up. The exact same `score_image()` code switches from `CPU` to `CUDA` automatically once moved to **AWS Batch on GPU (`g4dn.xlarge`)**.

## Run with `uv`

From the **repo root** (first run downloads `torch`, `transformers`, and the ~600 MB CLIP weights once):

```bash
uv run 05-why-gpu-clip-scorer/app.py
```

## Or run with Python `venv`

```bash
cd 05-why-gpu-clip-scorer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Or run in Docker

From the **repo root**:

```bash
docker build -f 05-why-gpu-clip-scorer/Dockerfile -t kodefood-why-gpu-clip:latest .
eval "$(aws configure export-credentials --format env)"
docker run --rm --name kodefood-why-gpu-clip \
  -p 8000:8000 \
  -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY -e AWS_SESSION_TOKEN \
  -e AWS_DEFAULT_REGION=ap-northeast-1 \
  kodefood-why-gpu-clip:latest
```

## What to show students in the terminal logs

Put the terminal side-by-side with the browser (`http://127.0.0.1:8000`). Add 2–3 photos, enter a **Vendor ID** (e.g. `vendor-101`), click **Update our menu**, and point out these lines in the logs:

1. **Startup & model load (`[DEVICE]` and `[MODEL]`)**:
   - Point out `CUDA GPU available: False` and `149M params | ViT-B/16 (196 image patches, 12 transformer layers) | torch CPU threads: ...`.
   - Explain why a real deep-learning model has orders of magnitude more math than the 3 Pillow stats from step `04`.
2. **Batch start (`[BATCH START]` / `[MODEL] Sequential execution on Flask web thread`)**:
   - Notice the browser button freezes on **`Updating menu...`** while Flask waits for every photo in the loop to finish on CPU.
3. **Per-photo timing (`[PHOTO 1/N]`): `S3 upload` vs `S3 read` vs `CLIP CPU inference`**:
   - Compare `S3 upload` + `S3 read` against `CLIP CPU inference`: S3 network I/O is small while **CLIP CPU inference** dominates the time—proving the bottleneck is **CPU compute**, not S3.
4. **Summary block (`[CPU BOTTLENECK SUMMARY]`)**:
   - **`Total request blocked`**: The exact seconds the web worker was frozen for all users.
   - **`Total S3 I/O time`** vs **`Total CLIP CPU time (% of request)`**: Shows nearly 100% of the request time goes to CPU inference (avg seconds/photo), proving why we need to move inference off the web server onto **GPU workers on AWS Batch**.
5. **Clean restaurant UI**:
   - Switch back to the browser and point out that restaurant staff only see their scores and the **3-hour** app reflection notice—none of the internal S3, model, or CPU logs leak to the user.
