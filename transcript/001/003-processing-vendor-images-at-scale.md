# Video 003 — The KodeFood Problem: Processing Vendor Images at Scale

**Section:** 001 — The Real-World GPU Problem
**Lecture#:** 003
**Sheet title:** The KodeFood Problem: Processing Vendor Images at Scale
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Picture the menu team receiving a few new dish photos. They can look through them, make a decision, and update the catalog. Now imagine photos arriving from many vendors at once. The work for each photo is familiar, but the number of decisions waiting in line has changed.

In KodeFood, a restaurant may wait up to 24 hours for the menu team to review its photos. With a small number of submissions, that delay may feel manageable. As more restaurants join, each one adds another batch to the same queue. If requests arrive faster than the team can review them, the waiting line keeps growing, even when everyone is working carefully.

This is the first part of the problem: volume. It is not just the total number of pictures; it is also when they arrive. A quiet morning can be followed by a rush of menu updates. A team sized for the average day may struggle during a busy one, and restaurants still experience the wait from their side of the process.

The second part is the decision itself. A menu photo is not just a file to count. The team is trying to judge whether it is useful for customers and suitable for the catalog. A quick check for brightness or sharpness can catch some obvious issues, but it cannot describe everything a person notices in a picture of food. A score can look precise while still missing what the review is actually about.

More capable image analysis has its own cost. A vision model examines far more patterns than a simple measurement does, and that means more computation. So as the workload grows, the system is under pressure from two directions at once: more images to examine, and more work required for each image.

Where that work runs can make the wait visible in a different way. In the course's CPU example, image scoring happens as part of the web request. The person submitting photos sees the page waiting while the application reads the images and performs the calculation. A single slow request is noticeable. Several slow requests make it harder to know whether the delay is one user's batch or a wider slowdown in the application.

Is the menu team still reviewing earlier submissions? Is the application spending time getting the images ready? Or is the image calculation itself taking most of the time? To a restaurant waiting for an update, all three can look like the same thing: nothing is happening.

But they are different kinds of pressure. A people-sized queue grows with incoming demand. A limited visual check may not answer the catalog's real question. And a compute-heavy model can occupy time and resources that the website also needs. Calling all of that simply "slow" hides the useful detail.

As the course continues, we will observe those pressures one by one: the manual review baseline, the lightweight score, and the longer wait when a deeper model runs on CPU. Keep these questions in mind as the work grows: how many images are waiting, what kind of judgment does each need, and where is the time actually going?

In the next part, we will start learning the language used to describe queued work. As we do, hold on to that last question: what does it mean for work to be waiting, and what can we learn from that state?

---

## Further reading (not spoken)

- [Why CPU Isn't Enough: CLIP scorer on CPU](../../05-why-gpu-clip-scorer/README.md) — the course's CPU workload and latency observations
- [Hugging Face CLIP documentation](https://huggingface.co/docs/transformers/model_doc/clip) — the vision model used in the later CPU workload
- [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) — the web application framework used in the course example
