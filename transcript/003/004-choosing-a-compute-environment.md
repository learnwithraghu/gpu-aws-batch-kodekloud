# Video 004 — Where Your Jobs Actually Run: Choosing a Compute Environment

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 004
**Sheet title:** Where Your Jobs Actually Run: Choosing a Compute Environment
**Type:** Video
**Runtime target:** ~3–3.5 minutes
**Topic code:** Not provided in source material

---

Every Batch job eventually lands on real compute underneath, which is why AWS gives you four compute environment backends: Fargate, ECS Managed Instances, EC2, and EKS.

The job queue and submission workflow stay identical across all four. What changes is the tradeoff between infrastructure control and how much host maintenance your team wants to own.

AWS Fargate is the hands-off serverless option. You don't pick instance types, patch operating systems, or pack jobs onto virtual machines. You just specify CPU and memory, and AWS provisions isolated container capacity on demand. For a lightweight nightly CPU report run by a team that doesn't want to manage servers, Fargate removes host overhead completely. Its limit is flexibility: it's CPU-only, with fixed resource shapes and no GPU or deep host customization.

Next along the spectrum sits ECS Managed Instances. Your jobs run on EC2 infrastructure orchestrated through ECS, giving you broader instance and hardware flexibility than pure Fargate, while AWS takes over much of the provisioning, lifecycle, and host maintenance teams normally handle themselves.

At the full-control end sits an EC2-backed compute environment. Here Batch manages virtual machines inside your account, scaling them up when work queues and shutting them down when idle. You control instance families, On-Demand or Spot purchasing, host configuration, and specialized hardware like GPUs. The tradeoff is owning instance sizing, capacity availability, and how jobs fit onto machines.

Amazon EKS is the fourth path. Instead of launching separate EC2 instances or Fargate tasks, Batch schedules jobs as pods onto a Kubernetes cluster you already operate. Teams standardized on Kubernetes for networking, security policy, and monitoring gain Batch queuing without inventing a second compute stack. Because Kubernetes carries real operational weight, though, teams rarely adopt EKS just to run Batch.

Picking between the four usually comes down to two practical questions: what hardware and host customization does the workload actually need, and what platform does your team already maintain? That's why KodeFood starts on an EC2-backed compute environment even while running CPU jobs today—it keeps the door open for specialized instance types and accelerators later without changing a single line in how jobs are submitted or queued.

All four engines sit behind the exact same Batch interface: Fargate for serverless CPU, ECS Managed Instances for AWS-managed EC2 flexibility, EC2 for full hardware control, and EKS when Kubernetes is already home.

With the architecture settled, let's build the foundation in the console—starting by checking the account setup, creating our CPU compute environment, and wiring up the job queue so we're ready to submit real jobs.

---
