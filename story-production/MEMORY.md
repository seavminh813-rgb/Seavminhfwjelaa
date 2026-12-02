# Story production memory

Update during production, not only at the end. One file per story in `stories/<slug>.md` (start from
`stories/_TEMPLATE.md`). Newest entries first.

## Current state (2026-11-29)
- Story production system adopted (`SYSTEM.md`). Skill library inspected (`SKILL_LIBRARY.md`).
- Story 1: `stories/future-library.md` (idea #20, 67 s). Voice + staging done (check 0 problems); preview rendering.
- Cloud Blender: `bpy` 5.3.0 in a uv venv + `/usr/local/bin/blender` shim (runs `-b --python`); Mesa EGL libs
  installed via apt so EEVEE renders on CPU. Kokoro model downloads from GitHub releases work; Microsoft (edge)
  voice host is blocked here. All of this is lost when the container resets: redo it with `bash story-production/cloud_blender_setup.sh`.

## Environment facts
- Repo: `seavminh813-rgb/Seavminhfwjelaa`, working branch `claude/fervent-darwin-devjt2` (not merged to main).
- Cloud sessions: Node 22, Python 3.13, ffmpeg; Blender only after running `cloud_blender_setup.sh` (CPU, slow). Container is temporary: commit and push memory.
- User's PC: Python 3.12.10, FFmpeg, Blender 5.3, kokoro_onnx. GitHub Desktop for pushes (PC git has no CLI login).
- Town engine working copy on PC: `Documents\Roblox uwu` (voice Kokoro `am_adam`, speed 1.2, pitch 1.35; clips
  demo, slammed_doors, im_fine_pigeon). PC session keeps notes in `Documents\SecondBrain\projects\town-story-engine.md`.
- Known PC issue: Windows "python" Store alias breaks a stop hook; fix in App execution aliases.

## Used characters (never reuse; see SYSTEM.md standing rule)
- future-library: Leo (avatar `red`), Jax (`jax`), Mom (`mom`), the teacher (`teacher_f`), Miss Hush (`misshush`).
- picked-last: Ozzie (`ozzie`), Wren (`wren`), Coach Boulder (`coach_boulder`), Trent (`trent`), Kevin (`kevin`);
  extras theo, lily, milo, ivy, dex.
- level-zero: Pax (`pax`), Brick (`brick`), Juno (`juno`), Vexa (`vexa`), Moss (`moss`); extras lz_x1..lz_x6.
- one-hp: Nico (`nico`), Blaze (`blaze`), Tikka (`tikka`), Rook (`rook`); extras ohp_x1..ohp_x6.
- Avatar folders already seen on screen: red, jax, mom, teacher_f, misshush, plus every folder above. New stories build new mixes.

## Stories
- future-library (idea #20, 67 s): finished, HQ video delivered 2026-11-30.
- picked-last: staged (check 0 problems), rendering on the PC.
- one-hp (60 s): finished, delivered 2026-12-01 (cloud 720x1280 preview samples 8 took 192 min, upscaled to 1080x1920).
- level-zero (60 s): approved 2026-12-01; new sets plaza + zero_zone, verbs punch/knock, moving signs; check 0; delivered 1080x1920 (720 render upscaled, 176 min CPU). Captions moved to mid (plan "captions": "caps_mid", 2026-12-02) because high caps covered level tags; re-post only via --only-post, no re-render.
