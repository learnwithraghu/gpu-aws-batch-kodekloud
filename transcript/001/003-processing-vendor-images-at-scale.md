# Video 003 — The KodeFood Problem: Processing Vendor Images at Scale

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 003
**Sheet title:** The KodeFood Problem: Processing Vendor Images at Scale
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Picture the menu team receiving a few new dish photos. They can look through them, make a decision, and send an update back. Now picture that same team receiving photos from many vendors, all around the same time. The work has not changed, but the line has.

In KodeFood, the starting process gives restaurants a response that review may take up to 24 hours. For a small number of updates, a human review may feel perfectly reasonable. As the number of vendors and photos grows, though, each submission adds another item to the same queue. Even a careful team can become the slowest part of the customer experience.

It is tempting to respond by saying, "Let's automate the review." That is a good direction, but it is not the whole answer. A simple score can measure things like brightness or sharpness. Those signals are easy to explain, and they make a useful first experiment. But they cannot tell us everything about whether a dish photo looks clear, appealing, or appropriate for a menu.

For that, we move toward a real vision model. It can analyze richer patterns in an image, but richer analysis requires more computation. And now we have two problems to solve: how to evaluate the photo well, and where that work should happen.

If we put every step into the website request, the restaurant staff may wait while the application reads the images and runs the model. During that time, the web worker handling the request is busy. Under a small demonstration, that can look like a slow button. With a real workload, tying up web requests can also make it harder for the application to respond to other people.

The important distinction is that image processing is not the same kind of work as accepting a form submission. The portal should acknowledge the request and keep serving people. The model can work through the images separately and leave a result that the portal can show when it is ready.

That distinction also gives us a better way to investigate delays. If a batch is waiting for review, the people may be the limiting step. If the images have not reached shared storage, the model has nothing to read. If scoring has started and the web request remains open, then compute and application responsiveness deserve a closer look. Different symptoms point to different parts of the journey.

We will prove this to ourselves in stages. First, we see the manual baseline. Then we try a small CPU scorer, and later run CLIP on CPU inside the application so we can observe the time and the wait directly. Only after that do we move the model work into an AWS Batch job with GPU capacity.

Think of the portal as the restaurant's front counter and the model as the kitchen. If the person taking orders has to cook every dish before helping the next guest, the whole restaurant slows down. Give the kitchen its own workflow, and the counter can keep doing its job.

Next, we will build the foundation for that separate workflow. How does AWS Batch organize the compute, the waiting line, and the instructions for a job?

---

## Further reading (not spoken)

- [Why CPU Isn't Enough: CLIP scorer on CPU](../../05-why-gpu-clip-scorer/README.md) — the course's CPU workload and latency observations
- [AWS Batch user guide](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html) — running batch work separately from web requests
- [Amazon EC2 G4 instances](https://aws.amazon.com/ec2/instance-types/g4/) — GPU instance family used in the course's later Batch stage
