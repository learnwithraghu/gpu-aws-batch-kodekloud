# Video 001 — Why Not Just Run Jobs on EC2, Lambda, or ECS?

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 001
**Sheet title:** Why Not Just Run Jobs on EC2, Lambda, or ECS?
**Type:** Video
**Runtime target:** ~2.5–3 minutes
**Topic code:** Not provided in source material

---

Before we introduce AWS Batch, it's worth asking a straightforward question: why not run KodeFood's photo processing on EC2, Lambda, or ECS—services you probably already know?

Each of those services fits a different execution rhythm. Friction shows up the moment you push finite, bursty batch work into a tool built for always-on servers or short event callbacks.

Start with Amazon EC2. You get full control over the operating system, networking, and hardware, which is ideal for long-lived servers. For batch jobs, though, EC2 leaves all the orchestration to you. You end up maintaining your own job queue, autoscaling rules, retry loops, failure tracking, and shutdown scripts just so empty machines stop running up the bill when the backlog clears.

AWS Lambda sits at the opposite end. You upload code, an event triggers it, and AWS manages capacity behind the scenes. It's great for lightweight glue logic like validating an upload or writing a metadata record. But suppose a vendor uploads a large menu batch that takes twenty minutes to process, and thirty other restaurants submit at the same time. Lambda hits hard execution-time, memory, and packaging ceilings long before work like that finishes.

Then there's Amazon ECS, which runs Docker containers reliably at scale. Most teams reach for ECS to keep web APIs and long-running services online around the clock. While ECS can launch one-off tasks, it doesn't give you native batch job queues, priority ordering across waiting work, stage dependencies, or backlog-driven capacity scaling out of the box.

That's why engineering teams rarely force one compute service to run an entire product—they match the service to the shape of the work. KodeFood's restaurant portal belongs on an always-on web service because vendors expect instant page responses. Heavy photo processing belongs in a queued batch system because uploads arrive in unpredictable bursts and can run asynchronously without slowing down live traffic.

EC2 handles self-managed servers, Lambda handles short event-driven functions, and ECS handles always-on container services. That leaves a clear gap for finite, queued jobs driven by a changing backlog—and next, we'll look at how AWS Batch is built specifically to fill it.

---
