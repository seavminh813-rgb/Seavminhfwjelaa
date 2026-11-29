---
name: town-story-engine
description: Make vertical "In this town..." / "In this world..." Roblox-style story Shorts (1080x1920, 30-150 s) on your own computer with Python + Blender - blocky R6 characters in real Roblox clothing, spring-bouncy animation, a narrator, one-word captions, fast cuts, automatic foley and music. Use when someone wants a Roblox story Short or an "in this town" video made locally with Blender, gives a premise or script to turn into one, wants a new character for these videos, or says "use the town story engine". Runs the make_video.py pipeline (new -> plan.json staging -> voice -> check -> preview -> final).
---

# Town Story Engine

A local pipeline: Python plans, animates, voices and checks; Blender draws the frames; FFmpeg joins picture and
sound. Output: `bounce/clips/<name>/out.mp4`.

**Read first:** `CLAUDE.md` (house rules), `bounce/STORY_PIPELINE.md` (all staging rules, sets, verbs, props,
checks). The `plan.json` format is the docstring at the top of `bounce/tools/plan_story.py`. Smallest full example:
`examples/demo/` (`script.txt` + `plan.json`).

**Sub-skills** in `.claude/skills/`: `setup` (first install), `make-town-video` (whole video), `town-story-scripts`
(ideas, hooks, scripts), `new-character` (characters). Open this folder as the project in Claude Code and they load
by themselves.

## Needs
- Python 3.10+ with `requirements.txt` (numpy, scipy, pillow, opencv-python-headless, soundfile, pocketsphinx, edge-tts)
- Blender 4.2+ (found automatically, or set `"blender"` in `settings.json`)
- FFmpeg on PATH
- Optional: `kokoro-onnx` (free offline voice), an ElevenLabs key, or a Roblox Open Cloud key for new clothing.
  Keys go in `keys.env` (copy `keys.example.env`). Never commit `keys.env` or put keys in chat.

`python setup_check.py --fix` checks and installs everything. It also creates `settings.json` and `keys.env` from
the `.example` files on first run.

## Make a video (run from this folder)

1. **Start:** `python make_video.py new <name> --text "In this town, ..."` (or `--script file.txt`).
   This creates `bounce/clips/<name>/` with `script.txt`, a starter `plan.json` (one beat per sentence) and `story.py`.
   If the user gives their own script, use it word for word.
2. **Stage:** fill in `plan.json`. For each beat: `set` (the place the line names), `place` (x, y, yaw per
   character), `do` (actions on words, `"at": "w5"` = the 5th word), optionally `shots`, `life` (extras) and `sfx`.
   Cast names come from `python make_video.py cast` (picture: `assets/cast_lineup.jpg`).
3. **Voice:** `python make_video.py voice <name> --target <seconds>`. This makes the narration with the provider in
   `settings.json` (edge, kokoro or elevenlabs, falling back to the free ones) and the word timings
   (`timings.json`). A recording saved at `audio/vo_raw.mp3` is used instead. `--redo` makes a new one.
4. **Check:** `python make_video.py check <name>`. Fix every problem until it says `0 problem(s)`: the picture must
   show what the line says, no bodies overlapping, no back-of-head, blocked or tiny shots, no shot over 3 s, and
   big motion in the first second (the hook).
5. **Preview:** `python make_video.py preview <name>`. Renders at 540x960 and makes contact sheets. Look at them.
6. **Final:** `python make_video.py final <name>`. Renders at 1080x1920 to `bounce/clips/<name>/out.mp4`
   (about 5-30 min). Lower `render_jobs` in `settings.json` if the computer struggles.

Other commands:
- `python make_video.py demo [--final]`: the built-in test video
- `post <name>`: redo grade, captions and mix only
- `dub <name>_es`: a translated copy (needs `beats_es.json`)
- `python new_character.py ...`: a new character (see `CHARACTERS.md`)

Claude cannot hear audio: always ask the user to listen to the voice and music.

## What is not in this folder
- Rendered clips (`bounce/clips/*/`), `keys.env`, `settings.json`, caches. Make your own `settings.json` with
  `setup_check.py`, or copy `settings.example.json`.
- The author's working voice was Kokoro `am_adam`, speed 1.2, helium pitch 1.35 (`"pitch"` key, applied in
  `bounce/tools/vo_prep.py`).
