# Section 05 — Topics Plan

**Section Name:** `05 — Why CPU Isn't Enough: Real Vision ML (CLIP) and the Case for GPUs`  
*(Alternative concise name: `05 — Hitting the CPU Bottleneck with CLIP Vision Scoring`)*

**Scope:** Upgrade the integrated portal scorer from Pillow stats (`04b`) to a real Vision Transformer (`openai/clip-vit-base-patch16`, 150M parameters, ViT-B/16, 196 image patches, 12 transformer layers) running synchronously on CPU in `05-why-gpu-clip-scorer/`, keep the restaurant UI clean, and diagnose CPU compute dominance and HTTP blocking via `[MODEL]`, `[BATCH START]`, `[PHOTO i/N]`, and `[CPU BOTTLENECK SUMMARY]` terminal logs (`Total request blocked`, `Total S3 I/O time`, `Total CLIP CPU time`) to motivate GPU workers on AWS Batch next.

## Play order (Theory, Demo, and Lab)

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Beyond Brightness and Contrast: Why Real Catalogs Need Deep Vision Models | Why simple Pillow heuristics fall short and how Vision Transformers (`openai/clip-vit-base-patch16`, 150M params, 196 patches, 12 layers) evaluate photo quality semantically. |
| 002 | Video (Theory) | Zero-Shot Quality Scoring with CLIP and PyTorch | Walk through `05-why-gpu-clip-scorer/score_menu.py`: quality prompts, softmax → `1.0–10.0`, and `DEVICE = "cuda" if torch.cuda.is_available() else "cpu"`. |
| 003 | Demo | `[Demo]` Running CLIP Inside the Restaurant Portal on CPU | Run `uv run 05-why-gpu-clip-scorer/app.py`, submit photos with a Vendor ID, and observe the portal pausing on `Updating menu...` while keeping the browser UI clean for users. |
| 004 | Demo | `[Demo]` Reading the Terminal Logs to Diagnose the CPU Bottleneck | Walk through `[MODEL]` (150M params, load time, CPU threads), `[PHOTO i/N]` (`S3 upload`/`S3 read` vs `CLIP CPU inference`), and `[CPU BOTTLENECK SUMMARY]` (`Total request blocked`, `Total S3 I/O time`, `Total CLIP CPU time`). |
| 005 | Video (Theory) | Why You Can't Just Use CPU (or Run ML Inside Your Web Server) | Two scaling walls shown in the logs: sequential CPU matrix math vs parallel GPU compute, and synchronous HTTP worker blocking — motivating decoupled **AWS Batch GPU** workers next. |
| 006 | Lab | `[Lab]` Benchmark Multi-Photo CLIP Batches on CPU and Measure Blocking Time | Submit 1, 3, and 5 photos in `05-why-gpu-clip-scorer`, compare `Total S3 I/O time` vs `Total CLIP CPU time` and `Total request blocked`, and observe linear latency growth on CPU. |

## Topic summaries

1. **Video — Beyond Brightness and Contrast: Why Real Catalogs Need Deep Vision Models**  
   Explains why 3 Pillow pixel stats from Section 04 cannot tell whether a photo actually looks appetizing or professionally plated, introducing `openai/clip-vit-base-patch16` (150M parameters, 196 patches, 12 transformer layers).

2. **Video — Zero-Shot Quality Scoring with CLIP and PyTorch**  
   Walks through `05-why-gpu-clip-scorer/score_menu.py`: comparing each uploaded dish photo against positive and negative quality prompts via softmax, mapping to `1.0–10.0`, and setting `DEVICE = "cuda" if torch.cuda.is_available() else "cpu"`.

3. **`[Demo]` Running CLIP Inside the Restaurant Portal on CPU**  
   Runs `uv run 05-why-gpu-clip-scorer/app.py`, submits photos with a Vendor ID, shows the submit button freezing on `Updating menu...` while Flask blocks, and highlights that the restaurant-facing UI stays clean (scores + 3-hour reflection notice only).

4. **`[Demo]` Reading the Terminal Logs to Diagnose the CPU Bottleneck**  
   Walks students line-by-line through the terminal output: `[MODEL]` (150M params, CPU threads, `CUDA available: False`), `[PHOTO i/N]` (`S3 upload` and `S3 read` vs `CLIP CPU inference`), and `[CPU BOTTLENECK SUMMARY]` (`Total request blocked`, `Total S3 I/O time`, `Total CLIP CPU time`).

5. **Video — Why You Can't Just Use CPU (or Run ML Inside Your Web Server)**  
   Connects the log numbers to production architecture: matrix-heavy transformer layers saturate CPU cores sequentially while freezing the web server thread—proving why inference must move off the web app onto **GPU workers on AWS Batch**.

6. **`[Lab]` Benchmark Multi-Photo CLIP Batches on CPU and Measure Blocking Time**  
   Hands-on exercise where learners submit 1, 3, and 5 photos in `05-why-gpu-clip-scorer`, record `Total S3 I/O time`, `Total CLIP CPU time`, and `Total request blocked` from the logs, and verify that CPU compute grows linearly with batch size.
