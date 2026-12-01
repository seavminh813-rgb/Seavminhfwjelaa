# Never Hit LEVEL 0 (`level_zero`)

Status: approved 2026-12-01; staged (check 0 problems), DONE: cloud render 720x1280 preview (176 min, CPU) upscaled to 1080x1920, delivered 2026-12-01. Known nit: some captions overlap level tags (beats with LEVEL 100/LEVEL 0 signs near top) | Engine: `town-story-engine` | Started: 2026-12-01
User request: master prompt "In this world, your age determines your power" (the body of the prompt uses levels
0-100 over each head, so the story uses levels; "age" only appears in the title line).

## Skill Selection Report
- **Concept and genre:** "In this world" Roblox game-rule story, underdog power reversal. Your level (0-100) floats
  over your head and decides your strength. I spawn at Level 0, get flicked across the map by Level 100 Brick, hide
  in the forbidden Zero Zone, unlock the Level 0 passive ("whoever hits you swaps levels with you"), and Brick's own
  punch hands me his 100. Twist: the passive moves to him, so now I can't touch him.
- **Why this ability (not a copy of 1 HP):** 1 HP reflected damage. Level 0 swaps the number itself, so the payoff
  is visual (the "100" flies from his head to mine) and the twist comes from the same rule.
- **Target emotions / look:** awe (a punch blows up a building), pity and humiliation (flick, coins, the dummy wins),
  worry (Juno grabbed), eerie suspense (gray Zero Zone, statue), triumph (number swap), unease (he smiles). Bright,
  saturated Roblox city plaza; desaturated gray-blue Zero Zone with one glowing white "0"; gold "100" vs grey "0" tags.
- **Selected skills** (skill: practical purpose: stages):
  - `town-story-engine` + `make-town-video`: the one render engine (Blender EEVEE): voice, word timings, shot checker,
    render. Stages: voice, staging, check, render.
  - `town-story-scripts`: hook rule (sentence 1 = rule + consequence, 12 words), beat map, 4.3-4.6 words/s, unread
    loophole by ~30 s, villain with a face, loved one at risk, reveal at ~75%, scorecard. Stages: script, title.
  - `bounce/STORY_PIPELINE.md`: frame-1 hook (Level 100 punch explodes a building), a new picture about every second,
    every named thing on screen. Stages: staging, check.
  - Avatar mixer `bounce/tools/mix_avatar.py` (standing rule: all-new characters): Pax, Brick, Juno, Vexa, Moss and
    extras. Stage: characters.
  - Set building `bounce/render/setlib/` (examples `gym.py`, `lava_obby.py`): new `plaza` and `zero_zone`. Stage: sets.
  - `fwjelaa-worldbuilding`: plaza layout that reads as designed (landmarks: arena, shops, training dummies; clear
    sightlines for the flick shot) and the Zero Zone's "forbidden" read. Stage: set planning and critique.
  - `fwjelaa-vfx` (reference only): timing for the building smash, the swap flash and the number flight
    (anticipation, impact frame, hit-stop, settle). Stage: effects.
  - `BOUNCE_ANIMATION_GUIDE.md` + `STYLE.md`: anticipation before the punch, a held reaction face on the reveal.
    Stages: staging, preview review.
  - Vault notes `Stylized Lighting Recipes`, `Anticipation`: lighting of the two sets, punch timing. Stages:
    lighting, staging.
  - `quality-score` (`rubrics/world.md`): independent score of the two new sets (min 8.5). Stage: after sets.
- **Excluded skills** (skill: why):
  - `blocky-3d-story-video` (Remotion), `roblox-town-shorts`: faster renders but a different look and a second engine
    (one engine per story). Say if you prefer speed over look: blocky-3d renders in minutes instead of hours.
  - `make-anim`, `make-model`, `make-map`, `fwjelaa-blender-modeling`, `fwjelaa-asset-import`: these build real Roblox
    Studio assets. This video is staged in the engine; props are code-built shapes, so they add nothing here.
  - `fwjelaa-sfx`: game sound modules for Roblox Studio; the engine already places its own licensed SFX.
  - `2d-vintage-animation`, `2d-modern-animation`, `vox-documentary`: wrong look.
  - Game-code skills (DataStores, remotes, monetization, UI, trend-game): not a game.
- **Extra techniques recommended:**
  - Level tags as floating signs: gold "LEVEL 100", grey flickering "LEVEL 0", small white "LEVEL 3" on Juno.
  - The swap: the two tags fly past each other on crossing paths with a white flash (replay moment).
  - The dummy gag: the training dummy's own tag reads "LEVEL 1", and it knocks me over.
  - The unread passive: "LEVEL 0 PASSIVE: unlocked" then the rest cut off by a glitch (the loophole planted early).
  - Callback ending: I flick Brick the same way he flicked me in beat 7.
  - Last shot: Brick's new tag pops a second line "PASSIVE: transferred", slow push-in on his smile, then black.
- **R15 note:** the engine's avatars are classic blocky (R6-style). They read as Roblox and match your earlier
  videos. True R15 rigs would need the Studio/Blender `make-anim` route and much longer production.
- **External software:** Blender on your PC (the engine renders with it). Fast render: `--quality preview
  --samples 8` at 1080x1920 (about 20-45 min on your graphics card; about 3 h in the cloud).
- **References needed from user:** none. Optional: how Pax and Brick should look; whether to swear (default: clean).

## Script (draft v1, 267 words, about 60 s)
In this world, the number over your head decides if you survive. Level 100s punch through buildings. Level 1s can't
even lift a sword. So when I spawned, the whole server went quiet. Above my head: Level 0. Not one. Zero. "Bro is a
glitch!" Then Brick walked over. Level 100. The strongest player in the server. He flicked me with one finger, and
I flew across the whole map. His squad threw coins at me. "Level up, zero!" I tried the training dummy. The dummy
beat me. The only one who helped me up was Juno, a Level 3 kid. So Brick grabbed her instead. I ran. Past the shops,
past the arena, into the one place even Level 100s won't go: the Zero Zone. Inside, everything was gray. Broken spawn
pads. And a statue holding a giant zero. I touched it. A message popped up: "LEVEL 0 PASSIVE: unlocked." It
vanished before I could read the rest. Then the ground shook. Brick had followed me in, dragging Juno. "Nobody needs
a Level 0." He threw the hardest punch in the server, right into my face. It didn't hurt. The message came back:
"Whoever hits you swaps levels with you." The 100 flew off his head and slammed onto mine. My zero landed on his.
Brick tried to lift his own sword. He couldn't. I set Juno down and flicked him once. He's still flying. But then
one more message popped up over Brick: "LEVEL 0 PASSIVE: transferred." So if I touch him again, I'm zero. And now
he's smiling. Do I hit him, or run?

**Titles:** "Never Hit LEVEL 0" (recommended), "LEVEL 0 Swaps Everything", "In This World Your Level Is Power".

**Scorecard (20/22):** concrete 2, deadly/forever 1 ("decides if you survive", implied), rule in frame 1 2,
loophole by 30 s and used at climax 2, villain with a face 2, loved one at risk 2 (Juno grabbed ~20 s), losing end
in the way that wins 2 (getting hit is how I win), reveal at ~75% 2, action climax 2, callback ending 2 (the flick),
engine can show it today 1 (two new sets and the tag-swap effect).

## Characters (all new; checked against MEMORY.md "Used characters")
| name | role | level tag | look (avatar mix) |
|---|---|---|---|
| Pax | me, narrator | LEVEL 0 (grey, flickering), later LEVEL 100 (gold) | small, light-blue tee, messy dark hair, worried default face |
| Brick | bully, strongest player | LEVEL 100 (gold), later LEVEL 0 | tallest in the cast, red armor-look shirt, spiky hair, smug face |
| Juno | kind kid, loved one at risk | LEVEL 3 (white) | tiny, yellow raincoat, two buns |
| Vexa | Brick's squad | LEVEL 87 (purple) | purple jacket, ponytail, sunglasses accessory |
| Moss | Brick's squad | LEVEL 64 (green) | green hoodie, beanie |
| lz_x1..lz_x6 | server crowd | LEVEL 41, 55, 72, 18, 90, 33 | mixed extras, none from earlier stories |

Lines: someone in the crowd "Bro is a glitch!"; Vexa "Level up, zero!"; Brick "Nobody needs a Level 0."

## Scene / beat breakdown (32 beats, ~1.9 s each)
| # | Line (start) | Set | Action | Camera | SFX |
|---|---|---|---|---|---|
| 1 | In this world, the number... | plaza | Level 100 extra punches a building; it bursts into bricks | low wide, fast push-in | whoosh, big crunch |
| 2 | Level 100s punch through... | plaza | bricks rain, the 100 tag glows | wide | debris |
| 3 | Level 1s can't even lift a sword | plaza | Level 1 extra strains, sword won't move | medium, side | strain, clank |
| 4 | So when I spawned... | plaza spawn pad | Pax pops in on the pad, crowd turns | wide high | spawn chime |
| 5 | Above my head: Level 0 | plaza | close on grey "LEVEL 0" tag flickering | close, tilt up | glitch buzz |
| 6 | Not one. Zero. | plaza | crowd shock faces, 3 quick heads | quick cuts | record scratch |
| 7 | "Bro is a glitch!" | plaza | extra points and laughs | medium | laugh |
| 8 | Then Brick walked over. Level 100. | plaza | Brick walks in, crowd parts, gold tag | low hero angle | heavy steps |
| 9 | The strongest player... | plaza | Brick looms over Pax | over-shoulder from Pax, looking up | bass hit |
| 10 | He flicked me with one finger | plaza | flick, Pax launches | close on finger, then wide | flick + boing |
| 11 | ...across the whole map | plaza (aerial) | Pax tiny, flying over roofs | aerial wide | whistle-away |
| 12 | His squad threw coins at me | plaza edge | Vexa and Moss throw coins, Pax covers face | medium | coin clinks |
| 13 | "Level up, zero!" | plaza edge | Vexa laughs, points | close on Vexa | laugh |
| 14 | I tried the training dummy | training yard | Pax punches dummy (LEVEL 1 tag) | side medium | tap |
| 15 | The dummy beat me | training yard | dummy wobbles back, knocks Pax over | wide | bonk |
| 16 | The only one who helped me up was Juno | training yard | Juno pulls Pax up, LEVEL 3 tag | two-shot | soft chime |
| 17 | So Brick grabbed her instead | training yard | Brick lifts Juno by the hood | low on Brick | grab, gasp |
| 18 | I ran. | plaza street | Pax runs at camera | front tracking | footsteps |
| 19 | Past the shops, past the arena | plaza street | Pax runs past shop stall, then arena gate | side tracking | whoosh x2 |
| 20 | ...even Level 100s won't go: the Zero Zone | zero_zone gate | gate with warning sign "ZERO ZONE - KEEP OUT" | wide, slow push | wind, low drone |
| 21 | Inside, everything was gray | zero_zone | Pax steps in, color drains | wide from behind Pax | echo steps |
| 22 | Broken spawn pads | zero_zone | cracked pads, tilted | slow pan | creak |
| 23 | And a statue holding a giant zero | zero_zone | statue reveal, glowing "0" | low tilt up | choir hit |
| 24 | I touched it. A message popped up... | zero_zone | Pax touches; sign "LEVEL 0 PASSIVE: unlocked" | close on hand, then sign | glitch ping |
| 25 | It vanished before I could read the rest | zero_zone | sign glitches out mid-line | close | static cut |
| 26 | Then the ground shook. Brick... dragging Juno | zero_zone | rumble; Brick enters dragging Juno | wide, shake | rumble, steps |
| 27 | "Nobody needs a Level 0." / He threw the hardest punch | zero_zone | Brick winds up (anticipation), punch lands | slow push, then impact frame | wind-up, thud |
| 28 | It didn't hurt. The message came back | zero_zone | Pax blinks, unhurt; sign returns | close on Pax | silence then ping |
| 29 | "Whoever hits you swaps levels with you." / The 100 flew... | zero_zone | the two tags swap on crossing arcs, white flash | wide two-shot, then close on Pax's new gold tag | swoosh, flash, power-up |
| 30 | Brick tried to lift his own sword. He couldn't. | zero_zone | Brick strains, sword won't move (callback to beat 3) | medium | strain, clank |
| 31 | I set Juno down and flicked him once. He's still flying. | zero_zone | Pax sets Juno down, flicks Brick, Brick launches into the sky | close finger, then wide sky | flick, whistle-away |
| 32 | But then one more message... Do I hit him, or run? | zero_zone | Brick lands back in, grey tag gets "PASSIVE: transferred", smile | slow push-in on Brick's smile, cut to black | low drone, glitch, stop |

## Animation and camera notes
- Engine verbs that cover it: walk, run, point, shock, hold (sword, coins), fall, fly (flicked), land, rumble, face
  changes. New verbs needed: `punch` (wind-up 6 frames, hit, recoil) and `flick`; `throw` for the coins if not
  already present. The flick launch reuses the Picked Last `launch` arc sideways.
- Tag swap: two moving sign/props on crossing curved paths with a 2-frame white flash at the crossing.
- Building smash: wall made of brick props that pop outward (same idea as the 1 HP pixel burst).
- Reaction holds: 0.4 s on Pax's blink in beat 28 and on Brick's smile in beat 32.

## Blender / engine assets to build
- Sets: `plaza` (bright city spawn: spawn pad, shop stall, arena gate, training yard with dummies, a breakable
  building) and `zero_zone` (gray stone floor, fog, cracked tilted spawn pads, statue holding a glowing "0",
  "ZERO ZONE - KEEP OUT" gate sign, cool blue-grey look).
- Props: sword, coin, training dummy (with tag), brick chunks, zero statue, tag props for the swap.
- Characters: Pax, Brick, Juno, Vexa, Moss, lz_x1..x6 via `mix_avatar.py` (recipes in `level_zero_cast.json`).

## Sound and music
- Music: playful synth bed for the plaza, cut to a low drone in the Zero Zone, power-up swell on the swap, hard stop
  on the last word.
- Key SFX: building crunch, flick + boing, coin clinks, bonk (dummy), glitch ping (messages), rumble, punch thud,
  swap swoosh + flash, whistle-away.

## Approved decisions
- 2026-12-01: user approved report and script ("okay do it now"); clean language.

## Next step
User approves the report and script (or asks for changes / swearing), then: characters, sets, staging, check, render.
