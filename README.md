# KodeFood on AWS Batch

Six parts. Full course syllabus (all sections, videos, demos, and labs): [syllabus.md](syllabus.md). Stage-by-stage architecture diagrams (`draw.io`): [`diagrams/`](diagrams/README.md).

**[01 — Restaurant portal](01-restaurant-portal/)** is the back office a restaurant uses today. Staff upload a dish photo, type the name of that photo, and choose **Update our menu**. The page tells them someone from the menu team will review it and update the menu within 24 hours. It runs in Docker — see its README for cleanup, build, and run commands.

**[02 — AWS Batch](02-aws-batch/)** is the console path that replaces that wait: a compute environment, a job queue, a job definition, one job, then the same three pieces again for a GPU on Spot. Each step is a folder with a click-by-click guide.

**[03 — Upload portal photos to S3](03-s3-upload/)** links the portal to Amazon S3: `03a` creates the private S3 bucket in Tokyo, and `03b` runs the same restaurant portal from `01` with S3 upload wired in so photos land under `uploads/<vendor-id>/` in S3.

**[04 — ML menu satisfaction scorer](04-menu-scorer/)** builds a minimal CPU scoring script (and `04b` integrated portal) that reads dish photos from S3, scores them from 1.0 to 10.0 (`>= 8.0` approved for the app, `< 8.0` rejected), and reflects approved photos within 3 hours.

**[05 — Why GPU (CLIP scorer on CPU)](05-why-gpu-clip-scorer/)** swaps in a real Vision Transformer (`openai/clip-vit-base-patch16`) running synchronously on CPU inside the portal—making the CPU latency, web-server blocking, and need for GPU + AWS Batch immediately visible.

**[06 — CLIP scorer on AWS Batch GPU](06-clip-scorer-aws-batch/)** moves CLIP scoring out of the portal into a GPU container image on Amazon ECR (`06a`), sets up dedicated AWS Batch Spot GPU resources (`06b`), and updates the restaurant portal (`06c`) to submit jobs asynchronously and display scores from S3.

Sample dish photos are in [`images/`](images/).

Live resource names for this AWS account stay in [`docs/aws-batch-setup.md`](docs/aws-batch-setup.md). The console walkthrough creates a separate `kodefood-*` stack and does not change `gpu-teaching-*`.

Agent instructions are in [`AGENTS.md`](AGENTS.md). The transcript skill is in [`.agents/skills/tone/`](.agents/skills/tone/). Both are editor-neutral.
