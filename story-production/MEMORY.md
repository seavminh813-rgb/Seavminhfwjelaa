# Story production memory

Update during production, not only at the end. One file per story in `stories/<slug>.md` (start from
`stories/_TEMPLATE.md`). Newest entries first.

## Current state (2026-11-29)
- Story production system adopted (`SYSTEM.md`). Skill library inspected (`SKILL_LIBRARY.md`).
- Story 1: `stories/future-library.md` (idea #20, 67 s). Script v3 approved; set, props, characters built; next voice + staging.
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

## Stories
(none yet)
