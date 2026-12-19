# Video 008 — Anatomy of a Job Definition

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 008
**Sheet title:** Anatomy of a Job Definition
**Type:** Video
**Runtime target:** ~3–3.5 minutes
**Topic code:** Not provided in source material

---

We've built a compute environment that supplies capacity and a queue ready to accept work, yet neither one knows what program to run.

That's the job of the Job Definition. Without it, a queue only knows where compute lives—not which container to launch, how big it is, or what it's allowed to access. Every Batch job points back to a job definition as its execution contract.

At the center sit the container image and entry command. Packaging your code as a container ensures the exact same runtime, libraries, and script execute in AWS Batch as they did locally. The queue doesn't care what language you wrote; it only needs an image and a command.

Right beside the image sit CPU and memory requirements. It's easy to treat those numbers as rough hints, but Batch enforces them as a strict scheduling contract. The scheduler uses them to verify whether a job fits on a host, and the container runtime uses them as execution boundaries. Ask for more memory than any host in your compute environment offers, and Batch won't launch the container at all—the job simply never places.

Permissions come next, split cleanly across two separate roles. One role handles infrastructure duties for the platform, like pulling your container image and shipping logs off the host. A second job role belongs to the application code itself, granting only the data access the container needs to read inputs and write results. That separation keeps blast radius small and makes permission errors far quicker to isolate—you can tell immediately whether the host failed to pull the image or the code lacked access to its data.

The job definition also wires in dynamic inputs, logging, and failure guardrails. Environment variables and parameter placeholders pass run-specific context into each execution without rebuilding the image. Centralized log routing moves standard output off the worker immediately—which matters because ephemeral Batch instances disappear once jobs finish. Retry counts and execution timeouts keep transient network blips or hung processes from stalling the queue or racking up wasted compute.

Finally, job definitions use immutable numbered revisions. Changing memory, swapping an image tag, or tweaking a role never overwrites revision one in place; Batch creates revision two instead. If a rollout misbehaves in production, rolling back simply means pointing new submissions back to revision one.

In short, one versioned blueprint settles four things before a job runs: what code executes, what machine size it fits, what it's allowed to touch, and how it fails safely. Next, let's jump into the console and create our first CPU job definition.

---
