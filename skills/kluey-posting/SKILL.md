---
name: kluey-posting
description: Use when writing captions, hashtags or post copy for a Kluey video or carousel, deciding where and when to post, building a weekly posting plan, or reviewing how posts performed. Holds the per-platform rules, the caption formulas taken from our posts, the posting checklist and the metrics loop that feeds the study step.
---

# Kluey posting

## 1. Caption formulas (from our own posts)

**Explainer caption** (Instagram, TikTok):
```
In this town, everyone has a job. The homebody chromosome gets photocopied into twin sister chromatids, lines up for a fire drill, and gets dragged apart at anaphase. Then p53 calls in sick and one cell never stops dividing.

Learn chromosomes, sister chromatids, centromeres, prophase, metaphase, anaphase, telophase, cytokinesis and the p53 checkpoint in under 60 seconds.

MCAT Biology | Cell Division (Biological and Biochemical Foundations)

#MCAT #mcatprep #InThisTown #StudyTok #kluey
```
Parts: the story in one paragraph (it's the hook again, longer) / a keyword line listing every term covered (search) / the exam section label (search and saves) / hashtags.

**Story caption:**
```
POV: You spawn into a Roblox server where everyone's MCAT score floats above their avatar. Milo loads in with a 0 and challenges the guy with a 527. Who are you betting on? 👀

The final boss is an MCAT passage. Pull up a chair and learn in 3D with Kluey 🧠🎮

kluey.app
```
Parts: POV premise / underdog vs boss / a question that invites comments / one line of product / link.

Rules:
- First 125 characters carry the hook (that's what shows before "more").
- List every term covered: people search "anaphase mcat", not "cool video".
- One question per caption, max. It should be easy to answer in a comment ("Who are you betting on?").
- 3 to 6 hashtags: 1-2 big for that class or exam (#MCAT, #APBio, #nursingschool, #studytok), 1-2 niche (#mcatprep, #premed), 1 series tag (#InThisTown), #kluey.
- The product line names what the app does for the viewer's own class: "Upload your lecture and Kluey turns it into chapters, cards and 3D pictures."
- Only name another brand or platform (for example Roblox) when the video's look really is that style, and never imply they're partners.
- Spell the product "Kluey" and the link "kluey.app".

## 2. Per platform

| Platform | Format | Notes |
|---|---|---|
| TikTok | Video, or photo carousel | Searchable words in caption and on screen. Reply to good comments with a video |
| Instagram Reels | Same video | Cover frame chosen on purpose. Carousel version a few days later |
| Instagram carousel | Slides | Slide 2 must work as a hook too |
| YouTube Shorts | Same video | Title = the hook in under 60 characters plus the class tag (#MCAT, #APBio). Description = the keyword line |

Post the same video natively on each platform (upload the clean export, never a file with another app's watermark).

## 3. Posting checklist

- [ ] QC gate passed (`kluey-social-engine`).
- [ ] Clean export, no watermark, 1080x1920.
- [ ] Cover frame picked.
- [ ] Caption in `copy.md`, checked for spelling.
- [ ] Link in bio points to kluey.app.
- [ ] Someone is free for the first hour to reply to comments.
- [ ] Pinned comment: one extra fact or the next question in the series.

## 4. Cadence

- One video a day beats three in one day then nothing.
- Series win: same opening rule ("In this town...", "In this world..."), new topic each time. Viewers come back for the format.
- Every video that beats our median gets: a carousel version, a part 2, and a remake of the same format on the next topic.

## 5. Metrics loop (48 hours after posting)

Add a row to `library/tracker.csv`:
`date, platform, url, format, topic, hook, length_s, views, avg_watch_s, completion_pct, shares, saves, comments, follows, notes`

Then ask:
- **Low views, normal watch time:** the hook or first frame failed. Change slide 1 or the first 2 seconds, not the whole video.
- **Views fine, people leave early:** find the drop in the retention graph. That join needs a rehook or a visual change.
- **High saves:** make more of that topic as cheat sheets.
- **High shares:** that format goes into the series rotation.
- **Beat the median 3x:** write it up as a breakdown in `library/breakdowns/` with the `viral-video-study` template. It's now a winner we study too.
