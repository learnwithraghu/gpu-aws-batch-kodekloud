# Video 001 — The Course Approach

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 001
**Sheet title:** The Course Approach
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Imagine it's the start of a busy lunch service. A restaurant has added a new dish, someone takes a photo, and the team wants that dish to appear on the menu. The photo itself is only the beginning. Someone still needs to receive it, review it, and decide what happens next.

That small moment is where our course begins. We will follow the photo through KodeFood, a restaurant platform that helps vendors submit dish images for review. Instead of beginning with a list of AWS services, we will begin with the work people are trying to get done.

In the first version, the process is mostly manual. A restaurant sends its photos to the menu team, and the team may take up to 24 hours to review them and update the catalog. That may be manageable when there are only a few requests. But it gives us a useful question to carry through the course: what happens when more vendors, more photos, and more demanding image checks arrive?

We will take the system one step at a time. First, we get to know the restaurant portal and the workflow it supports. Then we learn the basic AWS Batch pieces: where compute comes from, how jobs wait for a place to run, and how a job's instructions are described.

After that, we move the incoming photos into Amazon S3, so they are not tied to the web server that received them. We introduce a simple image scorer, then a more capable vision model. Each step gives us a new way to think about the same business need: helping the menu team make a decision without making the restaurant wait on a slow website request.

The order matters. We are not collecting services like souvenirs. We are following a trail of practical questions. Where should the photos live? What can a lightweight score tell us? What changes when the model needs more computing power?

Along the way, we will pause to notice the difference between a system that is slow and one that cannot start at all. We will learn to follow a photo from submission to result, and to ask which part of that journey is taking the time. That habit is more useful than memorizing a service name, because it helps us choose the next question when a real system behaves differently than expected.

When the real vision model makes CPU processing slow, we will be able to see the bottleneck for ourselves. Then we can move that work to a GPU job in AWS Batch, separate from the web application. That separation is not a shortcut or a magic speed button. It is a design choice that lets the website and the image-processing job focus on different kinds of work.

Think of the course like preparing a kitchen for a larger service. First, understand the orders and the handoffs. Then arrange a reliable place for the ingredients. Finally, bring in the right equipment for the demanding preparation. In the next video, let's walk around that kitchen and meet the parts of the KodeFood platform.

---

## Further reading (not spoken)

- [KodeFood course overview](../../README.md) — the six-stage progression from portal to AWS Batch GPU scoring
- [AWS Batch user guide](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html) — what Batch is designed to run
