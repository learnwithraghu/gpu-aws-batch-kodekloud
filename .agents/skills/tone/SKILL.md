---
name: tone
description: Author, rewrite, and review course transcripts in transcript/ using the KodeFood teleprompter teaching voice, and keep root syllabus.md synchronized whenever sections, topics, videos, demos, or labs change. Use every time the user asks to create, draft, update, edit, or review any lecture transcript, video script, demo script, lab runbook, or course syllabus/topics.
---

# Audio-First Course Transcript & Teleprompter Guide

Apply this skill **every time** you create or edit a transcript under `transcript/`. Detailed before/after examples and section nuances live in [tone.md](tone.md).

## 1. Audio-First Goal

Transcripts are written to be read aloud by the instructor and later paired with the instructor's audio, brand kit, and Remotion video. The transcript is the spoken script, not a storyboard: do not add timestamps, shot lists, animation notes, or directions for the editor.

- **Primary persona (Sections 001–008):** A calm, clear senior platform engineer guiding a junior engineer through one real production problem — **KodeFood** (processing vendor menu photos into captions and `accepted`/`rejected` catalog decisions on AWS Batch with GPUs).
- **Section 009 variation:** A concise magazine-explainer voice — one clear global through-line (supply chain, power, geopolitics, regulations, economics) that still reconnects to the KodeFood Batch job (`RUNNABLE` in Tokyo, Spot capacity, scale-to-zero).
- **Teaching voice:** Clear and concise, with natural energy. Let the explanation unfold conversationally: give the learner a moment to picture the situation, build the reason for a change, and then introduce the mechanism. Use a small number of useful real-world examples or one memorable metaphor; do not introduce side topics just to add length.
- **Linked series:** Open every spoken script with a brief, natural greeting or continuity phrase (such as *"Welcome back"*, *"Good to have you here"*, *"Let's pick up where we left off"*, *"Let's keep going"*, or *"Great to see you again"*), varying the opener across consecutive videos instead of repeating *"Welcome back"* every time. End with one short question or a brief introduction to the next part, so the videos connect. Keep the handoff within the current video's stated topic and material: do not preview, teach, or name later course topics that have not yet been covered. If the next part is unknown, end on a question that naturally opens the current topic rather than guessing what comes next.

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

1. **Runtime ceiling:** Aim for **4–5 minutes** per spoken video script: roughly **520–600 spoken words**, with **650 words as an absolute maximum** (about five minutes at 130 words per minute). A simpler idea may need fewer words; do not pad a script. Count only spoken words, not title, metadata, or further-reading links.
2. **Breathable paragraph layout:**
   - Use **8–10 short paragraphs**, usually **1–3 sentences** each, with one idea per paragraph.
   - Write complete, natural sentences that are easy to scan and read in one take. Avoid long comma chains, dense clauses, and unexplained abbreviations.
   - Do not add timestamps, phonetic notes, stage directions, or visual cues. Use punctuation and paragraph breaks to support natural pauses.
3. **Dynamic vocal cadence (avoid flat reading):**
   - Let setup and explanation breathe, then use a short contrast line where it adds emphasis:
     - *"One folder in. One result out."*
     - *"If there is no container yet, there is no application failure yet."*
     - *"That is a data-contract problem, not a GPU problem."*
   - Use warm, attentive energy and varied sentence length. Avoid sounding like a checklist, abrupt topic jumps, shouting, hype, repetitive rhetorical questions, and instructions to change vocal tone.
   - Never stack a queue name, job definition, env var, and CLI command into a single spoken breath.

## 4. The 5-Beat `Video` Script Flow

Structure every `Video` transcript around these five beats (without rigid headings in the spoken body):

1. **Varied opener + hook:** Start with a brief, varied greeting or continuity phrase (avoid repeating `"Welcome back"` in consecutive videos) and quickly connect to the prior part or pose a focused "why" question or real operational symptom (*"Good to have you here. Why separate storage logic from GPU processing at all?"*).
2. **Slow Build & Tradeoff:** Walk through the naive path vs. what changes at scale. Explain the reasoning before naming the mechanism.
3. **How It's Done in a Company (Diagnostic Lens + Industry Anchor):**
   - Explain what breaks in production and how engineers isolate the fault layer (data path vs. model path; orchestrator vs. host vs. workload IAM; placement vs. runtime).
   - Include **at most one learner prediction or diagnostic check** per script (*"Let's make one prediction..."*, *"Notice that the application has not started yet."*).
   - In **~50% of scripts** (where backed by a link in `Further reading`), weave in **1 short industry anchor sentence** using the right company/system name for that topic (e.g., **DoorDash** for catalog/menu imagery quality, **Uber / Michelangelo** for separating storage/compute or small retryable tasks, **Netflix** for offline batch scoring, **Airbnb / Bighead** for storage lineage). State it as a natural pattern or public engineering reference — never as an academic citation dump or unverified claim.
4. **Core Mental Model:** Distill the lesson into one crisp operating principle or analogy (e.g., *recipe = job definition, one run = job, line = queue, kitchen = compute environment*).
5. **Short Forward Handoff:** End with one small question or a brief introduction to the next part, without exposing its untaught topic. Prefer a question that reinforces or naturally extends the current video's subject; name a later topic only when the user explicitly asks for a preview or has already introduced it. Keep it natural and specific; avoid formulaic closings such as *"That's it here for..."*.

These are beats, not a checklist of mandatory topics. Include only the ones needed to teach the video's stated idea within the runtime limit.

## 5. Required Markdown Template

### `Video` Transcript Template

```markdown
# Video <NNN> — <Lecture Title>

**Section:** <NNN> — <Section Name>
**Lecture#:** <NNN>
**Sheet title:** <Exact Lecture Name from CSV>
**Type:** Video
**Runtime target:** 4–5 minutes maximum
**Topic code:** <30-char topic code from CSV>

---

<Spoken teleprompter script: starts with a brief, varied greeting or continuity opener (do not repeat "Welcome back" across consecutive videos); usually 8–10 short paragraphs; aims for 520–600 spoken words and stays below 650; ends with a short question or next-part handoff; no timestamps or subheadings in spoken body>

---

## Further reading (not spoken, optional)

Include this section only when relevant links are supplied by the user or already present in the syllabus. Do not inspect the codebase or search for sources just to populate it.
```

## 6. Pre-Finish Checklist

Before saving any transcript:
- [ ] Spoken script opens with a brief, natural greeting or continuity phrase (varied across consecutive videos, not repeating "Welcome back") and aims for **4–5 minutes** (usually 520–600 words, never over 650).
- [ ] Opens with a focused question, tension point, or symptom immediately after the greeting.
- [ ] Contains **no** line-by-line code explanations or CLI command readouts in `Video` scripts.
- [ ] Includes a "how companies really operate / debug this" lens.
- [ ] Builds the idea conversationally, using a small number of relevant real-world examples or metaphors without padding or unrelated topics.
- [ ] Paragraphs are short, easy to scan, and pass a single-take read-aloud check.
- [ ] Ends with a short question or next-part introduction, without formulaic *"That's it here..."* phrasing.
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
