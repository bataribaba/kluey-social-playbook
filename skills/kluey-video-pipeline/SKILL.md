---
name: kluey-video-pipeline
description: Use when making a Kluey short-form video (TikTok, Reels, Shorts): the 3D "In this town" explainer, the score-world story format, or a new format from the library. Covers script to shot list, 3D scenes and animation choices, voice, word-by-word captions, term cards, music, export settings, safe zones and the final phone check.
---

# Kluey video pipeline

Load `kluey-storytelling` first (the script decides everything). The visual defaults, with reference frames, are in `STYLE.md`; the pre-export checks are in `CHECKLIST.md`. Format references: `library/formats.md` and `library/breakdowns/`.

Use the tools, assets and export settings from the user's `TEAM-CONTEXT.md` when they have one; the commands below are defaults.

## 1. Script to shot list

From `script.md`, make `shots.md`: one row per 1.5 to 3 seconds.

| # | Time | Voice line | Shot (camera + action) | On-screen card | Caption highlight |
|---|---|---|---|---|---|
| 1 | 0.0-2.5 | "In this town, everyone has a job." | Fly down the main street toward the nucleus dome | MCAT BIOLOGY - CELL DIVISION / MITOSIS / one cell becomes two identical daughter cells | job |

Rules:
- Every voice line has a matching action on screen. If the voice says "crying the whole way", the characters cry.
- Change something every 2 to 3 seconds: angle, distance, character, number.
- Shot 1 is already moving. No logo intro, no title screen.

## 2. Building the scenes (3D)

What works in our winners:
- **A small world with a rule.** A town street, a school, a cafe. The biology happens inside the town (the nucleus is a glowing dome on the street).
- **Blocky, friendly characters** with simple faces (eyes, mouth, blush). Emotions carry the jokes: smile, crying, sweating, shocked. Big readable expressions beat detail.
- **Color codes the science.** Pink vs blue chromatids so the viewer can follow which copy goes where. Red numbers for bad, yellow for great, gray for "nothing".
- **The camera never stops.** Slow push-ins, orbits and fly-throughs keep a 60 s explainer feeling fast with only about 13 hard cuts. Story formats cut harder (about 40 shots a minute).
- **Physical metaphors for processes:** lining up for a fire drill (metaphase), being pulled by cables (spindle fibers), a house going up (new nuclear envelope), splitting the rent (cytokinesis).
- **Persistent elements** that track the stakes: a score over every head, an "MCAT SCALE" bar, a clock (3:00 AM).

Animation tips for short-form:
- Animate to the voice, not the other way around. Lock the voiceover first, then keyframe to its word times.
- Exaggerate: squash and stretch on characters, overshoot on pop-ins.
- Keep the subject in the middle third of the frame (safe zone below).
- Bright, high-key lighting and saturated colors read on a phone; avoid dark scenes.
- Render at 1080x1920. Our first exports were 720x1280 at 24 fps; 1080x1920 at 30 fps looks sharper after the platforms compress it.

## 3. Voice

- 3 to 4 words per second, energy up, slight smile in the voice.
- Same voice across the series so viewers recognize it.
- Record or generate the full voiceover in one pass, then cut breaths and pauses over 0.3 s.

## 4. Captions (word by word)

Our look: one or two words at a time, big rounded bold white with a dark outline, lower-middle of the frame. Science terms and key words pop in yellow; names in green; bad words ("Blank.") in red.

```bash
python3 skills/kluey-video-pipeline/captions.py voice.wav --terms "Prophase,Metaphase,Anaphase,Telophase,cytokinesis" --out captions.ass
ffmpeg -i video.mp4 -vf "ass=captions.ass" -c:a copy captioned.mp4
```

`captions.py` uses whisper-cpp word timings. Always read the .ass file before burning it in: fix every misheard term (whisper writes "Telephase", "Cluey").

## 5. Term cards

Top-center dark rounded card, visible while the term is being discussed:
- small pink label (MCAT BIOLOGY - CELL DIVISION, STAGE 1, WHERE IT LIVES)
- big yellow term (PROPHASE)
- one-line white definition (chromosomes condense; the nuclear envelope breaks down)

Check every card definition against `facts.md`.

## 6. Music and sound

- Music low under the voice (about -18 to -22 dB below voice), builds toward the twist, drops out for one beat on the payoff line.
- Sound effects on pops, numbers changing, and character reactions. Not on every cut.
- Final loudness about -14 LUFS integrated, peaks under -1 dBTP:
  `ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy out.mp4`

## 7. Safe zones (1080x1920)

- Top 220 px: platform UI on some apps. Term cards start below it.
- Bottom 420 px: caption text, username and music ticker. Keep burned-in captions above it.
- Right 160 px: like, comment, share buttons. Nothing important there.

## 8. Export

- 1080x1920, 30 fps, H.264 High, 10 to 16 Mbps, AAC 192 kbps, MP4.
  `ffmpeg -i master.mov -c:v libx264 -profile:v high -preset slow -crf 18 -r 30 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart kluey-<slug>.mp4`
- Pick a cover frame that works as a thumbnail (big text or a big reaction).

## 9. Final check (on a phone)

Watch it start to finish twice: once with sound, once muted. Muted, the story should still make sense from the cards, numbers and captions. Then run the QC gate in `kluey-social-engine`.
