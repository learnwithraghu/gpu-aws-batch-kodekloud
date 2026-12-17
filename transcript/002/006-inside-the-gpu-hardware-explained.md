# Video 006 — Inside the GPU: Hardware Explained

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 006
**Sheet title:** Inside the GPU: Hardware Explained
**Type:** Video
**Runtime target:** ~2 minutes
**Topic code:** Not provided in source material

---

Let's take the next step. We know a GPU excels at parallel math and works alongside a CPU. Now let's peek inside the hardware—not with a complex chip diagram, just the simple mental model an engineer actually needs.

Inside a GPU, two things matter most: compute and memory. First, instead of a few large processing paths like a CPU, a GPU packs many smaller compute units built to run similar calculations side by side. When our image-scoring model hands over a grid of pixels, the GPU spreads that repetitive math across those units at once.

Second, those compute units need fast, local memory right next to them. That memory holds the model, the incoming dish photos, and the intermediate numbers created while scoring. Here is the catch: GPU memory is finite. Even if the math is a great fit, the model and the batch of images still have to fit inside that memory.

In real engineering teams, this gives you a practical way to think about GPU issues without becoming a hardware specialist. When a job struggles, you check two things first: does the model fit in memory, and is the GPU actually busy calculating—or sitting idle waiting for the CPU and storage to send the next batch of data?

That is all the hardware depth we need for now: parallel compute units paired with fast, finite memory that has to stay fed. Next, let's step out of a single machine and see what changes when that GPU lives in the cloud.

---
