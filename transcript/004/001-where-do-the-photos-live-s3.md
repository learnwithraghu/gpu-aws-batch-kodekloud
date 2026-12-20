# Video 001 — Where Do the Photos Live? Adding S3 as the Intermediate Layer

**Section:** 004 — Uploading Restaurant Portal Photos to Amazon S3
**Lecture#:** 001
**Sheet title:** Where Do the Photos Live? Adding S3 as the Intermediate Layer
**Type:** Video
**Runtime target:** ~2.5–3 minutes
**Topic code:** Not provided in source material

---

So here's where things stand. We have the KodeFood restaurant portal running on EC2, and we just stood up our AWS Batch compute layer. Pause for a second and ask the obvious question: when a restaurant uploads twenty dish photos, where do those images actually live between the portal and Batch?

It's tempting to skip storage altogether and push photos straight into a Batch job. That breaks down right away. Submitting a job sends a small JSON request with metadata and pointers, not megabytes of binary image files. And with scale-to-zero, there isn't even a running worker waiting to catch an upload while the job sits in `RUNNABLE`.

Leaving photos on the portal EC2 instance's local disk doesn't solve it either. When Batch finally launches a container, it runs on a separate, short-lived host that can't read your web server's disk. One Spot interruption, one retry, or a fan-out across parallel jobs, and local disk falls apart.

What we need is a durable intermediate layer sitting cleanly between the portal and compute. That's Amazon S3. Each submission lands in a private bucket grouped under the restaurant's vendor ID—each vendor's batch isolated under its own prefix, ready for any future worker to read whenever capacity spins up.

This also lets two teams move in parallel. While our data science team focuses on building the image-scoring model, we don't have to sit and wait. We can work with our frontend engineer right now to add a vendor ID field and send uploads to S3—while keeping the restaurant experience completely unchanged, with the same twenty-four-hour review confirmation.

On the security side, nothing gets exposed. The bucket stays private with all public access blocked, and we run the updated portal on the same EC2 instance using an attached IAM role—no static AWS keys pasted onto the server.

One folder in. Ready whenever compute wakes up. Next, let's create that S3 bucket, run the updated portal on EC2, upload a few dish photos, and confirm they land right where we expect.

---

## Further reading (not spoken)

- [03 — Upload portal photos to S3](../../03-s3-upload/README.md) — overview of the S3 upload stage
- [03a — Create the S3 bucket](../../03-s3-upload/03a-create-s3-bucket/GUIDE.md) — console guide for creating the private bucket in Tokyo
- [03b — Restaurant portal (S3 upload)](../../03-s3-upload/03b-restaurant-portal-s3/README.md) — running the S3-wired portal on EC2 and verifying uploads
