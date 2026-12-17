# Video 004 — Where Your Jobs Actually Run: Choosing a Compute Environment

**Section:** 003 — AWS Batch Foundations & CPU Pipeline
**Lecture#:** 004
**Sheet title:** Where Your Jobs Actually Run: Choosing a Compute Environment
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** Not provided in source material

---

Let's dig into that fourth piece. Every AWS Batch job eventually needs real compute underneath it, so why does Batch give you four different compute environment options: Fargate, EC2, ECS Managed Instances, and EKS?

Because teams differ in how much infrastructure control they need versus how much operational maintenance they want to own. The job queue and submission workflow stay the same across all four, while the compute environment determines what runs underneath and who manages the hosts.

Start with AWS Fargate, the serverless container option. With Fargate, you never pick instance types, patch host operating systems, or worry about packing jobs onto virtual machines. You specify the CPU and memory each job needs, and AWS provisions isolated container capacity on demand. The tradeoff is that Fargate is CPU-only with fixed resource combinations and no GPU or deep host customization.

At the other end is an EC2-backed compute environment. Here AWS Batch manages virtual machines inside your account, scaling them up when the queue grows and shutting them down when idle. You gain control over instance families, On-Demand or Spot purchasing, host configuration, and specialized hardware including GPUs. The tradeoff is that you must think about instance sizing, capacity availability, and how jobs fit onto machines.

Between those two sits ECS Managed Instances. This option bridges serverless Fargate and traditional EC2 compute environments. Your jobs still run on EC2 infrastructure orchestrated through ECS, giving you broader hardware and instance flexibility than pure Fargate, while AWS takes over much of the underlying instance provisioning, lifecycle, and host maintenance that teams normally manage themselves.

The fourth option is Amazon EKS. Instead of asking Batch to provision separate EC2 instances or Fargate tasks, Batch schedules jobs as pods onto an existing Kubernetes cluster you operate. Organizations already standardized on Kubernetes for networking, security policies, and monitoring love this because they gain Batch queuing without inventing a parallel compute stack. The downside is Kubernetes complexity, so teams rarely adopt EKS solely for Batch.

In real companies, choosing among these four comes down to two practical questions. First, what hardware and customization does the workload actually demand? Second, what platform and operational skills does the team already maintain?

Let's apply those questions in one quick diagnostic check. Consider two workloads: a lightweight nightly CPU report for a team that refuses to manage servers, and KodeFood's pipeline starting on CPU today with specialized compute and accelerators planned ahead. Which compute environment fits each team best? For the hands-off nightly CPU job, Fargate removes host management completely, while for KodeFood, starting with an EC2-backed compute environment keeps the architecture ready for specialized instance types later without changing how jobs are submitted or queued.

Keep the unifying mental model clear. All four compute environments sit behind the exact same Batch queue and job interface; only the execution engine underneath changes: Fargate for hands-off serverless CPU, EC2 for full hardware control, ECS Managed Instances for AWS-managed EC2 flexibility, and EKS when Kubernetes is already home.

Now that the architecture is clear, let's put the foundation in place—starting with verifying the account setup, building our CPU compute environment, and wiring up a job queue.

---
