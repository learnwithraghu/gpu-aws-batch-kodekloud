# Video 005 — CPU vs GPU: Why We Need Both

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 005
**Sheet title:** CPU vs GPU: Why We Need Both
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Let's dig into the next piece. If a GPU can do so much parallel work, why does a computer still need a CPU? The short answer is that these processors are designed around different strengths. A useful system gives each one work that fits.

A CPU is a general-purpose processor. It is well suited to controlling a program, making decisions, coordinating steps, and handling work where one result leads to the next. Applications depend on that kind of activity constantly: reading inputs, choosing what to do, managing requests, and organizing the overall task.

A GPU is built to handle many operations in parallel. When a workload contains a large number of similar calculations that can happen at the same time, the GPU can process those pieces efficiently. It is less about replacing the CPU and more about giving a particular kind of work a processor designed for it.

Think of a restaurant kitchen. The CPU is like the person coordinating the order: checking what arrived, deciding which steps happen, and making sure the result gets sent back. The GPU is like a station equipped to repeat one preparation step across many servings at once. The station can be very effective, but it does not manage the entire restaurant.

In a computer system, the CPU commonly prepares work and coordinates the program, while the GPU performs selected parallel calculations. The data must get to the GPU, the work must be expressed in a form the GPU can execute, and the result must return to the rest of the application. Those handoffs are part of the design.

Let's make one prediction. If an application spends most of its time making sequential decisions or waiting for data, will adding a GPU automatically make it faster? No. The GPU can only accelerate work that reaches it and fits its parallel execution model. The slowest part of the overall process still determines the user experience.

The two processors also have to cooperate. The CPU can prepare a batch of inputs, send the appropriate calculations to the GPU, and continue coordinating the broader application. When the GPU finishes, the CPU can use those results in the next step. This division is useful because it keeps the GPU focused on its strength while the CPU remains responsible for control and general-purpose work.

This is why engineers measure before choosing hardware. They look at where time is spent, whether the work can be split into independent pieces, and how much overhead comes from moving data or coordinating the processors. If the model calculation dominates, a GPU may help. If another step dominates, the solution may be somewhere else.

This division matters even when the accelerator does the most visible computation. A complete application still needs to accept a request, prepare inputs, handle errors, and present an outcome. Those responsibilities do not disappear when a GPU is added. They remain part of the system around the accelerated step.

For KodeFood, the CPU continues to run the portal and coordinate the job, while the GPU can handle the vision model's parallel computation. Both roles matter. Next, let's look inside the GPU and connect that parallel behavior to the hardware that makes it possible.

---
