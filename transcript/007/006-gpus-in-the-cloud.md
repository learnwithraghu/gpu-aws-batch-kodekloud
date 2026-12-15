# Video 006 — GPUs in the Cloud

**Section:** 007 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 006
**Sheet title:** GPUs in the Cloud
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Welcome back. A GPU can be inside your own computer, or it can be part of infrastructure you access through a cloud provider. The processor's purpose does not change, but the way you obtain, prepare, and operate it does.

With a cloud GPU, you request computing capacity from a provider rather than purchasing and maintaining the physical machine yourself. The GPU still exists in a real server, in a real data center. Cloud access gives your application a way to use that hardware through a service or virtual machine, while the provider manages the underlying facility.

That convenience does not remove the need to plan. You still need a workload that can use a GPU, software that is compatible with the device, and a way to deliver input data and collect results. The cloud changes where the machine lives; it does not automatically make the model faster or the application simpler.

Capacity is another difference from a personal computer. A cloud service has to find a suitable machine when you request work. The job may need a particular GPU type, memory size, software environment, and network access. The more specific the request, the more important it is to understand what capacity is actually available.

There is a practical tradeoff here. Keeping a GPU machine ready can reduce the time before work starts, but it can also mean paying for capacity while it is idle. Asking for capacity only when work arrives can reduce idle time, but the job may need to wait for a suitable machine. Teams choose between these behaviors based on how quickly the result is needed and how consistently the workload arrives.

This is why cloud GPU work has two different timing questions. First, how long does the job wait before the service can place it on a machine? Then, once it starts, how long does the application take to process its data? A job that is waiting for capacity has not started running its model yet, so those two delays should not be confused.

In KodeFood, AWS Batch gives us a way to submit GPU work separately from the restaurant portal. The portal can hand off a job, while Batch looks for compute capacity and runs the task when it can. With the setup described earlier in the course, the environment can scale toward zero when there is no work, rather than keeping a GPU machine active all the time.

That separation changes how we operate the system. We inspect the job's scheduling state to understand whether it has been placed, and we inspect application logs after it starts. If the job is waiting, we investigate capacity and resource requirements. If it is running and fails, then we turn to the container, model, input, or permissions.

The cloud is not a shortcut around GPU fundamentals. It is a different way to access the hardware, with additional concerns around capacity, placement, data, and operations. Keep those layers distinct, and the next symptom becomes easier to diagnose.

So we have followed the GPU from its parallel-processing idea to its place in a cloud job. When a cloud GPU job is waiting, what can we learn before the application has even started?

---
