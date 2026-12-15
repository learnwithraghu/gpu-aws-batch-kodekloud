# Video 002 — The KodeFood Platform

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 002
**Sheet title:** The KodeFood Platform
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. We have a restaurant, a menu team, and a growing collection of dish photos. Before we ask how a GPU fits into the story, let's take a little time to see how those pieces connect.

The first piece is the portal. Restaurant staff choose a dish photo, give it a name, and submit an update. In the starting version, the portal is intentionally simple: it acts like a digital counter where staff can prepare a batch and hand it to the menu team.

That counter is useful, but it does not solve every problem behind the counter. A photo has to be kept somewhere, the review process has to make sense, and the final decision has to get back to the people who need it. As the course develops, those responsibilities become easier to see because we introduce them one at a time.

Storage is one of those responsibilities. In the local starting version, the application keeps the submitted material close to itself. That's convenient for learning the workflow, but it is not the same as giving later cloud processes a dependable place to find each vendor's photos. We will move that part to Amazon S3, so the web application does not have to be the permanent home for the images.

This gives us a clean handoff. The portal can finish receiving a batch, while a later process can find the images using the vendor's storage location. If something goes wrong, the team can ask a more focused question: did the photo reach storage, or did the scoring step have trouble with it? Clear boundaries make the system easier to understand as well as easier to change.

Then comes the decision process. We first try a lightweight scorer that looks at simple visual signals, such as brightness, contrast, and sharpness. That gives us a useful first step, but those signals cannot describe everything people notice when they look at food. Later, we introduce a deeper vision model and see what more capable image analysis asks of the computer.

Here is the boundary that will matter as the platform grows: the portal is there to help people submit and understand their request. Image scoring is a separate kind of work. If we ask a web request to wait while that work happens, the person at the counter waits too, and the application has fewer resources available for other requests.

So the later design gives the heavy task its own worker. Amazon S3 holds the input and results. AWS Batch provides a way to schedule a finite job. A GPU can help with the demanding model work, but only when the job is ready to run and the required capacity is available.

One way to picture the whole platform is as a restaurant with a front counter, a pantry, and a kitchen. The counter receives the order. The pantry keeps the ingredients organized. The kitchen handles the preparation. They work together, but we would not ask one person at the counter to stop serving everyone else while cooking every meal.

That is the platform we are going to build toward, one piece at a time. Now, what starts to go wrong when the number of vendor photos grows and the work behind each photo gets heavier?

---

## Further reading (not spoken)

- [KodeFood restaurant portal](../../01-restaurant-portal/README.md) — the starting web workflow and its manual review baseline
- [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) — the lightweight web framework used by the portal
- [Amazon S3 user guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) — object storage used later in the platform
