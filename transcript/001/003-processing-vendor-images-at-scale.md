# Video 003 — The KodeFood Problem: Processing Vendor Images at Scale

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 003
**Sheet title:** The KodeFood Problem: Processing Vendor Images at Scale
**Type:** Video
**Runtime target:** 2–3 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. What changes when a menu team receives a few photos from one restaurant, then hundreds of images from many vendors?

At first, a person can inspect each image and update the menu. But every new submission adds more work to the same review line. A 24-hour response may be manageable for a small catalog; it becomes a poor experience when restaurants are waiting on a growing queue.

Automation can help, but a quick score based on brightness or sharpness cannot understand everything about a dish. A real vision model can compare richer visual patterns, yet that comes with a cost: more computation.

Run that model inside the website, and the request may stay open while images are processed. One slow batch can occupy the same web worker that should be answering other requests. The issue is not simply that the model is large. It is that the website and the heavy workload have different jobs.

In this course, we will follow the evidence. We begin with the manual workflow, add a simple scorer, then observe what happens when a deeper model runs on CPU. Only after we see that bottleneck do we move the work to GPU-backed AWS Batch.

Think of the portal as the counter taking orders, not the kitchen trying to cook every order at once. Separate the handoff from the heavy work, and each part can do its job.

So what does the CPU bottleneck look like when we put the real vision model to work?

---

## Further reading (not spoken)

- [Why CPU Isn't Enough: CLIP scorer on CPU](../../05-why-gpu-clip-scorer/README.md) — the course's CPU workload and latency observations
- [AWS Batch user guide](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html) — running batch work separately from web requests
- [Amazon EC2 G4 instances](https://aws.amazon.com/ec2/instance-types/g4/) — GPU instance family used in the course's later Batch stage
