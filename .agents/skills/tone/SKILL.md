---
name: tone
description: Author, rewrite, and review course transcripts in transcript/ using the KodeFood teleprompter teaching voice, and keep root syllabus.md synchronized whenever sections, topics, videos, demos, or labs change. Use every time the user asks to create, draft, update, edit, or review any lecture transcript, video script, demo script, lab runbook, or course syllabus/topics.
---

# Audio-First Course Transcript & Teleprompter Guide

Apply this skill **every time** you create or edit a transcript under `transcript/`. Detailed before/after examples and section nuances live in [tone.md](tone.md).

## 1. Audio-First Goal

Transcripts are written to be read aloud by the instructor and later paired with the instructor's audio, brand kit, and Remotion video. The transcript stays 100% pure spoken text, not a storyboard: do not add timestamps, shot lists, animation notes, bracketed visual cues, or directions for the editor.

- **Remotion-ready spoken design:** Because the recorded audio and transcript drive Remotion scene generation later, bake visual structure directly into the spoken prose:
  - **One visual beat per paragraph:** Keep each paragraph focused on one drawable concept, component, or contrast so paragraphs map cleanly 1-to-1 to Remotion scenes (`<Sequence>`). Never pack two separate numbered items or architecture blocks into one paragraph.
  - **Drawable spoken anchors:** Use concrete, visualizable hooks in speech — explicit state sequences (`SUBMITTED` → `PENDING` → `RUNNABLE`), numeric curves (`from zero up to handle the burst, then back down to zero`), version progressions (`revision one` → `revision two`), index grids (`zero, one, two, up to ninety-nine`), and side-by-side contrasts (`ten minutes in RUNNABLE` vs. `two seconds in RUNNING`).
  - **Clean spatial/spectrum ordering:** Walk comparisons, pipelines, and tradeoffs in logical left-to-right order (for example, least control to most control: Fargate → ECS Managed Instances → EC2, then EKS) rather than zig-zagging.

- **Primary persona (Sections 001–008):** A calm, clear senior platform engineer guiding a junior engineer through one real production problem — **KodeFood** (processing vendor menu photos into captions and `accepted`/`rejected` catalog decisions on AWS Batch with GPUs).
- **Section 009 variation:** A concise magazine-explainer voice — one clear global through-line (supply chain, power, geopolitics, regulations, economics) that still reconnects to the KodeFood Batch job (`RUNNABLE` in Tokyo, Spot capacity, scale-to-zero).
- **Teaching voice (Anthropic & Databricks training style):** Speak like a calm, sharp senior engineer walking a capable teammate through architecture — zero hype, zero fluff, zero textbook stiffness. Use natural spoken contractions (`you'll`, `don't`, `that's`, `it's`, `doesn't`, `you're`, `won't`) so every line reads smoothly aloud on a teleprompter. Show, don't announce: skip meta-labels like *"Here is the core mental model to hold onto"*, *"Let's run a quick diagnostic check"*, *"Think about what changes operationally"*, or *"To lock in the architecture."* Anchor abstractions in concrete KodeFood situations rather than generic filler.
- **Linked series:** Open every spoken script with a brief, natural greeting or continuity phrase (varying the opener across consecutive videos instead of repeating *"Welcome back"*). Vary closings too — use either a crisp forward bridge (especially before a `[Demo]` or the next concept) or an occasional genuine thought question, rather than forcing a quiz question onto every video. Keep every handoff within the current video's stated topic and material: do not preview, teach, or name later course topics that have not yet been covered. If the next part is unknown, end on a plain takeaway or question grounded in the current topic.

## 2. Strict Boundary by Lecture Type

**Videos teach the thinking. Demos show the doing. Labs let the learner do it themselves.**

| Type | Purpose | Rules |
|------|---------|-------|
| `Video` | Concept, *why*, architecture, company reality, tradeoffs, diagnostic mental model | **No line-by-line code explanation.** **No CLI command narration.** Minimize raw identifiers, env vars, and long resource names in spoken lines — say *"the job script"*, *"the input prefix"*, *"the output CSV"*, *"the job role"* unless the exact token is the lesson itself (`RUNNABLE`, `descriptions.csv`, `12288` vs `16384` MiB). |
| `Demo` | Instructor console/code walkthrough | Include `## Teaching goal`, `## Before you record`, `## Demo script (spoken flow)`, `## What not to do in this demo`, and `## Checkpoint for students`. |
| `Lab` | Learner hands-on runbook | Include `## Lab goal`, `## Prerequisites`, `## Steps`, `## Deliverable`, `## Cleanup`, and `## Common issues`. |

## 2.1 Transcript Source Boundary

For transcript-writing requests, use the user's prompt and `syllabus.md` for the section topic, titles, order, and supplied course context. Do not inspect application code, READMEs, infrastructure guides, diagrams, environment files, or repository history, and do not search the web to fill in the script. Avoid implementation details or claims that are not in the prompt or syllabus. Do not use later syllabus entries as permission to introduce future material early; teach only what belongs to the requested video and what has been discussed so far. If essential context is missing, keep the wording general or ask the user.

## 2.2 Section Pacing, Titles & Theory/Demo Interleaving

- **Problem-first sequencing & approachable titles:** Introduce new services by starting from familiar tools or the learner's real operational problem before naming the new mechanism (e.g., *"Why Not Just Run Jobs on EC2, Lambda, or ECS?"* → *"What Is AWS Batch, Really?"*). Prefer clear, curiosity-driven titles over textbook headings or acronym-heavy lists.
- **Interleave theory with demos ("learn → see"):** Never bunch all `[Demo]` or `[Lab]` items at the end of a section. Place each conceptual video right before the demo that brings it to life so learners reinforce every mental model by seeing it in action.
- **Theory-only transcripts by default:** When the user supplies a mixed outline containing theory topics alongside `[Demo]` or `[Lab]` items for context, write transcripts only for the theory videos unless demo/lab scripts are explicitly requested.

## 3. Audio & Teleprompter Rules

1. **Topic-sized runtime (2–5 minutes):** Pick the length that fits the topic rather than forcing every video into the same box (**~260–620 spoken words** at ~130 words per minute, with **650 words as an absolute maximum**):
   - Focused single-concept or two-pattern topic: **2–3 minutes (~260–390 spoken words)**, roughly **5–8 short paragraphs**.
   - Multi-option comparison, architecture walkthrough, or detailed component breakdown: **3–4.5 minutes (~390–580 spoken words)**, roughly **7–10 short paragraphs**.
   - Never pad a 2.5-minute idea just to stretch runtime, and never compress a dense 4-minute comparison so tightly that it feels rushed. Count only spoken words, not title, metadata, or further-reading links.
2. **Breathable paragraph layout:**
   - Use **5–10 short paragraphs** matching the topic's length, usually **1–3 sentences** each, with one idea (and one visual beat) per paragraph.
   - Write complete, natural sentences with everyday contractions that are easy to scan and read in one take. Avoid long comma chains, dense clauses, and unexplained abbreviations.
   - Do not add timestamps, phonetic notes, stage directions, or visual cues. Use punctuation and paragraph breaks to support natural pauses.
3. **Dynamic vocal cadence (avoid flat reading):**
   - Let setup and explanation breathe, then use a short contrast line where it adds emphasis:
     - *"One folder in. One result out."*
     - *"If there is no container yet, there is no application failure yet."*
     - *"That is a data-contract problem, not a GPU problem."*
   - Use warm, attentive energy and varied sentence length. Avoid sounding like a checklist, abrupt topic jumps, shouting, hype, repetitive rhetorical questions, and instructions to change vocal tone.
   - Never stack a queue name, job definition, env var, and CLI command into a single spoken breath.

## 4. Flexible `Video` Lesson Arc & Anti-Repetition

Shape each `Video` transcript around four flexible parts (without rigid headings or meta-labels in the spoken body):

1. **Fast Hook (~15s):** Brief varied opener plus an immediate engineering question, symptom, or tradeoff.
2. **Layered Mechanism:** Walk logically from the problem or tradeoff to how the mechanism works and what it changes operationally.
3. **Production Reality (Woven In, Not Bolted On):** Embed one concrete failure mode, debugging distinction, or design tradeoff organically in prose. Do **not** append a standalone self-answered quiz block (*"Let's run a quick diagnostic check..."*) to every video; reserve an explicit learner check-in for **at most 0–1 video per section**, and only when a diagnostic fork is genuinely the climax of the lesson. In **~50% of scripts** (where backed by a link in `Further reading`), weave in **1 short industry anchor sentence** using the right company/system name for that topic (e.g., **DoorDash**, **Uber / Michelangelo**, **Netflix**, **Airbnb / Bighead**). State it naturally — never as an academic citation dump or unverified claim.
4. **Crisp Landing & Handoff:** State the core takeaway plainly (without meta-announcing *"Here is the mental model..."*) and bridge naturally to the next video or demo, or close on a grounded question. Never spoil untaught future topics.

### Anti-Repetition Guardrails (Section-Level Variety)

- Across consecutive videos in a section, vary the **opening move**, the **teaching structure** (for example: *service comparison*, *problem-to-mechanism*, *architecture walkthrough*, *decision matrix*, *component anatomy*, *lifecycle trace*, *pattern pairing*), and the **closing cadence**.
- Avoid stamping every script with the same paragraph-6 scenario formula. Even when weaving in concrete examples, vary where and how they appear.
- Do **not** repeat canned phrases across a section:
  - *"Let's run a quick diagnostic check"* / *"Let's test this with one diagnostic check"* / *"Let's apply this lifecycle in one quick diagnostic check"*
  - *"Let's make one quick prediction"*
  - *"Here is the core mental model to hold onto"* / *"Keep one practical mental model in mind"* / *"Keep this clean mental model in mind"* / *"Hold onto one clear mental model"*
  - *"Think about what changes operationally"* / *"To lock in the architecture"*
  - *"In real companies..."*
  - *"That's it here..."*

## 5. Required Markdown Template

### `Video` Transcript Template

```markdown
# Video <NNN> — <Lecture Title>

**Section:** <NNN> — <Section Name>
**Lecture#:** <NNN>
**Sheet title:** <Exact Lecture Name from CSV>
**Type:** Video
**Runtime target:** <2–5 minutes based on topic (e.g., ~2.5–3 minutes or ~3.5–4 minutes)>
**Topic code:** <30-char topic code from CSV>

---

<Spoken teleprompter script: brief varied opener; natural contractions and practitioner-to-practitioner clarity; 5–10 short paragraphs sized to the topic (~260–620 spoken words, max 650), one visual beat per paragraph; no canned diagnostic-check or mental-model meta-labels; ends with a crisp forward bridge or occasional grounded question; no timestamps or subheadings in spoken body>

---

## Further reading (not spoken, optional)

Include this section only when relevant links are supplied by the user or already present in the syllabus. Do not inspect the codebase or search for sources just to populate it.
```

## 6. Pre-Finish Checklist

Before saving any transcript:
- [ ] Length matches the topic's complexity within **2–5 minutes** (~260–620 spoken words, never over 650) — no padding and no rushing.
- [ ] Opens with a brief, varied greeting or continuity phrase plus an immediate problem, symptom, or question.
- [ ] Reads like Anthropic/Databricks technical training: direct, peer-level, natural spoken contractions, zero hype, zero textbook stiffness.
- [ ] Contains **no** line-by-line code explanations or CLI command readouts in `Video` scripts.
- [ ] Weaves concrete production reality (tradeoffs, failure modes, debugging boundaries) organically into the explanation — **no** repeated standalone diagnostic-check quiz blocks or labeled *"mental model"* recaps.
- [ ] Varies opening move, teaching structure, and closing cadence across consecutive videos in the same section.
- [ ] Paragraphs are short (5–10 total, 1–3 sentences each), easy to scan, and pass a single-take read-aloud check.
- [ ] Each paragraph maps cleanly to one Remotion visual beat with concrete, drawable spoken anchors and clean left-to-right ordering — without adding timestamps or visual-direction markup.
- [ ] Ends with a natural forward bridge or grounded question, without formulaic *"That's it here..."* phrasing.
- [ ] Handoff and examples stay within the requested video's scope; they do not preview or introduce untaught future topics.
- [ ] Contains no timestamps, stage directions, or video-editing cues.
- [ ] Include `## Further reading (not spoken)` only when the user or syllabus supplies relevant links; do not research additional sources for a transcript.
- [ ] Section order follows a problem-first ramp with approachable titles and interleaves theory videos with demos rather than bunching all demos together.
- [ ] If any section/lecture title was changed or any video, demo, lab, topic, or section was added, removed, or reordered, `syllabus.md` (and the section's `TOPICS.md` if present) is updated to match.

## 7. Separate Transcript Files

Save each video in its own Markdown file under `transcript/<section-number>/`, using a stable lecture-numbered name such as `001-short-title.md`. When demos or labs are interleaved in `syllabus.md`, use each theory video's exact lecture number from `syllabus.md` (for example `001`, `002`, `008`, `010`, `012`) as both its filename prefix and its `# Video <NNN>` / `**Lecture#:**` metadata. Keep only one video's spoken script in each file. Do not create placeholder transcripts before the user provides the videos and their source material.

## 8. Keeping `syllabus.md` in Sync

Root [`syllabus.md`](../../../syllabus.md) is the single source of truth for all course sections, videos, demos, and labs.

Whenever you add, remove, reorder, or rename any section, video, demo, lab, or topic (or edit a section's `TOPICS.md` or `transcript/`), update `syllabus.md` in the same change:
1. Update the affected section table (lecture number, type, title, focus, and links).
2. Update the top **Summary** table counts (`Videos`, `Demos`, `Labs`, `Total`, and the overall **Total** row).
3. Keep `syllabus.md` and each section's `TOPICS.md` titles aligned verbatim.
