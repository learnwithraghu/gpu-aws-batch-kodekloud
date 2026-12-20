# Section 02 — Visual-Based Labs

Self-contained, offline **guided visual labs** built for **Section 02 — GPU Fundamentals: From Silicon to Cloud**, plus a standalone YouTube visual explainer. All pages work directly via `file://`.

## Included Labs

1. [`lab-01-sequential-cpu-vs-parallel-gpu.html`](lab-01-sequential-cpu-vs-parallel-gpu.html) — **Sequential CPU vs. Parallel GPU**
   - Pairs with Section 02 Videos `003`–`005`.
   - Task 1: Watch 4 CPU cores handle a quiet morning batch of 4 dish photos in 1 pass (`192 ms` vs. `60 ms` GPU).
   - Task 2: Watch a 64-photo lunch rush push the 4 CPU cores through 16 slow passes (`3,072 ms`) while 32 GPU lanes sweep it in 2 waves (`96 ms`).
   - Step 3: 3 observation MCQs based directly on Task 1 and Task 2.

2. [`lab-02-gpus-in-the-cloud-always-on-vs-batch.html`](lab-02-gpus-in-the-cloud-always-on-vs-batch.html) — **GPUs in the Cloud: Always-On vs. Scale-to-Zero**
   - Pairs with Section 02 Video `007`.
   - Task 1: Watch a 24-hour KodeFood day run on an always-on cloud GPU (`0s` wait, `21` idle hours).
   - Task 2: Watch the same 24-hour day run on scale-to-zero cloud jobs (`~90s` warm-up per rush, `0` idle hours).
   - Step 3: 3 observation MCQs based directly on Task 1 and Task 2.

3. [`inside-a-cloud-gpu.html`](inside-a-cloud-gpu.html) — **How One Cloud GPU Turns 10 MW of Power Into AI** *(Standalone YouTube Visual)*
   - Not part of the course syllabus.
   - 5 scroll-driven hardware levels tracing power step-by-step from the grid to silicon: `Building (10 MW)` → `Rack (30 kW)` → `Server (1.5 kW)` → `GPU Card (300 W)` → `GPU Chip (250 W)`.
   - Includes a 2D architectural data center cutaway (`6.6 MW` compute vs. `3.4 MW` cooling), animated fans and airflow, 3 interactive GPU states (`Running Smoothly`, `Waiting for Data`, `Memory Full`), a Light/Dark toggle, and a quick 3-question observation check.
   - Companion spoken script: [`inside-a-cloud-gpu-transcript.md`](inside-a-cloud-gpu-transcript.md).

## How to Open

Open [`index.html`](index.html) directly in any modern browser (no server or internet connection required).
