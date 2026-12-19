# Video 003 — Inside AWS Batch: How a Job Gets From Submission to Execution

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 003
**Sheet title:** Inside AWS Batch: How a Job Gets From Submission to Execution
**Type:** Video
**Runtime target:** ~3–3.5 minutes
**Topic code:** Not provided in source material

---

Open AWS Batch for the first time and there's no single button that just runs your code. Instead, one execution passes through four separate building blocks.

The split exists because batch workloads change along three independent schedules. Your application code ships on one timeline, vendor uploads arrive on another, and underlying compute capacity shifts on a third. Locking all three into one rigid configuration would force you to rebuild everything every time a single piece changes.

First comes the Job Definition—a reusable, versioned blueprint describing how work runs. It names the container image to pull, reserves CPU and memory, attaches permissions, and defines retry behavior if something fails.

Next is the Job itself. A job is one execution stamped from that blueprint for a specific unit of work, like a single restaurant's photo batch. It carries its own runtime inputs and moves through its own lifecycle while leaving the blueprint untouched.

Third is the Job Queue. Callers never talk directly to worker machines; they submit jobs to a queue instead. The queue acts as an ordered waiting line that handles priority when urgent work arrives and routes jobs smoothly to the compute pool behind it.

Fourth is the Compute Environment—the pool of capacity where containers actually execute. You set minimum and maximum limits so capacity grows when the queue fills up and shrinks back down to zero when the backlog clears, keeping idle compute off your bill.

Splitting those four responsibilities makes changes safer and debugging sharper. You can publish a new container image as a fresh job definition revision without touching the queue, or bump capacity limits for a busy season without editing the portal. And if a job sits waiting in the queue with no container started yet, you know your code hasn't even run—you're investigating the queue mapping, capacity, or resource requirements, not an application bug.

KodeFood's kitchen maps straight onto this layout. The job definition is the recipe card. Each job is one restaurant's order. The job queue is the ticket rail keeping orders in line, and the compute environment is the kitchen capacity that expands for the dinner rush and powers down once orders clear.

That still leaves a big choice inside that fourth layer: AWS Batch supports four different compute backends, each balancing control against maintenance. Next, we'll weigh how teams pick between them.

---
