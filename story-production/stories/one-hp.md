# 1 HP (`one_hp`)

Status: DONE, delivered 2026-12-01 (cloud 720x1280 preview, samples 8, 192 min; upscaled to 1080x1920) | Engine: `town-story-engine` | Started: 2026-12-01
User request: master prompt `story-production/prompts/one-hp-master-prompt.md` ("In this world, every Roblox player
spawns with a random amount of HP... and if it hits zero, your account gets deleted forever").

## Skill Selection Report
- **Concept and genre:** "In this world" Roblox game-rule story: underdog revenge with a twist. Everyone spawns
  with an HP bar; zero HP deletes your account forever. I spawn with 1 HP, my squad bullies me, I get cornered over
  lava, and a hidden "1 HP Passive" reflects the leader's laser a thousand times over. Ends on a choice question.
- **Target emotions / look:** shock (the lobby stares at "1 HP"), fear and humiliation (snowballs, the raindrop),
  dread (crumbling bridge over lava), triumph (the laser bounces back), smug power at the end. Bright, saturated
  Roblox lobby; hot orange lava obby with dark sky for the climax; glitchy red/cyan accents on the passive.
- **Selected skills** (skill: practical purpose: stages):
  - `town-story-engine` + `make-town-video`: engine, voice, shot checker, render. Stages: all production.
  - `town-story-scripts`: hook rule in sentence 1, planted loophole (the unread glitch text by ~15 s), villain with
    a face, reveal at ~75%, action climax, word budget, scorecard of at least 15/22. Stages: script, title.
  - `STORY_PIPELINE.md` 0b-0d: frame-1 hook (a player's bar hits 0 and he poofs into pixels), new sets.
    Stages: staging, check.
  - Set building (`bounce/render/setlib/`, like `gym.py` and `space.py`): new `lobby` (spawn pad, checkered floor,
    "HEARTS - 99 ROBUX" stall) and `lava_obby` (floating platforms, crumbling bridge, glowing lava, sign).
    Stage: before staging.
  - Avatar mixer (`bounce/tools/mix_avatar.py`, standing rule: all-new characters): Nico, Blaze, Tikka, Rook.
    Stage: characters.
  - Engine extensions: HP bars via floating `signs` (flicker by show/hide), props `snowball`, `laser_gun`, `heart`,
    `glitch_text`, a laser-beam prop on a reversing path, verb `throw`; reuse `vanish`, `launch`, `rumble`.
    Stage: before staging.
  - `BOUNCE_ANIMATION_GUIDE.md` + `STYLE.md`: anticipation before the shot, reaction faces, hold on the reveal.
    Stages: staging, preview review.
  - `fwjelaa-vfx` (as reference only): laser, reflect flash and "deletion" pixel-burst timing ideas. Stage: effects.
  - Vault notes `Stylized Lighting Recipes` (lava = warm key from below, cool rim), `Anticipation`.
    Stages: lighting, staging.
  - `quality-score` (`rubrics/world.md`): independent score of the two new sets (min 8.5). Stage: after sets.
- **Excluded skills** (skill: why):
  - `roblox-town-shorts`, `blocky-3d-story-video`: faster renders but a different look and engine; the town engine
    already has the cast tools, voice, checker and the user's style.
  - `2d-vintage-animation`, `2d-modern-animation`, `vox-documentary`: wrong look.
  - `make-anim`, `make-model`, `make-map`, `fwjelaa-worldbuilding`: Roblox Studio / Blender modelling tools; this
    video is staged in the engine, and the props are simple code-built shapes.
  - Game-code skills (DataStores, remotes, monetization, UI): not a game.
- **Extra techniques recommended:**
  - Flickering red "1 HP" bar (shows/hides every few frames) against steady green "10,000 HP" bars.
  - Raindrop gag: one drop falls, everyone freezes, it misses by an inch.
  - The glitch text is on screen early but too small to read: the replay payoff.
  - Laser reverses on the same path with a white flash and a big counter drain "50,000 to 0" in one second.
  - "Account deleted" shown as a pixel poof (cubes burst out, a "DELETED" sign), cartoon only.
  - Final shot: the whole server kneeling in front of me, then the question on screen.
- **External software:** Blender (the engine renders with EEVEE) on the user's PC; render with
  `--quality preview --samples 8` at 1080x1920 for speed.
- **References needed from user:** none. Optional: how Nico and Blaze should look; whether to swear.
