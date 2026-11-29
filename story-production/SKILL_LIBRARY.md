# Skill library for story videos (inspected 2026-11-29)

Paths are relative to the repo root. "Cloud" = can render in a Claude cloud session (Node, Python, ffmpeg; no
Blender). "PC" = the user's Windows PC (Python 3.12, FFmpeg, Blender 5.3, kokoro_onnx).

## A. Render engines (pick exactly one per story)

| Engine | Look and best fit | Runs | External software | Key files |
|---|---|---|---|---|
| `town-story-engine` | "In this town..." R6 Roblox Shorts, real Roblox clothing, spring-bouncy animation, 33-character cast, auto foley and music, built-in shot checker. Best all-round for Roblox town horror/comedy/twist shorts. | PC (has the user's voice settings and 3 finished clips in `Documents\Roblox uwu`) | Blender (draws every frame), FFmpeg | `skills/town-story-engine/SKILL.md`, `bounce/STORY_PIPELINE.md`, `bounce/STYLE.md`, `bounce/BOUNCE_ANIMATION_GUIDE.md`, `CHARACTERS.md` |
| `roblox-town-shorts` | Same genre in three.js: classic Roblox faces, detailed suburb, horror or funny twist, frame-viewing check agent, optional Modal GPU render. | Cloud or PC | None (browser render); optional Gemini TTS key | `skills/roblox-town-shorts/SKILL.md`, `RULES.md`, example `project/roblox_shorts/mom666/` |
| `blocky-3d-story-video` | ~2 min portrait story, rigid block avatars with flat faces, hazy textured 3D sets (town street, kitchen, courtyard, plaza, volcano, night field, aerial kingdoms), one word on screen at a time, QA score vs a target, lessons file. Best for longer narrative arcs. | Cloud or PC | None (Three.js + Remotion) | `skills/blocky-3d-story-video/SKILL.md`, `references/*.md` |
| `2d-vintage-animation` | Flat 2D bean-head cartoon cards in a painted 3D world, ink outlines, light presets, gliding cameras. Fables, comedy, light explainers. | Cloud or PC | None | `skills/2d-vintage-animation/SKILL.md`, `animation-studio/tools/STANDARDS.md` |
| `2d-modern-animation` | Cinematic stick figures, rim light, moody 2.5D sets, face close-ups, data overlays. "What if" and dramatic explainers. | Needs the separate aiTrends 2D Studio plugin (not installed) | aiTrends plugin | `skills/2d-modern-animation/SKILL.md` |
| `vox-documentary` | Vintage Dossier: archival desk, typewriter labels, red strings, living maps. True crime, war origins, history; 2-20 min. | Cloud or PC | None (Remotion); user supplies archive photos | `skills/vox-documentary/SKILL.md`, `pack/MASTER-PROMPT.md`, `pack/.claude/skills/dossier-*` |

## B. Craft skills inside the engines (usable for any engine's story)

| Need | Source |
|---|---|
| Ideas, hooks, beat map, word budgets, twist endings | `skills/town-story-engine/.claude/skills/town-story-scripts/SKILL.md`; `skills/blocky-3d-story-video/references/script-rules.md`, `title-script-style.md`, `titles-and-scripts.md` |
| Story structure and format | `skills/blocky-3d-story-video/references/story-format.md` |
| Characters and consistent looks | `skills/town-story-engine/.claude/skills/new-character/SKILL.md`, `CHARACTERS.md` |
| Staging, shot rules, cuts under 3 s, hook motion | `skills/town-story-engine/bounce/STORY_PIPELINE.md`, `roblox-town-shorts/RULES.md` |
| Bouncy, readable character animation | `skills/town-story-engine/bounce/BOUNCE_ANIMATION_GUIDE.md` |
| Look and colour grade | `skills/town-story-engine/bounce/STYLE.md`, `vox-documentary/pack/.claude/skills/dossier-style/SKILL.md` |
| Voice, pacing, pauses, word timing | `skills/blocky-3d-story-video/references/voice.md`, `dossier-voice-sync/SKILL.md`, `animation-studio/tools/tts.py` |
| Sound effects library and mix rules | `skills/blocky-3d-story-video/template/sfx/usage.md`, `extra-sounds/` (CC0), `animation-studio/tools/STANDARDS.md` ("Sound") |
| Captions and thumbnails | `animation-studio/tools/captions.py`, `srt.py`, `thumbnail.mjs` |
| QA and learning loop | `skills/blocky-3d-story-video/references/qa-and-learning.md`, town engine `check` command |
| Documentary layouts and camera recipes | `vox-documentary/pack/.claude/skills/dossier-creative-toolkit/SKILL.md` |

## C. fwjelaa vault notes (craft knowledge, search with `python "fwjelaa vault/_tools/vault.py" "<topic>"`)

- Camera: `Cameras and Cutscenes`, `Cinematic Ultimates`, `Camera Systems`
- Lighting and mood: `Stylized Lighting Recipes`, `Atmosphere Sky Clouds and Post-Processing`
- Animation: `Principles of Animation for Games`, `Anticipation`, `Squash Stretch and Anticipation in UI and Characters`
- Sound: `Music and Adaptive Audio`, `Ambient Soundscapes - Layer Stacks, Overlapping Zones and Voice Pools`, `Spatial Audio and Mixing`
- Narrative: `36 Narrative and Worldbuilding/` folder

## D. fwjelaa Roblox Studio skills (only when the story is filmed in Roblox Studio or needs custom 3D assets)

| Skill | Use in a story | Needs |
|---|---|---|
| `make-anim` | A custom R6/R15 move from a reference clip | Blender or Roblox Studio; reference video/GIF |
| `make-model` | A custom prop or creature from a picture | Blender; reference picture |
| `make-map`, `fwjelaa-worldbuilding` | A real Studio set (machinima) | Roblox Studio |
| `fwjelaa-vfx` | Ability/impact effects, camera shake, hit-stop ideas | Roblox Studio (ideas transfer to any engine) |
| `fwjelaa-sfx` | Licensed hit/footstep/UI sound layering ideas | none for ideas |
| `quality-score` | Independent score of a produced asset (min 8.5) | none |

## E. Usually excluded from stories
Game-code skills (`fwjelaa-systems`, `-system-builder`, `-secure-remotes`, `-datastore-safety`,
`-monetization-compliance`, `-anti-exploit-review`, `-performance-audit`, `-debugging`, `-ui`, `-ui-builder`,
`-figma`, `-tutorial`, `-trend-game`, `-assets`, `-asset-import`, `-blender-modeling`, `council-method`) unless a
story explicitly needs them.
