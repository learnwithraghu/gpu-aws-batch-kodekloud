# Video 003 — Building a GPU Image and Pushing It to Amazon ECR

**Section:** 005 — Packaging the GPU ML Model for Amazon ECR
**Lecture#:** 003
**Sheet title:** Building a GPU Image and Pushing It to Amazon ECR
**Type:** Video
**Runtime target:** ~3–3.5 minutes
**Topic code:** Not provided in source material

---

You just saw how small the scoring script actually is—around a hundred lines of Python. Now we need to package that script into a GPU container image and store it somewhere AWS Batch can pull it reliably: Amazon Elastic Container Registry, or ECR.

Picture the container as three clean layers stacked together. At the bottom sits an official PyTorch and CUDA runtime base image that knows how to talk to an NVIDIA GPU. In the middle sit our Python libraries and the CLIP model weights. On top sits our small scoring script, set as the default command when the container starts.

That middle layer—the model weights—hides an important production choice. You could leave the weights out of the image and download half a gigabyte from the internet every time a job starts. On Spot GPU instances, that's a trap: you burn paid GPU seconds waiting on downloads, and one external network blip fails your batch. Baking the weights into the image at build time means every GPU job loads the model straight from local container disk in about a second.

There's a real tradeoff to pre-baking CUDA, PyTorch, and model weights into one image: the finished container is roughly seven gigabytes. Building and pushing it from a laptop takes several minutes—which is why teams build once and push to ECR ahead of time, rather than rebuilding for every run.

One classic snag catches engineers here right away. Many developer laptops today run ARM chips, like Apple Silicon, while our cloud GPU machines run standard x86 hardware. If you build locally without targeting the x86 Linux platform, the push succeeds—and then the job crashes immediately on startup with a format error.

Once built for the right architecture, we push the image to a private ECR repository in the same Tokyo region as our S3 bucket and Batch environment. Keeping the registry private protects your model code, and keeping it in the same region keeps image pulls fast. Better still, the host role we verified back in Section Three already allows Batch compute instances to pull from private ECR—no extra registry keys required.

Build once locally. Pull anywhere in Batch. Next, let's walk through the Dockerfile and the build-and-push flow, then open Amazon ECR in Tokyo to verify the pre-pushed image waiting for us.

---

## Further reading (not spoken)

- [04 — Package the GPU ML model for Amazon ECR](../../04-clip-scorer-ecr/README.md) — Dockerfile, build/push commands, and ECR verification
- [Section 05 topics plan](../../04-clip-scorer-ecr/TOPICS.md) — Section 05 lecture and demo breakdown
