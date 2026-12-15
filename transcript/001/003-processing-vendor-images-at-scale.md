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

Those two pressures can reinforce each other. A larger batch means more individual images need attention. If the review also asks for a richer judgment, the work attached to each image increases too. A small delay on one photo may seem unimportant, but across a large batch it becomes part of a much longer wait.

From the restaurant's point of view, the details are invisible. Staff submit a set of photos and hope the menu is updated. They may not know whether earlier submissions are still waiting, whether an image is hard to assess, or whether the amount of analysis is simply taking longer than expected. They only experience the gap between sending the photos and seeing the result.

That is why "slow" is too simple a description of the problem. The review queue can grow as more vendors arrive. A quick visual check may miss the qualities the team cares about. And richer image analysis brings a heavier workload for every photo. These pressures can appear together, which makes the scale problem feel bigger than any one slow step.

As the course continues, we will look at those pressures in order: the manual review baseline, the limits of a lightweight score, and the increased work involved in analyzing images more deeply. For now, keep the scale of the problem in view. How many images are arriving, how much judgment does each one require, and how does that waiting time feel to the people depending on the result?

Before we build any custom infrastructure to solve this, there is an obvious first question to ask. Instead of building our own scoring system, why not just send these dish photos to a hosted AI API and let it handle the work?
