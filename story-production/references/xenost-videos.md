# Reference: 8 Xenost Shorts, measured (`@xenost-j3i`)

Studied 2026-11-29 on the user's PC. Videos downloaded with yt-dlp to `Documents\xenost-study` (PC only, not in
this repo). Builds on `xenost.md` (titles/views). Study only: never copy their scripts, characters or look.

**Method:** faster-whisper `small.en` word timestamps; ffmpeg `select='gt(scene,0.3)'` for cuts;
1 fps contact sheets + 4 fps sheet of the first 3 s + 2 fps sheet of the last 6 s, all looked at;
ffmpeg `silencedetect` (-40 dB, 0.15 s) and `volumedetect` for audio.
**Limits:** Claude cannot hear: music/sfx notes come from stills and audio levels only. Transcripts are
machine-made (small.en) and may have small word errors. Scene detection can miss soft cuts or count flashes.

## Numbers per video

| id | title | views | dur s | words | words/s* | longest pause | cuts | cuts/s | median shot | longest shot |
|---|---|---|---|---|---|---|---|---|---|---|
| wZZ0FQP6IAE | Mom counted to THREE! | 8.7M | 34.5 | 158 | 4.62 | 0.46 s @13.0 | 35 | 1.02 | 0.90 s | 2.18 s @20.8 |
| y_IG_QTBDcQ | Mom made me wear a JACKET! | 8.3M | 57.1 | 261 | 4.60 | 1.14 s @25.0 | 53 | 0.93 | 1.02 s | 4.45 s @51.4 |
| ykzb-gie1G0 | Our principal BANNED laughing! | 7.9M | 41.9 | 188 | 4.53 | 0.64 s @37.9 | 35 | 0.84 | 0.95 s | 5.90 s @22.3 |
| t-bTK5Y_CNY | My DAD got his first phone! | 5.8M | 54.1 | 247 | 4.60 | 0.64 s @17.3 | 46 | 0.85 | 1.05 s | 2.77 s @6.2 |
| 9ubCvU42eCY | My brother CAN'T feel pain! Pt 12 | 3.1M | 51.1 | 260 | 5.13 | 0.66 s @10.8 | 43 | 0.84 | 1.08 s | 2.57 s @28.3 |
| EjTP285YV6E | Whatever my DAD writes comes true! | 2.2M | 42.9 | 174 | 4.08 | 0.54 s @35.1 | 41 | 0.96 | 1.03 s | 1.87 s @37.4 |
| 8ieDgUsn4bI | A Karen shushed me at the LIBRARY! | 1.6M | 34.2 | 160 | 4.73 | 0.34 s @4.8 | 31 | 0.91 | 0.97 s | 1.90 s @29.3 |
| gUbHc2w6uWY | In this world, everyone has a TAIL! | 0.67M | 39.1 | 183 | 4.72 | 0.26 s @34.3 | 34 | 0.87 | 1.17 s | 2.47 s @15.8 |

*words / (first word start to last word end). Views as of 2026-11-29; uploads 25-28 Nov 2026.
**Averages:** 44 s long (34-57), 204 words, **4.6 words/s** (~275 wpm), first word at **0.0 s** in all 8,
last word ~0.3 s before the end, longest pause never above 1.2 s, **0.9 cuts/s, median shot ~1.0 s**.

## Per video

### wZZ0FQP6IAE "Mom counted to THREE!"
- Hook 0-2 s: grey-haired mom with angry face, a "1" count box pops above her with a pink glow; a "2" box
  joins at 1.25 s; quick cutaway to dad on the sofa and a kid fleeing through the door, back to mom.
- Visual device: the count boxes (1, 2, 2½, 2¾, ?) are an on-screen meter that grows through the video.
- Effects: purple ring ripples (anger aura), white speed lines, green particles blowing at the climax,
  birds flying off, scared neighbours. Ending: villain cowers, narrator steps in front, smug grin, points.
- First: "Every kid knows the rule."
- Last two: "What happens at three? Comment it!"

### y_IG_QTBDcQ "Mom made me wear a JACKET!"
- Hook: mom stuffing a huge red puffer jacket on the narrator at the front door, frame 1.
- Body gag grows: jackets stack in colours until he is a round ball rolling to school; weather turns to a
  snowstorm (snow particles, frozen swings); class climbs inside the jacket.
- Longest pause 1.14 s at 25 s (the "sky turned black" turn). Longest shot 4.45 s near the end: wide
  shot of the giant purple jacket with everyone's heads poking out, happy faces.
- First: "Every morning, Mom says the same thing."
- Last two: "How do moms always know? Has this ever happened to you?"

### ykzb-gie1G0 "Our principal BANNED laughing!"
- Hook: hallway, kids laughing ("HA! HA!" yellow comic text), principal points; cut to a girl facing the
  wall under "THINK ABOUT WHAT YOU DID" by 2.25 s.
- Props with readable text everywhere: "SCHOOL RULE #1 NO LAUGHING" poster, laugh detector, "DETENTION"
  door sign, "CLOSED - ALL TEACHERS IN DETENTION" sign. Rule-of-three gags (math, science, gym), each ends
  "Beep. Detention." Red tint on the last detention shot.
- First: "Our principal banned laughing."
- Last two: "All teachers in detention. Comment, haha, if you would get detention too."

### t-bTK5Y_CNY "My DAD got his first phone!"
- Hook: huge-muscled dad (recurring character) asleep on the sofa holding a banana; at 1 s he lifts a
  "HI SON :)" sign. Mom arrives with a phone box at 2 s.
- Dad never speaks: all his lines are hand-held signs ("5 MORE MINUTES", "WORST MOM EVER",
  "EVERYONE ELSE'S DAD GETS 2 HOURS"). Phone UI shots (9:00 lock screen) as inserts.
- Ending: dad on bed, arms crossed, sign; cut to narrator.
- First: "My dad never had a phone."
- Last two: "Everyone else's dad gets two hours. What's your screen time today?"

### 9ubCvU42eCY "My brother CAN'T feel pain! Pt 12"
- Hook: a piano falls on the brother's head at 0.25 s (yellow impact rings, no reaction), then a sign
  "HIS WEAKNESSES: 1. SLIPPERS 2. BAND-AIDS 3. BABY SISTER" by 1 s.
- Sepia filter for the "last time" recap (4-7 s), then back to colour as the brother grows giant.
- Dad's signs again ("WHAT DID YOU DO?", "GOOD LUCK"). Ending: bully covered head to toe in band-aids,
  crying face, narrator grins; insert of giant brother on the roof.
- Fastest talker (5.13 w/s). Part 12 of a series.
- First: "My brother can't feel pain, except for three things."
- Last two: "Just like he did to my brother? Comment yes or no."

### EjTP285YV6E "Whatever my DAD writes comes true!"
- Hook: dad with a glowing marker (yellow sparkles), writes; pizza falls at 3 s, banana tree breaks the floor at 6 s.
- Signs are the magic device ("MORE BA...", "SORRY", "DAD IS A BABY", "BROTHER IS", "DAD IS DAD");
  "POOF" cloud on every transformation. Neighbour sent flying over houses (wide aerial shot).
- Slowest talker (4.08 w/s) because the sign reveals need reading time.
- First: "Dad found a new marker."
- Last two: "What should my dad write next? Comment it."

### 8ieDgUsn4bI "A Karen shushed me at the LIBRARY!"
- Hook: narrator at a library desk, wide then close; the Karen sits down by 2 s. Detailed set (book walls,
  red rug, "WHOO LOVES BOOKS?" and "READ MORE BOOKS" posters).
- Pink ripple rings on the loud phone. Glass box drops from the ceiling with a "QUIET ZONE" sign.
- Ending: Karen screaming silently in the box (wide), narrator turns to camera, grin, gestures for the CTA.
- First: "I was at the library, doing my homework, quietly."
- Last two: "Should we let her out? Comment yes or no."

### gUbHc2w6uWY "In this world, everyone has a TAIL!"
- Hook: narrator with a dog in a school hall, "GO CEDARS!" banner, then a quick montage of characters with
  tails (teacher, dad knocking over the fridge).
- Physical comedy: tail ties the bully's legs, tail spins "like a helicopter", he flies out of the window
  (sky shot with speed lines) into a giant jello bowl.
- Ending: narrator and friend at camera, smug grin, CTA.
- First: "In this world, everyone has a tail."
- Last two: "What would your tail be doing right now? Comment it."

## Patterns across all 8

### Hook
- **The title is the first sentence**, said at 0.0 s (title caps word = spoken key word). No intro, no logo.
- The premise is fully stated in the first 1-3 s ("X can't feel pain, except three things", "whatever he
  writes comes true", "every kid knows the rule").
- Something visual happens in the first second: a piano falls, a jacket is stuffed on, a count box pops,
  a sign is raised, laughing text pops. First cut comes by ~1-2 s.
- Second beat "Today, ..." / "Then ..." starts the incident by ~3-8 s.

### Pacing
- 4.6 words/s narration, almost no pauses (max 1.14 s, usually under 0.65 s). Continuous audio: zero
  silent gaps (-40 dB, 0.15 s) in all 8, mean level -16 dB, peaks at 0 dB: a music/sfx bed runs under the
  whole voice track and is mastered loud.
- A new shot about every second (0.84-1.02 cuts/s, median shot ~1 s). Longest shots (4-6 s) are kept for
  the big reveal near the end (giant jacket crowd, detention room).
- 34-57 s long; the top 3 by views are 34, 57 and 42 s, so length alone does not decide views.

### Captions
- **One word at a time**, synced to the voice, ALL CAPS.
- White, heavy rounded display font (looks like a bold cartoon sans; exact font not identified), thin dark
  outline/shadow, centred horizontally, high on screen (~15% from the top), small (~1/12 of width per letter).
- Captions never cover faces: action sits in the lower 2/3.
- Separate in-world text does the heavy lifting: signs, posters, labels, count boxes, "HA! HA!" yellow
  comic sfx text, "POOF" clouds.

### Look, camera, emotion effects
- Roblox avatars with classic face decals swapped per emotion (angry brows, crying streams, wide-eyed fear,
  smug grin); bright detailed sets (homes, schools, library), soft lighting, mild depth of field.
- Recurring cast: narrator boy in black hoodie, grey-haired mom, huge-muscled silent dad who talks with signs,
  brother, baby sister, bully with red cap, Karen, principal.
- Camera: mostly locked or slow-push shots, cut often instead of moving; mix of wide establishing, medium,
  over-the-shoulder, low angle on giants, close-up reaction inserts, occasional aerial/sky shots.
- Emotion effects: purple/pink concentric ripple rings (anger, loudness, magic), yellow impact rings,
  white speed lines, particles (snow, green debris, sparkles), steam from heads, smoke from ears,
  colour filters (sepia for flashback, red tint for punishment).
- Exaggeration is the joke engine: things grow huge (jacket ball, giant brother, giant phone, 10,000 band-aids).

### Story shape (all 8 follow it)
1. Premise/rule in sentence 1 (a family member's trait, a magic rule, or "In this world...").
2. Two or three quick examples of the rule (often in threes: "Then another one. And another one.").
3. Incident with a villain (bully, Karen, rude neighbour, truck man, strict principal).
4. Escalation in short steps, each bigger, often with a running device (count 1, 2, 2½, 2¾; "Beep. Detention." x3).
5. Narrator one-liner to the villain, "I said, bro/sir/ma'am, ..." (7 of 8), usually a callback to the
   villain's own words ("now you can relax", "you wanted the North Pole? It came to you").
6. Payoff: the villain gets an absurd, harmless comeuppance; family member (mom/dad/baby) wins.
7. Present-tense tag showing it is still going on ("She's still in there", "His tail is still wagging").

### Ending
- Ends with a direct question to the viewer + comment CTA in the last 2-4 s, then the video cuts hard.
  Types: open question ("What happens at three? Comment it!"), vote ("Comment yes or no"), relate
  ("Has this ever happened to you?", "What's your screen time today?").
- 1 of 8 never shows the payoff (counting to three): the unanswered ending drives comments; it is also the
  most-viewed of the 8.
- Visually: narrator turns to camera with a smug grin and a hand gesture on "comment".
- All 8 end on one washed-out beige/sepia frame (last ~0.1 s). Purpose unclear (end stinger or loop
  reset); not a hold or end card.

### Why they are rewatchable
- Speed: one word on screen at a time and a new shot every second means viewers miss gags and replay.
- Hard cut right after the CTA, no outro, so the loop restarts straight into the hook sentence.
- Dense visual jokes in signs and backgrounds that the voice does not mention.
- Open or vote endings make people go to comments and come back.
- Recurring family cast and "Pt N" series: viewers know the characters and look for the next part.

## Take-aways for our videos (our own version, no copying)
- Say the title as sentence 1 at 0.0 s; show a visual gag inside 1 s.
- Aim ~4.5 words/s, pauses under 0.7 s, a cut about every second, longest shot saved for the reveal.
- Our captions: test one-word ALL CAPS high on screen vs. our engine's current lowercase at 61% down.
- Use our own recurring characters and our own sign/prop devices, not theirs.
- End on a real question to the viewer and cut hard; consider leaving one thing unshown.
