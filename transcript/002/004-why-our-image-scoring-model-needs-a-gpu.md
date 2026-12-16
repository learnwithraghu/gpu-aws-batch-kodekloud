# Video 004 — Why Our Image Scoring Model Needs a GPU

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 004
**Sheet title:** Why Our Image Scoring Model Needs a GPU
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. Now that we know a GPU is built to run many similar operations in parallel, let's answer the fundamental question behind our Data Science team's request: why does KodeFood's image-scoring model actually need one?

Start with what does not need a GPU. If we only checked basic rules on a vendor's photo—like file size, image dimensions, or a quick brightness average—a regular server processor would finish in a blink. There is very little math involved, so adding special hardware would bring extra cost without solving a real problem.

Our goal is much harder than checking file size. We want a model that looks at a dish photo and judges whether it is clear, appetizing, and ready for the catalog. To a machine, that photo is not a plate of food; it is a large grid of pixels, and every pixel is a set of numbers describing color and light.

We do not need to unpack every mathematical formula to see what happens next. To judge the image, the model passes that grid of numbers through stage after stage of calculations—spotting edges, textures, shapes, and lighting patterns until it produces a reliable quality score. Even a single dish photo turns into millions of small numerical operations.

Here is the fundamental reason GPUs matter: most of those calculations follow the exact same pattern, and huge groups of them do not have to wait for each other. Thousands of pixel regions can be evaluated side by side. Now pair that with how restaurants actually use KodeFood—vendors rarely upload one picture at a time; they submit whole folders of menu photos in a batch.

What happens when a team runs a model like this without a GPU? Usually, nothing breaks on the first test. One photo finishes on a normal machine, and the early demo looks fine. The real pressure appears in production when dozens of restaurants update their menus right before a lunch rush or a weekend promotion.

Let's make one quick prediction. If thirty dish photos arrive in a single vendor upload, and every photo has to grind through millions of repeated pixel calculations mostly step by step, what happens to our catalog pipeline? The twenty-four-hour review backlog we wanted to eliminate does not disappear—it simply shifts from a human waiting line into a compute waiting line.

That is why Data Science asked about GPUs before anyone wrote application code. In real engineering teams, you do not ask for a GPU just because a project uses machine learning. You ask for a GPU when the work is dominated by heavy, repetitive math across large grids of data—and image scoring sits squarely in that category.

Keep this simple mental model in mind. A dish photo becomes a grid of numbers. Scoring that photo becomes massive, repeatable math across those numbers. Repeating similar math across huge sets of numbers in parallel is the exact job a GPU was built to do.

We have answered the fundamental question for KodeFood without even opening the hardware yet: our model needs a GPU because the shape of image scoring matches parallel computation. Our menu scorer is just one example of a workload with that shape. Once you recognize it, a bigger question opens up: how many other modern computing problems look just like this?

---
