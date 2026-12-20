# Video 012 — More AWS Batch Features: Array Jobs and Job Dependencies

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 012
**Sheet title:** More AWS Batch Features: Array Jobs and Job Dependencies
**Type:** Video
**Runtime target:** ~2 minutes
**Topic code:** Not provided in source material

---

You just ran a single Batch job end to end, and for KodeFood that's all our core pipeline needs—one vendor submission maps cleanly to one job. Before we wrap up this section, it's worth knowing two built-in AWS Batch features you can grow into later when workloads move past single runs.

The first is array jobs. When you need to run the same job definition across hundreds of independent inputs at once, you don't have to loop and submit hundreds of separate requests. You submit one array job, and Batch fans out indexed child jobs automatically—zero, one, two, and up—running them in parallel up to your compute limits, with isolated retries so one bad input never blocks the rest.

The second is job dependencies. When work has to run in strict order—like step two waiting on step one to finish—you can submit both jobs right away and link them by job ID. Batch holds the downstream job in `PENDING`, burning zero compute, until the upstream work succeeds. If step one fails, step two stays safely blocked instead of wasting compute on incomplete data.

Neither feature is required to build KodeFood, so we'll keep our pipeline simple with single jobs throughout this course. Still, knowing Batch supports parallel fan-out and ordered stages natively means you won't have to jump straight to external orchestration tools the moment a real-world workload scales up.

With our Batch compute foundation verified alongside the restaurant portal, we now have both core pieces in place. Next, we'll start connecting them together into one working platform.

---
