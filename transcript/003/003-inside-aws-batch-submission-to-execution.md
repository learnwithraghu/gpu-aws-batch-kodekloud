# Video 003 — Inside AWS Batch: How a Job Gets From Submission to Execution

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 003
**Sheet title:** Inside AWS Batch: How a Job Gets From Submission to Execution
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Good to see you again. When you open AWS Batch, there is no single button that simply runs your code. Why does the service split one job execution across four separate building blocks?

Because batch workloads change along three independent axes. Your application code updates on one schedule, incoming vendor traffic arrives on another, and underlying compute capacity shifts on a third. Keeping all of those details locked into one rigid configuration would force you to rebuild everything whenever one piece changes.

The first building block is the Job Definition. Think of it as a reusable, versioned blueprint that describes how a piece of work runs. It specifies which container image to pull, how much CPU and memory to reserve, which permissions the container receives, and how retries behave if something fails.

The second building block is the Job itself. A job is a single execution created from that blueprint for one specific unit of work, such as one restaurant's uploaded photo batch. It carries its own runtime inputs and moves through its own lifecycle from submission to completion, while leaving the reusable blueprint untouched.

The third building block is the Job Queue. Callers do not talk directly to worker machines; they submit jobs to a queue instead. The queue acts as an ordered waiting line that holds pending work, handles priority when urgent jobs arrive, and routes jobs smoothly to the compute pool connected behind it.

The fourth building block is the Compute Environment. This is the pool of compute capacity where containers actually run, bounded by minimum and maximum capacity limits. When the queue fills up, the compute environment provisions capacity up to its ceiling; when the queue empties, it can scale all the way down to zero so idle compute stops costing money.

Notice how cleanly this separation helps real engineering teams operate and debug. You can ship a new container image as a fresh job definition revision without touching the queue or your compute pool, or raise capacity limits during a busy season without changing a single line in the portal that submits jobs. Every layer owns one clear responsibility, making changes much safer to deploy.

Let's test this separation with one diagnostic check. Suppose you submit a KodeFood job and notice it stays stuck waiting in the queue, with no container started yet. Should you start debugging your application code inside the container, or inspect the queue mapping, compute environment capacity, and resource requirements? If no container has started yet, your application code has not even run—so you are looking at a scheduling or capacity layer question, not an application bug.

To lock in the architecture, picture KodeFood's kitchen. The job definition is the recipe card. Each job is one restaurant's order. The job queue is the ticket rail lining orders up in sequence, and the compute environment is the kitchen capacity that expands during the dinner rush and powers down when orders clear.

That leaves one critical design decision inside that fourth building block: AWS Batch supports four different compute backends, so where do your jobs actually run and how do teams choose between them?

---
