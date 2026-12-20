# Understanding VRAM and System RAM Practically

**Type:** Standalone YouTube Opening Transcript
**Runtime target:** ~1.2 minutes (~159 spoken words)

---

## Opening

One of the most confusing surprises when you first run AI on a GPU is hitting an out-of-memory error while your machine still has plenty of system RAM sitting free.

That happens because system RAM and VRAM aren't one shared pool. System RAM sits on the motherboard for the CPU, while VRAM sits right next to the GPU chip itself—separated by a much slower bus across the board.

Because of that gap, the GPU can't just spill over into spare system RAM and keep running at full speed. Your model weights, your active input batch, and the working buffers behind every step all have to fit inside VRAM at the exact same time.

That's why VRAM—not system RAM—is usually the first wall you hit when you size a cloud GPU or debug a crash.

Instead of just talking about it, let's switch to a live demo and watch system RAM and VRAM behave side by side in real time.
