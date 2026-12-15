# Video 001 — The Course Approach

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 001
**Sheet title:** The Course Approach
**Type:** Video
**Runtime target:** 2–3 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. How do we turn a restaurant's growing pile of dish photos into a reliable review process without jumping straight into cloud jargon?

We will follow one practical story: KodeFood, a restaurant platform where vendors submit photos and the menu team decides what belongs in the customer catalog.

First, we look at the process as it works today. A person reviews each image, and a response can take up to 24 hours. That gives us a real baseline to improve.

Then we build in small steps. We start with the portal, move photos into cloud storage, and add an image scorer. When a real vision model makes the CPU and web request wait too long, we bring in GPU computing and AWS Batch.

That order is deliberate. Each step answers a question created by the one before it. We do not add a service because it sounds impressive. We add it when the workload gives us a reason.

Think of it like preparing a busy kitchen. First understand the orders. Then organize the ingredients. Only then choose the equipment needed for the rush.

By the end, you will see why GPU work belongs in a separate job instead of inside the restaurant website. Next, what pieces make up the KodeFood platform we are going to improve?

---

## Further reading (not spoken)

- [KodeFood course overview](../../README.md) — the six-stage progression from portal to AWS Batch GPU scoring
- [AWS Batch user guide](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html) — what Batch is designed to run
