# Video 008 — Anatomy of a Job Definition

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 008
**Sheet title:** Anatomy of a Job Definition
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Let's keep building on what we just set up. You now have a compute environment ready to supply capacity and a job queue ready to accept work, yet neither one knows what program to run.

That missing piece is the Job Definition. Without it, a queue only knows where work could run, not what container to launch, how big that container is, or what permissions it needs. Every Batch job points back to a job definition as its execution blueprint.

At the core of that blueprint sit the container image and entry command. Packaging your code as a container ensures the exact same runtime, libraries, and script execute in AWS Batch as they did when your team tested locally. The queue does not care what language your job uses, only which image and command to launch.

Right alongside the image come resource requirements: CPU and memory. Beginners often assume those numbers are rough estimates, but in AWS Batch they act as a strict scheduling contract. The scheduler uses your requested CPU and memory to decide whether a job fits on a host, and the container runtime uses them as boundaries while the job runs.

Next come permissions, separated cleanly into two distinct responsibilities. One role handles infrastructure duties on behalf of the platform, such as pulling your container image and sending logs out of the host. A separate job role belongs to the application code itself, granting only the data permissions the container needs to read inputs and write results. Separating host duties from application permissions keeps security tight and makes permission failures much easier to isolate.

The job definition also wires up runtime inputs, centralized logging, and failure guardrails. Environment variables or parameter placeholders pass dynamic context to each run without rebuilding the container image. Centralized log routing sends standard output off the worker machine immediately, which is vital because ephemeral Batch instances vanish after jobs finish. Retry counts and execution timeouts protect the queue from transient network hiccups or hung processes.

One subtle operational feature makes job definitions safe in production: immutable numbered revisions. Whenever you update memory limits, swap an image tag, or adjust permissions, Batch creates a new revision number rather than overwriting the old one in place. If a rollout misbehaves in production, rolling back simply means pointing new submissions to the previous known-good revision.

Let's test this with one diagnostic check. Suppose a job definition requests more memory than any machine in your compute environment actually provides. Does the container start and throw an error inside your code, or does Batch fail to place the job at all? Batch fails to place it at all—because resource requirements are evaluated during scheduling before any container launches.

Hold onto one clear mental model. A job definition is a versioned contract answering four questions: what code runs, how much compute it fits into, what it is allowed to touch, and how it behaves when things go wrong.

Now that you understand every piece inside that blueprint, let's create our first CPU job definition and wire it up for execution.

---
