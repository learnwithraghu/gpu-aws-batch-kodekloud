# Section 02 — Topics Plan

**Section Name:** `02 — GPU Fundamentals: From Silicon to Cloud`

**Scope:** Evaluate hosted vision APIs versus building an in-house scoring model, bridge from Data Science's first hardware question (*"Do we have GPUs?"*), and build a conceptual foundation for GPUs from why our image-scoring model needs them through hardware design to cloud GPU options.

## Play order

| # | Type | Topic Title | Focus |
|---|------|-------------|-------|
| 001 | Video (Theory) | Why Not Just Call OpenAI or Claude for Image Scoring? | Debate using hosted vision APIs (unit economics, rate limits, model drift, data boundaries) vs. owning a focused catalog scorer. |
| 002 | Video (Theory) | Choosing an In-House Model — And the First Question Data Science Asks | Make the build-vs.-buy engineering decision and arrive at the first question Data Science asks: *"Do we have GPUs?"* |
| 003 | Video (Theory) | What Is a GPU, Really? | Establish a clear mental model of what a GPU is and the role it plays in computing. |
| 004 | Video (Theory) | Why Our Image Scoring Model Needs a GPU | Answer the fundamental question of why KodeFood's image-scoring model needs parallel GPU compute rather than simple sequential checks. |
| 005 | Video (Theory) | How GPUs Took Over Computing | Explain the shift that brought GPUs into a wider range of computing workloads. |
| 006 | Video (Theory) | CPU vs GPU: Why We Need Both | Compare the distinct roles of CPUs and GPUs and why systems often use both. |
| 007 | Video (Theory) | Inside the GPU: Hardware Explained | Introduce the major hardware ideas inside a GPU and how they relate to its role as a processor. |
| 008 | Video (Theory) | GPUs in the Cloud | Compare GPU-backed virtual machines, managed ML environments, and job-based services across cloud providers. |

## Topic summaries

1. **Video — Why Not Just Call OpenAI or Claude for Image Scoring?**
   Examines why hosted vision APIs are great for fast prototypes but run into cost, rate-limit, consistency, and data-boundary pressures at KodeFood catalog scale.

2. **Video — Choosing an In-House Model — And the First Question Data Science Asks**
   Frames the build-vs.-buy decision to build an in-house scoring model with Data Science—leading immediately to their first hardware question: *"Do we have GPUs?"*

3. **Video — What Is a GPU, Really?**
   Establishes a plain-language definition of a GPU and the central idea learners will use throughout the section.

4. **Video — Why Our Image Scoring Model Needs a GPU**
   Explains at a fundamental level why turning vendor dish photos into quality scores requires massive, parallel numerical math that matches how GPUs work.

5. **Video — How GPUs Took Over Computing**
   Explores how GPUs expanded beyond graphics and became useful across more computing workloads.

6. **Video — CPU vs GPU: Why We Need Both**
   Clarifies the different strengths and responsibilities of CPUs and GPUs, and why they complement one another.

7. **Video — Inside the GPU: Hardware Explained**
   Introduces GPU hardware concepts to connect the physical processor to the computing behavior discussed earlier.

8. **Video — GPUs in the Cloud**
   Compares common cloud GPU access patterns—virtual machines, managed machine-learning environments, and job-based services—and the tradeoffs teams consider.
