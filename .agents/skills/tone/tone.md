# Audio-First Reference & Examples for `tone` Skill (`tone.md`)

This reference accompanies [`SKILL.md`](SKILL.md) with concrete patterns and before/after examples drawn from the repository's `transcript/` directory.

---

## 1. Spoken Phrasing Shifts (Formulaic / Textbook vs. Anthropic–Databricks Voice)

| Avoid (Documentation / Formulaic / Meta-Labeled) | Prefer (Peer-Level / Contractions / Natural Flow) |
|---|---|
| *"Submit to `gpu-teaching-gpu-smoke-queue-spot` using `gpu-teaching-caption-job` with overrides `IMAGE_PREFIX` and `python /app/describe_items.py`."* | *"Now we tell Batch which vendor folder to process, and Batch figures out where that job should run."* |
| *"Let's run a quick diagnostic check. Suppose a job stays stuck in runnable for ten minutes while another fails in two seconds. Which one..."* | *"Notice how differently those two failures read. A job stuck in `RUNNABLE` for ten minutes hasn't started a container yet, so you check capacity. A job that hits `RUNNING` and fails two seconds later actually ran your code—so you go straight to its logs."* |
| *"Here is the core mental model to hold onto. AWS Batch is a managed scheduler..."* | *"Work shows up, capacity spins up. The queue clears, capacity goes away."* |
| *"It does not give you native queues, and it is not built for long runs."* | *"It doesn't give you native queues, and it's not built for twenty-minute jobs."* |
| *"Think about what changes operationally when a team adopts that model."* | *"Once you adopt that split, the web portal only submits work—it never worries about where that work runs."* |
| *"That's it here for IAM roles. In the next video we will cover networking."* | *"Keep host permissions and job permissions separate, and IAM failures get much faster to isolate. Next, we'll look at how networking connects these pieces."* |

---

## 1.1 Section-Level Structural Variety

Consecutive videos shouldn't read like clones stamped from one outline. Vary length (2–5 minutes by topic complexity), structure, and closing move across a section:

| Pattern | Good For | Example Closing Move |
|---|---|---|
| **Service-fit contrast** | "Why not X, Y, or Z?" | Surface the gap and point to the service built for it |
| **Problem → Mechanism → Strategy** | Introducing a new service or approach | Crisp principle + bridge to how it works inside |
| **Layered walkthrough + analogy** | Multi-part architecture | Natural synthesis analogy + decision teaser |
| **Decision-matrix comparison** | Choosing among 3–4 backends/options | Direct bridge into hands-on setup demos |
| **Component anatomy** | Deep dive on a config/contract object | Direct bridge to creating it in the console |
| **State-by-state lifecycle trace** | Scheduling, queues, runtime debugging | Direct bridge to watching states live |
| **Two-pattern pairing** | Fan-out/fan-in, complementary primitives | Grounded design question wrapping up the section |

---

## 1.2 Remotion Visual Hook Mapping

Pure spoken prose still gives Remotion rich scene ideas when you choose concrete, drawable anchors and keep one beat per paragraph:

| Spoken Anchor Pattern | Natural Remotion Scene |
|---|---|
| *"scales up from zero to clear the burst, then drops right back down to zero"* | Animated scale-to-zero area chart |
| *"creates revision two instead of overwriting revision one"* | Immutable version card stack with rollback arrow |
| *"index zero, one, two, all the way up to ninety-nine"* | Fan-out index grid with isolated retry badge |
| *"Fargate → ECS Managed Instances → EC2, then EKS"* | Left-to-right control vs. ops-overhead spectrum |
| *"stuck in `RUNNABLE` for ten minutes vs. fails in `RUNNING` after two seconds"* | Split-screen placement vs. container-log diagnostic |

---

## 2. Industry Anchor Mapping (Use in ~50% of Video Scripts)

Only name a company when the concept matches the linked `Further reading` source, and never overstate what the public source proves:

- **Product & catalog quality (Sections 001, 004):** **DoorDash** — menu and storefront imagery as product quality and conversion trust, turning messy vendor uploads into structured catalog signals.
- **Scaling & ML platform boundaries (Sections 001, 003, 004, 008):** **Uber (Michelangelo)** — when human review turns into a systems design problem; separating data movement from expensive model compute; keeping units of work small and restartable.
- **Offline batch inference vs. real-time (Sections 002, 003, 008):** **Netflix** — running heavy model scoring in a dedicated offline batch step so the customer-facing product reads prepared output quickly.
- **Storage contracts & lineage (Section 005):** **Airbnb (Bighead)** — separating input/output storage concerns cleanly so permissions, lineage, and debugging remain easy to reason about.
- **Hosted API vs. self-hosted tradeoff (Section 002):** **OpenAI-style vision APIs vs. self-hosted BLIP** — renting intelligence per request vs. operating a repeatable batch container with predictable data boundaries.

---

## 3. Canonical Examples from This Repo

### Example A — Crisp ~2.5–3 Min Flow, No Quiz Boilerplate (`003/002` style)

```markdown
When EC2 leaves you building your own scheduler, Lambda hits strict time caps, and ECS centers on always-on services, what is AWS Batch, really?

Start with the shape of the work. KodeFood's restaurant portal waits for vendor requests all day, so it has to stay awake and responsive. Scoring a batch of menu photos is different—it's finite work with a clear start, a bounded input folder, a scored result, and a clean finish.

Without a batch scheduler, teams usually end up in one of two traps. Either they leave worker servers running twenty-four hours a day and pay for idle capacity every quiet afternoon, or they maintain brittle scripts that spin machines up, track retries, and tear everything down after every run.

AWS Batch removes that glue. It's a managed service that schedules and runs containerized jobs across AWS compute capacity. You package your code once and submit jobs as menus arrive. Batch provisions machines, matches each job to the CPU and memory it needs, retries transient failures, and shrinks capacity back down when the queue empties.

Picture twenty restaurants uploading new menus during a lunch rush, followed by six quiet hours. Capacity scales up to clear the backlog, then winds back down toward zero once those jobs finish. Work arrives, capacity appears. Work finishes, capacity goes away.

That's also why we build this first version on fast, inexpensive CPU workers instead of jumping straight to specialized hardware. You want container packaging, queues, permissions, and logs working predictably on cheap compute before scaling up the machinery underneath.

Next, let's look inside AWS Batch to see the four building blocks that carry a job from submission to execution.
```

### Example B — Operational State & Fault Boundary (No Meta-Labels)

```markdown
`RUNNABLE` sounds encouraging, which is why it trips so many engineers up.

It means your job is ready in theory, but Batch still doesn't have anywhere to place it. No container has started yet—so your application code hasn't run, and application logs don't exist.

That distinction saves a lot of wasted debugging. When a job sits in `RUNNABLE`, ask placement questions: is capacity actually available, does the account have quota for that instance type, or did the job request more memory than the host provides?

The moment a job reaches `RUNNING` and fails two seconds later, the picture flips. Your container actually launched, so that's when you go straight to its logs.
```

### Example C — Section 009 Global Context Connected Back to KodeFood (`009/000`)

```markdown
Let's zoom out for a moment. Batch, ECS, EKS, and SageMaker all depend on the same thing: an available accelerator. When the KodeFood job stays `RUNNABLE` in Tokyo, a small application is running into a global infrastructure constraint.
...
KodeFood shows the practical response. It uses finite inference jobs, prefers Spot capacity, and scales toward zero. Captioning vendor dishes doesn't need a supercluster—it needs a short burst of reliable GPU time, followed by no GPU bill at all.

Treat accelerator capacity as a dependency, not an assumption.
```
