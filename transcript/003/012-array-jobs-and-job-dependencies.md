# Video 012 — Array Jobs and Job Dependencies

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 012
**Sheet title:** Array Jobs and Job Dependencies
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

You just watched a single job travel from submission to logs. Real production pipelines rarely stop at one standalone job, so how does AWS Batch handle hundreds of parallel inputs or multi-step workflows without forcing you to write custom orchestration scripts?

It gives you two native building blocks right inside job submission: array jobs and job dependencies. Together they let you express both fan-out parallelism and strict ordering while keeping every individual container small and focused.

Start with array jobs. Imagine one hundred restaurants upload new dish folders over a busy weekend. Instead of writing a loop in your portal that makes one hundred separate submission calls, or stuffing all one hundred folders into one giant slow job, you submit a single array job with a count of one hundred.

AWS Batch fans that single submission out into one hundred child jobs automatically. Each child job runs the same job definition, receives its own unique index number from Batch, and uses that index to pick up its own slice of input data. The compute environment scales up to run as many child jobs in parallel as capacity limits allow, while keeping each failure isolated so one bad folder never ruins the other ninety-nine.

Now look at the second pattern: job dependencies. Sometimes work cannot happen all at once because step two genuinely needs step one's output first. You might need to validate and normalize incoming images before scoring them, or build a combined catalog summary only after every dish folder finishes processing.

Instead of polling in a loop from your web server to ask when step one is done, you submit step two right away and declare a dependency on step one's job identifier. Batch holds step two in the pending state automatically—using zero compute—until the upstream job succeeds. If step one fails, downstream steps stay safely blocked rather than wasting compute on incomplete inputs.

Real engineering teams often combine both patterns into a clean fan-out, fan-in pipeline. An array job processes dozens of independent folders concurrently, and a single summary job depends on the entire array. That summary job stays parked safely in pending until the very last child job finishes, and then wakes up automatically to gather the results into one final output.

Let's test this with one diagnostic check. Suppose KodeFood needs to score two hundred independent restaurant folders and then publish one daily catalog report once every folder is scored. Which pattern handles the two hundred folders efficiently, and which protects the daily report from running too early? An array job fans out all two hundred folders in parallel with isolated retries, while a job dependency holds the daily report in pending until the array succeeds.

Keep this clean mental model in mind whenever you design batch pipelines. Array jobs scale outward across independent parallel slices of data, while job dependencies chain forward across ordered stages—keeping every container simple, focused, and easy to restart on its own.

Looking at your own workloads, which tasks could fan out safely as parallel array children, and which stages truly need an upstream dependency before they start?

---
