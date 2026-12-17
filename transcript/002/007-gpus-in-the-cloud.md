# Video 007 — GPUs in the Cloud

**Section:** 002 — GPU Fundamentals: From Silicon to Cloud
**Lecture#:** 007
**Sheet title:** GPUs in the Cloud
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Great to see you again. A GPU can be inside your own computer, or it can be part of infrastructure you access through a cloud provider. The processor's purpose does not change, but the way you obtain, prepare, and operate it does.

With a cloud GPU, you request computing capacity from a provider rather than purchasing and maintaining the physical machine yourself. The GPU still exists in a real server, in a real data center. Providers make that capacity available in different forms: a GPU-backed virtual machine, a managed machine-learning environment, or a service that runs queued compute jobs.

That convenience does not remove the need to plan. You still need a workload that can use a GPU, software that is compatible with the device, and a way to deliver input data and collect results. The cloud changes where the machine lives; it does not automatically make the model faster or the application simpler.

AWS, Microsoft Azure, and Google Cloud all offer ways to access GPU computing, but their options are not identical. The GPU types, machine sizes, locations, software tools, and ways to run workloads can differ. So comparing clouds is not just comparing a chip name. It is also comparing how easily the service fits the application and the team's way of working.

There is a practical tradeoff in how that capacity is offered. A virtual machine gives a team more direct control of the environment. A managed machine-learning service can provide more of the model-development and deployment tooling. A batch or cluster service can help run work that arrives as jobs rather than as an always-on application. Each option shifts some operational responsibility between the provider and the team.

Cost and availability matter too. Keeping a GPU machine ready can reduce the wait before work starts, but it can mean paying while the machine is idle. Requesting capacity only when work arrives can reduce idle time, though the workload may need to wait for a suitable GPU to become available. Teams weigh that tradeoff against how quickly results are needed and how regularly the work arrives.

For KodeFood, AWS Batch is one example of a cloud service that can run GPU work as a submitted job. Other providers offer their own ways to request GPU capacity, from machines a team manages directly to managed platforms and job-based services. The broad idea is the same: use cloud-hosted GPU hardware without owning the physical server.

When comparing options, start with the workload. Does it need a GPU continuously, or only for occasional runs? Does the team want to manage the machine, or use a more managed environment? Which GPU sizes and locations are available, and how does the service charge for them? Those questions make the comparison practical without assuming that one cloud is best for every task.

Cloud GPUs make accelerator hardware easier to access, but they do not remove the need to match the hardware and service to the work. The best fit balances compute needs, availability, software support, cost, and how much of the infrastructure the team wants to operate.

So the choice is not simply “GPU in the cloud.” It is which kind of cloud GPU offering fits the workload and the people who will run it. What would matter most for your application: control, managed tooling, availability, or cost?

---
