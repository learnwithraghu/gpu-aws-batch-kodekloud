# Video 010 — How Batch Schedules Your Jobs

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 010
**Sheet title:** How Batch Schedules Your Jobs
**Type:** Video
**Runtime target:** ~3–3.5 minutes
**Topic code:** Not provided in source material

---

With a compute environment, a queue, and a job definition all wired up, what actually happens the moment you submit a job?

Instead of launching a container right away, AWS Batch walks every job through an explicit lifecycle. Reading those states accurately turns vague waiting times into clear signals you can diagnose in seconds.

The moment a job enters a queue, it starts in `SUBMITTED`—Batch has accepted your request. It moves quickly into `PENDING` while Batch checks whether any upstream jobs or prerequisites still need to finish. Once nothing's blocking it anymore, the job enters `RUNNABLE`.

`RUNNABLE` is the state that surprises people most, because it sounds more active than it is. It means the job is eligible and waiting in line for compute capacity, not that your code has started. No container's running on any host, and no application logs exist yet.

While work waits in `RUNNABLE`, the scheduler goes to work. It weighs queue priority, reads the exact CPU and memory on the job definition, and evaluates the compute environments linked to that queue. If capacity is sitting at zero or every existing host is full, Batch scales the compute environment up and launches fresh capacity to fit the backlog.

Once a suitable host registers with room to spare, the scheduler places the job there. The state moves to `STARTING` while the container image pulls and configures, then `RUNNING` once your program executes. Exit cleanly with status zero and you get `SUCCEEDED`; crash or hit a timeout and you get `FAILED`, unless your job definition allows automatic retries.

That lifecycle also splits failure debugging cleanly down the middle. A job stuck in `RUNNABLE` for ten minutes hasn't launched a container yet, so you inspect capacity, quotas, or resource fit instead of blaming your code. A job that hits `RUNNING` and fails two seconds later actually ran—so that's when you head straight to its logs. And because ephemeral Batch hosts vanish once the queue drains, streaming those logs to a central destination during `RUNNING` is what lets you read them long after the machine is gone.

Think of the scheduler as an air-traffic controller separating time waiting on the runway from what happens in the air. Next, let's submit our first CPU job and watch those states and logs play out live.

---
