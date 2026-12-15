# Video 002 — The KodeFood Platform

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 002
**Sheet title:** The KodeFood Platform
**Type:** Video
**Runtime target:** 2–3 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Before we talk about GPUs, let's get clear on the platform they will eventually support.

KodeFood starts with a simple need: restaurants want to send dish photos to update their menus. In the first version, staff use a small web portal to add a photo and its name, then submit the batch to the menu team.

That portal is the front door, not the whole system. Behind it, photos need a place to live, a process to evaluate them, and a clear result that helps the team decide what to publish.

We will evolve those pieces one at a time. First, the portal gives us a working baseline. Then we move photos to Amazon S3 so they are available outside the web server. A lightweight scorer shows how automated decisions can work. Later, a deeper vision model helps us assess image quality more intelligently.

As the work grows, we keep one boundary in mind: the website should handle conversations with people, while heavy image processing can happen somewhere built for that task. AWS Batch will become that worker when we reach the GPU part of the course.

Picture the platform as a restaurant: the portal takes the order, storage keeps the ingredients ready, and a separate kitchen handles the demanding preparation.

Now that we know the pieces, what problem makes this extra processing necessary?

---

## Further reading (not spoken)

- [KodeFood restaurant portal](../../01-restaurant-portal/README.md) — the starting web workflow and its manual review baseline
- [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) — the lightweight web framework used by the portal
- [Amazon S3 user guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) — object storage used later in the platform
