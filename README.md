# Kluey social playbook

How we make Kluey videos and carousels that people actually watch, and the Claude Code skills that run the pipeline.

Kluey is a study app. Students add their classes and their lecture material, and Kluey turns it into short chapters with questions, flashcards, practice, a daily streak, and 3D pictures of the things a textbook can only describe. It works for any class: high school, college, nursing, premed, the MCAT and other exams.

Our social content shows that in under 60 seconds: one hard idea from a real class, explained so well in 3D that people save it, then points them to kluey.app.

## Read these, in this order (no setup needed)

1. **[MINDSET.md](MINDSET.md):** how to think about short-form video. Why videos go viral, and the habits that make ours good.
2. **[STYLE.md](STYLE.md):** what a Kluey video looks like, with frames from our videos and the reason behind every choice.
3. **[library/breakdowns/](library/breakdowns/):** our two reference videos, second by second.
4. **[CHECKLIST.md](CHECKLIST.md):** keep it open while you animate.
5. **[TEAM-CONTEXT.md](TEAM-CONTEXT.md):** copy it into your own project and fill in your tools, assets and accounts.

That's everything you need to make good videos. The skills below are for people who use Claude Code and want it to run the process with them.

## Combining this with your own work (Claude Code)

The skills here hold the shared approach. Your own project folder holds your context: your animation tool, character files, brand assets, accounts. Put your filled-in `TEAM-CONTEXT.md` (or its contents) in your project's `CLAUDE.md`, install these skills, and Claude uses both: the playbook for *how* to make the video, your files for *what* you're making it with. Run `git pull` in this repo now and then to get new breakdowns and rules.

## The pipeline in one picture

```
1. STUDY     download winners -> break them down -> add to the format library
2. PICK      choose a topic (any class syllabus) + a proven format from the library
3. SCRIPT    hook, wall, turns, payoff, CTA (kluey-storytelling)
4. MAKE      3D video (kluey-video-pipeline) or carousel (kluey-carousel-pipeline)
5. QC        facts, captions, safe zones, first frame, sound
6. POST      platform copy, hashtags, timing (kluey-posting)
7. MEASURE   views, watch time, where people drop -> back to step 1
```

Step 1 never stops. The more winning videos we download and break down, the better every later step gets.

## Install the skills

```bash
git clone <this repo's URL>
cd kluey-social-playbook
./scripts/install.sh        # links every skill into ~/.claude/skills
```

Then in Claude Code just say what you want, for example:

- "study this video: <tiktok or reels or youtube link>"
- "download the top 20 MCAT TikToks and break them down"
- "write an In This Town script for the Krebs cycle" (or supply and demand, or the French Revolution)
- "plan a carousel on enzyme kinetics"
- "write the captions for this video"

You need: `brew install yt-dlp ffmpeg whisper-cpp`. Python 3 for the analyzer (it builds its own venv on first run).

## What's in here

| Folder | What it is |
|---|---|
| `skills/kluey-social-engine` | The front door. Routes any social request through the steps above |
| `skills/viral-video-study` | Download videos in bulk, cut-detect, transcribe, contact sheets, then a written breakdown |
| `skills/kluey-storytelling` | Why videos go viral and how to write the script: hooks, but/therefore, retention rules |
| `skills/kluey-video-pipeline` | Making the 3D "In this town" and story videos: script to scenes to captions to export |
| `skills/kluey-carousel-pipeline` | How to plan and write Instagram and TikTok carousels |
| `skills/kluey-posting` | Captions, hashtags, per-platform rules, posting checklist and the metrics loop |
| `library/` | Our format library: breakdowns of every video we studied, plus the tracker |
| `scripts/` | `grab.sh` (bulk download), `study.sh` (one-command breakdown), `install.sh` |

## Rules for the whole team

1. **Study before you make.** Every new format starts from at least 3 videos that already won (3x or more the account's normal views).
2. **Facts get checked.** This is exam prep. One wrong fact in a video costs more trust than ten good ones earn. Every science claim is checked against a textbook or a primary source before posting.
3. **Never re-upload someone else's video.** We download to study, not to repost. Downloads stay in `library/videos/` and are git-ignored.
4. **One video, one idea.** If the script covers two topics, it's two videos.
5. **The first 2 seconds decide everything.** Spend the most time there.
