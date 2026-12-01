# Picked Last (`picked_last`)

Status: Skill Selection Report, waiting for approval + length | Engine: `town-story-engine` | Started: 2026-12-01
User request: idea #1 of the 2026-12-01 pitch: "In this town, the kid picked last in gym gets launched into space."

## Skill Selection Report
- **Concept and genre:** "In this town" cartoon-peril comedy with a race against the clock. Gym-class team picks are
  real: whoever is picked last rockets into space. Loophole: if the school bell rings before the last pick, the
  captain gets launched instead.
- **Target emotions / look:** dread when the picking starts, panic when my little sister is the last one left, a
  cheer when the bell rings, a laugh at the end. Bright indoor gym, then a starry space shot for the ending.
- **Selected skills** (skill: practical purpose: stages):
  - `town-story-engine` + `make-town-video`: render engine, voice, shot checker, preview/final. Stages: all
    production.
  - `town-story-scripts`: rule + consequence in sentence 1 (12 words or fewer), world examples by 15 s, loophole
    said as trivia by 30 s, sister in danger by 40 s, Coach as the villain, action climax, callback last line,
    word budget, scorecard of at least 15/22. Stages: script, title.
  - `STORY_PIPELINE.md` hook + new sets (0b-0d): frame 1 = a kid launched through the gym roof. Stages: staging,
    check.
  - Set building (`bounce/render/setlib/`, as for `library`): new `gym` set (court, bleachers, hoops, wall bell
    and clock, roof hatch) and `space` set (stars, planet, floating). Stages: before staging.
  - `new-character` / avatar mixing: all-new cast per the standing rule (narrator, little sister, Coach, team
    captain, extras). Stage: characters.
  - `BOUNCE_ANIMATION_GUIDE.md` + `STYLE.md`: launch arcs, anticipation squash before each launch, reaction faces.
    Stages: staging, preview review.
  - Vault notes `Anticipation` (hold before each pick), `Stylized Lighting Recipes` (gym = bright, space = deep
    blue with a rim light). Stages: staging, lighting.
  - `quality-score` (`rubrics/world.md`): independent score of the new gym set (min 8.5). Stage: after the set.
- **Excluded skills** (skill: why):
  - `roblox-town-shorts`, `blocky-3d-story-video`: same genre; the town engine already has the voice and checker.
  - `2d-vintage-animation`, `2d-modern-animation`, `vox-documentary`: wrong look.
  - `make-anim`: engine moves cover running, pointing, launching and cheering.
  - `make-model`, `fwjelaa-blender-modeling`: no reference picture; hoops, bleachers and the bell are simple props.
  - `make-map`, `fwjelaa-worldbuilding`, `fwjelaa-vfx`: Roblox Studio tools; this video is not filmed in Studio.
  - Game-code skills: not a game.
- **Extra techniques recommended:**
  - On-screen pick counter ("3 LEFT... 2... 1") and the wall clock ticking to the bell.
  - Signature launch sound (whistle + rocket whoosh) every time the rule fires.
  - Smoke-ring hole in the roof that grows with each launch (a running gag).
  - Last shot mirrors the first: a launch, now of Coach, so a replay loops.
- **External software:** Blender (the engine renders with EEVEE): cloud `bpy` or the user's PC.
- **References needed from user:** none. Optional: how the new characters should look.

## Story direction (to confirm)
- Me: Ozzie, the slowest kid in school, always picked last (losing side of the rule).
- Little sister: Wren, first day in the big-kid gym class.
- Villain: Coach Boulder, who loves launch day.
- Captain: Trent, who picks his friends and leaves Wren for last.
- Loophole: the bell rule. Ozzie learns it as trivia early.
- Climax: Ozzie races to the bell and rings it early. Trent gets launched.
- Ending: Coach blows the whistle too long, and the rule launches him. He floats past in space, waving.

## Used characters
New for this story: Ozzie, Wren, Coach Boulder, Trent (+ extras). None reused (see `MEMORY.md`).
