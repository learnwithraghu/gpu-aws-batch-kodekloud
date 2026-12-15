# Video 001 — Why Not Just Call OpenAI or Claude for Image Scoring?

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 001
**Sheet title:** Why Not Just Call OpenAI or Claude for Image Scoring?
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Before we design a custom machine-learning pipeline, let's ask the most obvious question in the room: why not just send every dish photo to an OpenAI or Claude API and ask it for a score?

Honestly, that is a smart first instinct. With a hosted vision API, you do not have to train a model, package dependencies, or provision any special servers. On day one, you send a photo over HTTPS, ask whether the dish looks clear and appetizing, and get a useful answer back.

For a small prototype or a quick experiment, that path is hard to beat. You can test whether automated scoring even helps the menu team without spending weeks building infrastructure first. Many teams start there on purpose, because speed to learning matters early on.

The picture changes when KodeFood moves from a handful of test photos to a real restaurant platform. Imagine hundreds or thousands of vendors uploading new dishes, seasonal menus, and re-shoots every week. Paying a hosted API for every image and retry turns a simple, repetitive catalog check into a variable bill that grows with every new restaurant. Plus, when a vendor fixes one photo and re-submits a folder, you pay to score the same dishes all over again.

Then comes traffic shape. Restaurant updates do not arrive in a neat, steady stream; they show up in rushes right before lunch service or ahead of a weekend promotion. When an external API sits directly in your pipeline, third-party rate limits, network round trips, and upstream slowdowns become your team's bottleneck. And when the API throttles a burst, your menu team is back to waiting.

There is also a quieter engineering risk: model behavior can shift underneath you. Hosted providers update, tune, and retire models on their own schedule. A small change in how a general-purpose model scores lighting or plating can quietly move your approval bar overnight. When a partner asks why yesterday's approved photo failed today, an external black box gives you very little to inspect.

Finally, think about where those photos travel. Vendors trust KodeFood with unpublished menu items, storefront shots, and promotional dishes before they go live. Sending every batch outside your own cloud boundary introduces data-handling reviews, vendor lock-in, and compliance questions that a simple prototype never had to face.

Let's make one quick prediction. Picture a holiday weekend when dozens of restaurants re-upload their menus at once. If every photo calls an external vision API, what hits you first: a surprise invoice, a wall of rate-limit errors, or inconsistent scores across the batch? At scale, you often run into all three.

That gives us a clear mental model for hosted APIs. Calling OpenAI or Claude is like renting general-purpose intelligence one request at a time. You are paying a frontier model capable of writing poetry and debugging code to perform one narrow, repetitive dish-quality check. Renting is convenient, but convenience per call gets expensive when the task is predictable and frequent.

A hosted API is a great way to prove an idea, not always the right way to run a high-volume catalog gate. So how does an engineering team make the build-versus-buy decision—and what happens the moment we decide to build our own model?

---
