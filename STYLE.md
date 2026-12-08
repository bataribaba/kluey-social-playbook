# Kluey animation style

What a Kluey video looks like, and why each choice is there. Every frame below is from one of our two reference videos. Use this as the default; your team's `TEAM-CONTEXT.md` can override details, but keep the reasons in mind when you do.

## The two looks we've proven

| | In This Town (explainers) | Score World (stories) |
|---|---|---|
| Length | 45-60 s | 75-120 s |
| Camera | One continuous move through one street | Hard cuts, about one every 1.4 s |
| Text on screen | Term card on top + word captions | Numbers over heads + word captions |
| Job | Teach one process so well people save it | Make people feel something about studying |

## 1. The first frame

<img src="docs/frames/town-01-first-frame.jpg" width="220"> <img src="docs/frames/score-01-first-frame.jpg" width="220">

- **Already moving.** No logo, no title screen, no fade-in. The camera is flying or the characters are walking at frame 1.
- **The premise is visible with the sound off.** In the town, the glowing dome at the end of the street is where the action is. In Score World, the numbers over everyone's heads *are* the premise.
- **Bright and saturated.** Daylight, blue sky, clean colors. Dark frames lose on a phone feed.

## 2. Characters

<img src="docs/frames/score-04-hero.jpg" width="200"> <img src="docs/frames/score-05-mentor.jpg" width="200"> <img src="docs/frames/score-06-villain.jpg" width="200">

- **Blocky, friendly, simple faces.** Dot eyes, a mouth, sometimes blush. Big readable expressions beat detailed models.
- **Emotion carries the joke.** The voice says it, the face shows it: crying chromatids, a smug villain, a grinning grandpa.
- **One look per role.** Hero (hoodie, messy hair), mentor (glasses, gray hair, plaid), villain (slick hair, tie). A viewer should know who's who from a thumbnail.
- **Science as characters.** In explainers, the molecule or cell part IS a character with a job and a personality ("a homebody").

## 3. Color means something

<img src="docs/frames/town-03-metaphase.jpg" width="200"> <img src="docs/frames/score-03-stakes.jpg" width="200"> <img src="docs/frames/score-08-payoff.jpg" width="200">

- **Color-code anything the viewer has to track.** Pink vs blue chromatids, so you can follow which copy goes where.
- **Numbers: yellow = great, white = normal, red = bad or falling, gray = nothing left.** The gray 472 town is drained of color on purpose; the payoff is full color and confetti.
- **Key words in captions: yellow for terms, green for names, red for insults or bad news.**
- **The mood follows the story.** When things go wrong the world gets grayer; when it's fixed, color comes back.

## 4. Text on screen

<img src="docs/frames/town-02-term-card.jpg" width="220"> <img src="docs/frames/town-04-anaphase.jpg" width="220">

- **Term card (explainers):** dark rounded card, top center, below the top 220 px. Small pink label (STAGE 2), big yellow term (METAPHASE), one white line of definition. It stays up for as long as that term is being discussed. Someone rewatching should be able to study from the cards alone.
- **Word captions:** one or two words at a time, big rounded bold white with a dark outline, lower middle of the frame, above the bottom 420 px. Each word pops in slightly bigger and settles.
- **Big numbers (stories):** huge, bold, outlined, above the character's head. When a number changes, the change is the moment: tick it, flash it, make it fall.
- **Keep the right 160 px clear.** That's where the like, comment and share buttons sit.

## 5. Camera and pacing

<img src="docs/frames/town-05-telophase.jpg" width="200"> <img src="docs/frames/score-07-closeup.jpg" width="200">

- **The camera never sits still.** Slow push-ins, orbits, fly-throughs. A still camera reads as a slideshow.
- **Something changes every 2-3 seconds:** angle, distance, a character, a number, a card.
- **Close-ups for reactions,** wide shots for the world and its rules.
- **Animate to the voice.** Lock the voiceover first, then keyframe to it. Every line has a matching action: if the voice says "crying the whole way", they cry.

## 6. Turning a concept into a picture

The core skill. For each technical term, find a physical, everyday image a 12-year-old gets:

| Concept | What we showed |
|---|---|
| Sister chromatids joined at the centromere | Twins who won't stop holding hands |
| Chromosomes condensing | Holding a plank |
| Nuclear envelope breaking down | The character's house dissolves |
| Lining up at the metaphase plate | A fire drill |
| Spindle fibers | Cables clipping on and pulling |
| Cytokinesis | Splitting the rent |
| p53 checkpoint failing | p53 calls in sick, nobody checks anything |
| A low test score's consequences | No clinic, no pharmacy, nobody to call at 3 am |

The voice tells the joke; the term card holds the textbook definition. You need both.

## 7. Sound

- Voice: upbeat, 3 to 4 words a second, same voice across a series.
- Music low under the voice, builds toward the twist, drops out for one beat on the payoff line.
- Sound effects on pops, number changes and reactions. Not on every cut.
- Loudness about -14 LUFS (our mitosis video measured -14.1).

## 8. Export

1080x1920, 30 fps, H.264, about 10 to 16 Mbps. Our first two exports were 720x1280 at 24 fps; go higher, the platforms compress hard.

## What to avoid

| Weak | Strong |
|---|---|
| Logo or title screen first | Frame 1 already moving, premise visible |
| A still camera with a voice over it | Camera always moving, change every 2-3 s |
| A paragraph of text on screen | One term card, one line of definition |
| Captions at the very bottom or under the buttons | Lower middle, clear of the safe zones |
| Characters with neutral faces | Every line gets a visible emotion |
| Everything the same color | Color tracks the science and the mood |
| The lesson, then the video ends | A twist after the lesson, then the call to action |
| "Link in bio" tacked on | A call to action inside the story's own picture ("pull up a chair at our table") |

Full second-by-second breakdowns: [`library/breakdowns/`](library/breakdowns/).
