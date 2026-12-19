# Video 012 — Array Jobs and Job Dependencies

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 012
**Sheet title:** Array Jobs and Job Dependencies
**Type:** Video
**Runtime target:** ~2.5–3 minutes
**Topic code:** Not provided in source material

---

You've seen one job travel from submission all the way to its logs. Production pipelines rarely stop at a single standalone run, so how do you handle hundreds of parallel inputs or multi-step workflows without writing custom orchestration scripts?

AWS Batch builds two primitives right into job submission: array jobs and job dependencies. Together they cover both fan-out parallelism and strict ordering while keeping every container small and focused.

Start with array jobs. Suppose a hundred restaurants upload new dish folders over a busy weekend. Instead of looping in your portal to submit a hundred separate requests—or cramming every folder into one slow mega-job—you submit one array job with a size of a hundred.

Batch fans that single request out into a hundred child jobs automatically. Each child runs the same job definition, receives its own index—zero, one, two, all the way up to ninety-nine—and processes its own slice of input data. Your compute environment runs as many in parallel as its limits allow, and retries stay isolated so one bad folder never takes down the other ninety-nine.

Job dependencies solve the opposite problem: work that has to happen in order. Maybe step two needs validated images from step one, or a daily catalog summary can't run until every restaurant folder is scored.

Rather than polling from your web server to wait for step one, you submit step two immediately and declare a dependency on step one's job ID. Batch parks step two in `PENDING`—burning zero compute—until the upstream job succeeds. If step one fails, downstream steps stay safely blocked instead of wasting compute on incomplete data.

Combine both and you get a clean fan-out, fan-in pipeline: an array job scores two hundred independent restaurant folders in parallel, and a single daily report job depends on the entire array. It stays safely parked in `PENDING` and wakes up automatically only after every last child job finishes.

Looking at your own workloads, which steps can fan out safely as parallel array children, and which truly need an upstream dependency before they start?

---
