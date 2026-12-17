# Video 001 — Why Not Just Run Jobs on EC2, Lambda, or ECS?

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 001
**Sheet title:** Why Not Just Run Jobs on EC2, Lambda, or ECS?
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome to the next section. Before we reach for any specialized batch service, let's ask a practical engineering question: why not just run KodeFood's photo processing jobs on EC2, Lambda, or ECS?

Every compute service on AWS is designed around a different execution rhythm. Friction starts when a team forces finite, bursty batch work into a tool built for always-on servers or tiny event callbacks. Comparing the tools you already recognize makes that gap easy to spot.

Start with Amazon EC2. EC2 gives you virtual machines with complete control over the operating system, networking, and hardware. That flexibility is great when you manage long-lived servers, yet for batch jobs it leaves you holding all the orchestration work. You end up writing your own job queue, autoscaling rules, retry loops, failure tracking, and shutdown scripts so empty machines stop costing money when the backlog clears.

AWS Lambda sits at the opposite end of the spectrum. You upload code, an event triggers it, and AWS handles all capacity automatically. Lambda shines for short, lightweight glue logic, like validating an upload or writing a quick metadata record. However, it enforces strict execution-time limits, memory ceilings, and packaging constraints that break down when jobs run for many minutes or require heavy libraries and specialized hardware.

Then there is Amazon ECS, which runs Docker containers reliably at scale. Most teams use ECS for long-running services and web APIs that stay up to handle continuous traffic. While ECS can launch one-off standalone tasks, it does not give you native batch job queues, priority ordering across waiting work, job dependencies between stages, or backlog-driven capacity scaling out of the box.

In production, teams rarely force a single compute service to handle every part of a product; they match the tool to the execution pattern. KodeFood's restaurant portal belongs on an always-on web service because vendors expect immediate page responses. Heavy photo processing belongs in a queued batch system because jobs vary widely in size, arrive in unpredictable bursts, and run asynchronously without blocking the user or slowing down live web traffic.

Let's run a quick diagnostic check. Imagine a vendor uploads a large menu batch that takes twenty minutes to process, and thirty other restaurants submit menus at the same time. Which service hits a hard execution-time wall first, and what extra machinery would plain EC2 force your team to build? Lambda hits the time ceiling first because it is built for short invocations rather than twenty-minute processing runs, while plain EC2 forces your team to build and maintain the queue, the worker autoscaler, and the scale-to-zero cleanup yourself.

Keep one practical mental model in mind whenever you evaluate AWS compute. Match the service to the lifecycle of the work: EC2 for self-managed servers, Lambda for short event-driven functions, and ECS for always-on container services. That comparison leaves one very clear operational gap for finite, queued jobs driven by a changing backlog.

So what AWS service is purpose-built to fill that exact gap for queued, finite compute?

---
