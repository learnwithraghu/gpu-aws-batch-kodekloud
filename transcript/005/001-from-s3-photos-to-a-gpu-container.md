# Video 001 — From S3 Photos to a GPU Container: The Data Science Handoff

**Section:** 005 — Packaging the GPU ML Model for Amazon ECR
**Lecture#:** 001
**Sheet title:** From S3 Photos to a GPU Container: The Data Science Handoff
**Type:** Video
**Runtime target:** ~2.5–3 minutes
**Topic code:** Not provided in source material

---

Our restaurant portal is wired up to Amazon S3 now, and every restaurant's dish photos land neatly under its own vendor folder. That solves storage—so the next question comes right away: how do we actually run automated scoring on AWS Batch?

In a real company, you don't invent the machine learning model from scratch on the platform team. You walk over to the data science team and ask where the model is. They already have one ready: a pretrained vision model called CLIP that compares each dish photo against a sharp, appetizing standard and a dark, blurry one—turning every photo into a one-to-ten quality score, with eight and above approved for the app.

There's just one catch. Data science hands you Python code and a list of libraries, not a runnable batch job. AWS Batch doesn't execute loose scripts off a laptop—it runs self-contained containers pulled from a registry, so the model needs to be containerized first.

Packaging matters even more once a GPU enters the picture. On a GPU host, your Python code, PyTorch, and the CUDA runtime have to match cleanly with the underlying graphics driver. Bundling them inside one container means the exact same environment runs every time a GPU machine wakes up—no manual installs, no missing library surprises.

To keep that container reusable across every restaurant, we separate the image from the inputs. We never hardcode a single vendor folder inside the code. Instead, each job receives the target S3 bucket and vendor prefix through runtime environment variables, scores every image in that folder, and writes a single `scores.json` file right back to S3.

That clean data contract pays off immediately in production. One image handles every vendor, every retry reads the exact same S3 folder, and if a score looks off, you can inspect the exact photos and output file sitting side by side.

One folder in. One scored result out. Next, let's open the scoring script and tour the few small blocks that turn uploaded S3 photos into approved and rejected dish scores.

---

## Further reading (not spoken)

- [04 — Package the GPU ML model for Amazon ECR](../../04-clip-scorer-ecr/README.md) — container overview, runtime environment contract, and ECR workflow
- [Section 05 topics plan](../../04-clip-scorer-ecr/TOPICS.md) — Section 05 lecture and demo breakdown
