---
name: viral-video-study
description: Use when someone shares a TikTok, Reel, Short or YouTube link (or an mp4) and asks why it went viral, how it was made, edited, paced or captioned, wants "a video like this", or asks to download and study a batch of winning videos (by hashtag, account, or search). Downloads, cut-detects, transcribes, builds contact sheets, then writes a breakdown into the Kluey format library.
---

# Viral video study

We get better by studying what already works. This skill turns any video into evidence (frames, cuts, transcript, audio) and then into a written breakdown the whole team can reuse.

## 1. Collect winners

Download in bulk. More videos studied means better formats.

```bash
# one video
./scripts/grab.sh "https://www.tiktok.com/@account/video/123"

# a list of links (one per line)
./scripts/grab.sh links.txt

# the top results for a search (YouTube Shorts)
./scripts/grab.sh "ytsearch20:mcat biology explained shorts"

# a whole account's recent posts
./scripts/grab.sh "https://www.tiktok.com/@account" --max 30
```

Files go to `library/videos/<platform>-<id>.mp4` with a `.info.json` beside it (views, likes, comments, upload date, caption). `library/videos/` is git-ignored: we study, we never re-upload.

**What counts as a winner:** views at least 3x that account's median. `grab.sh` prints each video's views next to the account median when it can read both. Also study the account's flops: the difference between a hit and a flop on the same account is the most useful thing you can learn.

**Where to look:**
- Our niche: MCAT, premed, nursing, med school, study-with-me, anatomy and biology explainers.
- Next-door niches that share our viewer: Roblox and game-style storytelling, "POV" story videos, 3D/animation explainers, satisfying process videos.
- Our own winners. Repeat them with a twist; people forget fast.

## 2. Break one down (one command)

```bash
./scripts/study.sh library/videos/tiktok-123.mp4
```

This runs `skills/viral-video-study/scripts/analyze.sh` and writes `library/runs/<id>/`:

| File | What it is |
|---|---|
| `report.json` | duration, every cut with its score, shot lengths, silences, loudness, transcript with word times |
| `sheets/*.jpg` | contact sheets, one frame every 2 s, timestamped |
| `cuts/*.jpg` | before and after frames around the strongest cuts |
| `transcript.txt` | timestamped transcript |

Cut kinds: `hard` (new scene), `cut` (jump cut, punch-in), `subtle` (zoom drift, camera move). A smooth 3D camera fly-through scores very few cuts even when it feels fast; confirm on the sheets.

## 3. Read it like an editor

Look at the sheets yourself (for a long batch, split the sheets across sub-agents, about 5 sheets each). For every video, fill in the breakdown template below. Every claim cites a timestamp.

### Breakdown template (`library/breakdowns/<id>.md`)

```markdown
# <account> - <one-line premise>
Link: ...   Views: ...   Account median: ...   Ratio: ...x
Length: ..s   Shots: ..   Median shot: ..s   Words/sec: ..

## Hook (0-3 s)
- First frame (what you see before anything moves):
- First line (exact words):
- The question it plants in a viewer's head:
- Why it stops the scroll (contrast, strange premise, number, face, motion):

## Structure (beat map with timestamps)
| Time | Beat (HOOK / SETUP / BUT / SO / TURN / PAYOFF / CTA) | Line | What's on screen |

## Retention tricks
- Rehooks at section breaks (exact connector words):
- Visual changes per 10 s:
- Running gag or character:
- Numbers or stakes on screen:

## Look and sound
- Caption style (font, size, color, word-by-word or phrase, highlight color for key words):
- Persistent on-screen elements (title card, score, timer):
- Voice (human, AI, pace, energy):
- Music and sound effects (where they hit):

## Ending
- Last line and how it loops back to the hook:
- CTA (spoken, on screen, both):

## What we steal (format, not content)
- ...
## What we'd do better
- ...
## Unknowns (what the frames can't prove)
```

Then add one row to `library/tracker.csv` and, if it's a new format, a section in `library/formats.md`.

## 4. Turn a batch into a format

After 3 or more breakdowns of the same kind of video, write the format into `library/formats.md`: name, premise template, beat map with target seconds, look rules, 3 example hooks, and which of our topics fit it. That's what the script and video skills build from.

## Gotchas

- TikTok and Instagram sometimes block yt-dlp. Update it first (`brew upgrade yt-dlp`). For Instagram, pass browser cookies: `--cookies-from-browser chrome`. Only use your own logged-in account.
- If YouTube captions fail (HTTP 429), the analyzer falls back to Whisper on your machine.
- Whisper-cpp on some Macs crashes on the GPU path; add `-ng` to run on CPU.
- Auto-transcripts misspell names and science terms. Check against the on-screen captions.
