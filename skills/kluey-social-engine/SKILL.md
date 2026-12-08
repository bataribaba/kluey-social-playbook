---
name: kluey-social-engine
description: Use for ANY Kluey social media request: a new video, a carousel, a caption, "what should we post", "study this video", "make one like this", a batch of posts for the week, or checking why a post did or didn't work. Routes the work through the Kluey pipeline (study, pick, script, make, QC, post, measure) and loads the right sibling skill for each step.
---

# Kluey social engine

The front door. Read `MINDSET.md` and `STYLE.md` once, then this, then load the skill for the step you are on.

**Read the user's team context first.** Look for a filled-in `TEAM-CONTEXT.md` (or the same details in the project's `CLAUDE.md`): their tools, asset locations, brand details, accounts and export settings. Their context wins on tools, files, assets and posting details. The playbook wins on what makes a video work (hook, story, pacing, facts) unless their context explains why it's changing that. If there's no team context, use the playbook defaults and say which ones you used.

| Step | Skill | Output |
|---|---|---|
| 1. Study | `viral-video-study` | `library/breakdowns/<id>.md` and a row in `library/tracker.csv` |
| 2. Pick | this file, section "Picking" | topic + format + hook options |
| 3. Script | `kluey-storytelling` | `posts/<date>-<slug>/script.md` |
| 4. Make | `kluey-video-pipeline` or `kluey-carousel-pipeline` | the video, or the carousel |
| 5. QC | this file, section "QC gate" | `posts/<date>-<slug>/qc.md` |
| 6. Post | `kluey-posting` | `posts/<date>-<slug>/copy.md` |
| 7. Measure | `kluey-posting`, section "Metrics loop" | tracker row updated after 48 hours |

## How to run it

1. Say back the plan in one message: topic, format, hook, length, what you need. Then go; don't wait for approval on things this playbook already answers.
2. Run independent work in parallel (research facts, find reference videos, draft hooks).
3. Every post lives in its own folder: `posts/YYYY-MM-DD-<slug>/` with `script.md`, `facts.md`, `qc.md`, `copy.md`, and the export.
4. Hand off: the file, the caption in a code block, the facts that are single-source, anything unverified.

## Picking

**Who we talk to:** students in any class. Kluey is a study app, not only an MCAT tool. Rotate audiences on purpose: high school (AP Bio, AP Chem, AP Psych), college intro courses (bio, chem, physics, econ, psych), nursing and pre-health, and test prep (MCAT, SAT, NCLEX). The MCAT videos are our first proven series, not the limit.

**Topic:** pull from real syllabi and exam outlines. Prefer topics that are (a) taught in lots of classes, (b) visual, meaning they move or have parts in space (cell division, action potentials, enzymes, circuits, supply and demand curves, the water cycle), (c) famous for being confusing. Label the class or exam in frame 1 so the right students know it's for them.

**Show the app, not just the topic.** Every few posts, show what Kluey does with a student's own material: upload lecture notes, get chapters, cards, practice, the streak. The 3D explainer earns attention; the app is what we're selling.

**Format:** pick from `library/formats.md`. Default to a format that already won for us. About 80% of posts use proven formats; 20% try something new.

**Hooks:** write 10, pick 1. Test each with the glance test: can a stranger understand the premise in one second, and does it raise a question they want answered?

## QC gate (all of these before anything ships)

- [ ] **Facts:** every science claim in the script is in `facts.md` with a source (textbook chapter, Khan/AAMC outline, review paper). Mark CONFIRMED or SINGLE-SOURCE. A fresh agent re-checks the script against facts.md.
- [ ] **Spelling of terms:** check every on-screen term letter by letter (Telophase, not "Telephase"; kinetochore; cytokinesis). Auto-captions get science words wrong.
- [ ] **Brand:** product name spelled "Kluey" everywhere (auto-captions write "Cluey"). URL is kluey.app.
- [ ] **First frame:** works as a thumbnail with the sound off.
- [ ] **Safe zones:** no text under the right-side buttons or bottom caption area (see `kluey-video-pipeline`).
- [ ] **Sound:** voice level steady, music under the voice, no clipping.
- [ ] **Length and loop:** the last line sets up a rewatch or a click.
- [ ] **Watch it once on a phone**, start to finish, sound on and sound off.

## Never

- Repost another creator's video or clip. Study it, then make our own.
- Use AI-generated "facts" without a source.
- Put a real student's name, score or face in a post without written permission.
