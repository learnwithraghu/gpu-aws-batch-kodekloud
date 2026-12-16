# Video 003 — What Is a GPU, Really?

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 003
**Sheet title:** What Is a GPU, Really?
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Our Data Science team just asked whether we have GPUs. When you hear the word GPU, you might picture a graphics card, a gaming computer, or a cloud instance with an accelerator attached. Those are all related, but they do not answer the basic question: what kind of work is a GPU built to do?

A useful starting point is that a GPU is a processor designed to carry out many operations in parallel. Think about an image. It contains a large collection of pixels, and many of those pixels need similar calculations. Instead of handling each one as a completely separate, unrelated problem, a GPU can work on many pieces of that problem at once.

That idea matters beyond pictures. Many computing tasks can be divided into smaller operations that follow a similar pattern. If the pieces can be processed together, parallel computing can help finish the work more efficiently. The GPU is valuable when the workload has enough of that structure to keep its parallel hardware busy.

But a GPU is not simply a faster replacement for every processor. Some work depends on decisions, steps, and coordination that do not divide neatly into many simultaneous operations. Other work is highly repetitive and can be split into many similar calculations. The useful question is not, “Is a GPU faster?” It is, “Does this workload fit the way a GPU works?”

That gives us a practical mental model. A GPU is a specialist for parallel work, not a magic speed button. If the task cannot be divided well, or if the processor spends much of its time waiting for data, the presence of a GPU alone does not guarantee a better result.

Consider the difference between processing one request that depends on the answer to the previous request and processing a large collection of independent images. The first task has a natural sequence. The second may offer many separate pieces of work. The processor choice follows that structure. Before picking hardware, describe the operations the application actually performs and how much of that work can happen at once.

Engineers start by looking at the shape of the work. Is the program repeating similar calculations over many inputs? Can those calculations run independently? Is there enough data to keep the processor occupied? Those questions help distinguish a workload that may benefit from a GPU from one that is better handled elsewhere.

This is also why the same GPU can perform differently across applications. A well-matched workload gives it a stream of parallel calculations. A poorly matched one may leave the device waiting or add overhead without removing the real bottleneck. The hardware matters, but fit matters first.

We will return to that distinction when we compare CPUs and GPUs directly. For now, notice that a GPU's identity is not defined only by the images it produces. Its defining idea is the way it applies many similar operations across many pieces of data.

In the KodeFood course, this becomes important when we move from simple image checks to a real vision model. The model's calculations create work that can be handled in parallel, which is why the GPU becomes relevant. Next, let's connect this directly to KodeFood and answer the fundamental question: why does our image-scoring model actually need a GPU?

---
