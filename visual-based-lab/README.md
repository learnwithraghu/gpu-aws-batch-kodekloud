# Section 02 — Visual-Based Labs

Self-contained, offline interactive visual labs built for **Section 02 — GPU Fundamentals: From Silicon to Cloud**.

## Included Labs

1. [`lab-01-api-vs-inhouse-gpu-decision.html`](lab-01-api-vs-inhouse-gpu-decision.html) — **Hosted AI API vs. In-House ML Model**
   - Pairs with Section 02 Videos `001` and `002`.
   - Visualizes request pipelines under weekend bursts, silent upstream threshold drift (`8.0` gate), VPC privacy & inspectability boundaries, the compute-ownership shift to Data Science (*"Do we have GPUs?"*), and a 5-workload build-vs.-buy design review.

2. [`lab-02-sequential-cpu-vs-parallel-gpu.html`](lab-02-sequential-cpu-vs-parallel-gpu.html) — **Sequential CPU vs. Parallel GPU**
   - Pairs with Section 02 Videos `003`–`007`.
   - Features a live animated tile-wave race across 4 CPU cores vs. 32 GPU lanes, a dependency-chain trap, an interactive GPU hardware cross-section (`Host CPU` → `PCIe Bus` → `Compute Array` → `16 GB VRAM Reservoir`), a choked conveyor-belt bottleneck, and a 6-component topology board.

## How to Open

Open [`index.html`](index.html) directly in any modern browser (no server or internet connection required).
