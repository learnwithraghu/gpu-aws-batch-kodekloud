# KodeFood on AWS Batch

Five code stages. Full course syllabus (all sections, videos, demos, and labs): [syllabus.md](syllabus.md). Stage-by-stage architecture diagrams (`draw.io`): [`diagrams/`](diagrams/README.md).

**[01 — The Real-World GPU Problem](01-restaurant-portal/)** introduces the course through KodeFood's restaurant back office and the growing vendor-image review workload. The section's videos trace the path from manual review to GPU-backed batch processing; its portal demo and lab let learners stage and submit dish photos locally.

**[02 — AWS Batch](02-aws-batch/)** is the console path that replaces that wait: a compute environment, a job queue, a job definition, one job, then the same three pieces again for a GPU on Spot. Each step is a folder with a click-by-click guide.

**[03 — Upload portal photos to S3](03-s3-upload/)** links the portal to Amazon S3: `03a` creates the private S3 bucket in Tokyo, and `03b` runs the same restaurant portal from `01` with S3 upload wired in so photos land under `uploads/<vendor-id>/` in S3.

**[04 — Package the GPU ML model for Amazon ECR](04-clip-scorer-ecr/)** packages the Data Science team's GPU-powered CLIP scorer (`openai/clip-vit-base-patch16`) into a minimal `linux/amd64` CUDA + PyTorch container image with pre-baked weights and verifies it in Amazon ECR (`ap-northeast-1`).

**[05 — Run the GPU ML scorer on AWS Batch](05-aws-batch-gpu/)** sets up the dedicated AWS Batch Spot GPU stack and job definition (`05a`), runs a manual GPU job with CloudWatch log inspection, and connects the lightweight restaurant portal (`05b`) to submit jobs asynchronously and display `scores.json` results from S3.

Sample dish photos are in [`images/`](images/).

Live resource names for this AWS account stay in [`docs/aws-batch-setup.md`](docs/aws-batch-setup.md). The console walkthrough creates a separate `kodefood-*` stack and does not change `gpu-teaching-*`.

Agent instructions are in [`AGENTS.md`](AGENTS.md). The transcript skill is in [`.agents/skills/tone/`](.agents/skills/tone/). Both are editor-neutral.
