# Video 002 — Choosing an In-House Model — And the First Question Data Science Asks

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 002
**Sheet title:** Choosing an In-House Model — And the First Question Data Science Asks
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Let's pick up right where we left off. We just saw where a hosted vision API starts to pinch once dish photos arrive at scale. Does that mean every engineering team should reject external APIs and build its own model from scratch? Not automatically.

In real engineering reviews, build versus buy is not about pride; it is about the shape of the problem. A hosted API still wins when photo volume is low, when requirements change every week, or when a team has no machine-learning staff to own a model. In those cases, paying per call saves months of engineering time, and you happily accept a variable bill in exchange for zero model maintenance.

KodeFood's problem has a different shape. Our task is narrow and repetitive: score vendor dish photos against a steady quality bar, day after day. Volume grows with every new restaurant, approval decisions must stay consistent across batches, and unpublished vendor photos are much easier to govern when they never leave our own cloud boundary.

So the platform team makes a clear technical call. Instead of renting scores from an external API forever, we decide to build and run our own image-scoring model inside KodeFood. We have a Data Science team ready to design and train it, and platform engineering will support the system that runs it. That shifts the question from API pricing to how we run the model reliably in production.

Picture that first kickoff meeting between engineering and Data Science. We walk them through the restaurant portal, the twenty-four-hour review backlog, and the steady stream of incoming dish photos. We explain that we want an automated score that actually understands what makes a food photo clear, appetizing, and ready for the catalog.

The Data Scientists listen carefully, nod at the problem, and start sketching how a vision model would evaluate those images. Then, before anyone opens a notebook or talks about a single line of model code, they look across the table and ask one immediate question: do we have GPUs?

Pause on that moment for a second, because it reveals how ML work actually starts in a company. Notice what the Data Science team did not ask first. They did not ask about the web framework, the upload button, or the database schema. Their very first question was about hardware.

That question captures the real tradeoff of building in-house. Moving away from OpenAI or Claude does not make the heavy computation disappear; it moves that computation onto infrastructure your team has to understand and provide. When a third-party API handled the request, their data centers absorbed all that math behind the scenes. Now it lives on our side of the fence, trading a per-request bill for compute responsibility.

For a platform engineer, it is tempting to immediately jump into a cloud console and start clicking through expensive hardware options. Wait. Before we say yes, open a cloud account, or promise capacity to the Data Science team, we need to understand what they are actually asking for.

Owning the model means owning the compute behind it. So before we pick any infrastructure or promise a single machine to our Data Science team, let's answer a simpler question for ourselves: what is a GPU, really?

---
