# Video 010 — How Batch Schedules Your Jobs

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 010
**Sheet title:** How Batch Schedules Your Jobs
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Great—now every core piece is on the board. We have a compute environment, a job queue, and a job definition, so what actually happens behind the scenes the moment you submit a job?

Instead of launching a container blindly, AWS Batch walks every job through a clear sequence of lifecycle states. Understanding those states turns mysterious waiting times into predictable operational signals you can diagnose in seconds.

The moment a job enters a queue, it starts in the submitted state, meaning Batch has accepted the request into the system. Almost immediately it moves to pending while Batch checks whether the job is waiting on any upstream prerequisites or earlier jobs. Once it is eligible to run with no blockers left, the job enters the runnable state.

Runnable is the state that surprises people most, so pay close attention to what it actually means. Runnable means the job is ready and waiting in line for compute capacity, not that your code is executing yet. No container has started on any host, and your application logs do not exist yet.

While jobs sit in runnable, the Batch scheduler goes to work. It inspects the queue's priority, checks the exact CPU and memory requested by the job definition, and evaluates the compute environments attached to that queue. If capacity is currently at zero or existing hosts are already full, Batch scales the compute environment up and launches fresh capacity that fits the waiting jobs.

Once a suitable host registers and has enough room, the scheduler places the job onto that machine. The job moves into starting while the container image is pulled and configured, and then into running once your program begins executing. If your code finishes cleanly with a zero exit status, the job becomes succeeded; if it crashes or hits a timeout, it becomes failed—or automatically retries if your job definition allows extra attempts.

Notice why centralized logging matters so much at the end of that lifecycle. Batch workers are ephemeral, meaning they terminate once the queue drains and idle instances shut down. Shipping logs out continuously during the running state guarantees your team can inspect every error message and timing line long after the underlying host machine disappears.

Let's apply this lifecycle in one quick diagnostic check. Compare two failures: Job A stays stuck in runnable for ten minutes, while Job B reaches running and fails two seconds later. Which one points to capacity or resource fit, and which one points to application code or container permissions? Job A points to placement, capacity, or host limits because no container started, whereas Job B actually launched your container—so you should inspect its logs immediately.

Here is the mental model to keep in mind whenever you watch a job run. The Batch scheduler acts like an air-traffic controller, cleanly separating waiting on the runway for capacity from what happens once the flight is actually in the air.

Let's put this lifecycle to work by submitting our first CPU job and watching those states and logs unfold live.

---
