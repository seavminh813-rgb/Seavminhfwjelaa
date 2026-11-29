---
name: roblox-town-shorts
description: Make "In this town..." Roblox-style story Shorts (R6 blocky characters, classic Roblox faces, detailed towns, horror or funny twist) entirely in CODE with three.js. No Blender, no Roblox Studio, no AI video, no 3D software at all. Covers characters that always look the same, voice settings, look rules, sets, acting, a checking agent that views every frame, and rendering on Modal GPUs. Example included - "Every mom wakes up at 6:66" (56 s). Use when someone asks for a Roblox story short, an "in this town" video, R6Rants-style shorts, or says "use the roblox town skill".
---

# Roblox Town Shorts (code-only)

**Finished example:** `example/mom_666.mp4`. Its full source is `project/roblox_shorts/mom666/`: `mom.js` holds the story timeline, `suburb.js` the town.
**Rules:** `RULES.md`. Read it fully before building anything. Every rule there came from a real mistake.

## What you get
| Part | File | Notes |
|---|---|---|
| Characters | `three/chars.js` | Built in code, the same every time. Bodies are 5 rounded boxes with clothing atlases. The head is the classic Roblox head mesh (`assets/roblox_head.json`). Faces are stickers. 6-joint rig. |
| Hair | `three/hair.js` | Matte Roblox-style hair volumes with styles `benny`, `max` and `mom` (long). Add a style by adding a row to `STYLES`. |
| Faces | `characters/faces_from_docs.py` | Classic Roblox faces from Roblox's Creator Hub docs, lifted into transparent stickers. |
| Clothes | `characters/textures.py` | Hoodie and jeans atlases in any colour (env vars `HOOD`, `HOOD_D`, `DENIM`, `DENIM_D`). |
| Look | `three/look.js` | Shading curve (standard view + medium-high contrast), plus the decal fix for the ambient-occlusion pass. |
| Helpers | `three/lib.js` | Merged static geometry, boxes, cylinders, canvas textures, quads. |
| Set example | `mom666/suburb.js` | A dawn suburb street (houses, lawns, poles, bank sign) and a house with real rooms. |
| Story example | `mom666/mom.js` | Moods, 18 shots, acting helpers (`idle`, `gait`, `path`, `lie`, `holdPan`), camera keys, the clock, frame export. |
| Cloud render | `mom666/modal_render.py` | Headless Chromium on Modal GPUs. |
| Checking | `mom666/CHECK_BRIEF.md`, `sheet.py` | The every-frame check loop. |

## Setup (once)
```bash
cd project/roblox_shorts
pip install pillow numpy playwright==1.48.0 modal faster-whisper soundfile scipy librosa
python setup.py          # builds all textures + downloads the classic faces -> stickers
python three/server3.py  # preview server on http://localhost:8766  (PORT=xxxx to change)
```
Open `http://localhost:8766/roblox_shorts/three/index.html?app=studio&who=benny` to see Benny in the studio. Use `who=max` for Max, and add `&outfit=mom` for the mom robe.
Open `...index.html?app=mom&f=900&w=540&h=960` for one frame of the example. Use `&list=1,2,3&dir=out` to render several frames into `three/out/`.

## Step 0: ask first (do this before anything else)
Ask the user these, then wait for answers:
1. **Niche / topic** (e.g. horror, funny family, school, sports, a "rule in the town").
2. **Length** (30 s, 45-60 s, or longer; the example is 56 s).
3. **Script:** does the user have one? If yes, use it exactly. If no, write one using the story rules below and show it for approval.
4. **Ending:** horror twist, funny punchline, or happy.

Only build once these are confirmed.

## Background sound (every video uses it)
`project/assets/background_sound.mp3` is the user's own sound. It goes under the voice at about -8 dB (`volume=-4.4dB` on the music bed), with a fade-out before the final beat. Use it in every video unless the user says otherwise.

## Where everything comes from (and what you need first)
| Thing | Where it comes from | What you do |
|---|---|---|
| Python packages | PyPI | `pip install pillow numpy playwright==1.48.0 modal faster-whisper soundfile scipy librosa` |
| ffmpeg (mixing, captions, encoding) | https://ffmpeg.org/download.html (Windows: `winget install Gyan.FFmpeg`; Mac: `brew install ffmpeg`) | It must be on your PATH. Check with `ffmpeg -version`. |
| three.js 0.170 | jsdelivr CDN (`three/index.html` import map) | Nothing to install. Needs internet when the page opens. |
| Classic Roblox faces | Roblox Creator Hub docs: `prod.docsiteassets.roblox.com/assets/art/avatar/classic-head/<Name>_<id>.png` | `python setup.py` downloads them and makes the stickers. To use more faces, add them to `MAP` in `characters/faces_from_docs.py`. The names are listed at https://create.roblox.com/docs/art/characters/head-comparison |
| Roblox head shape | Included as data: `three/assets/roblox_head.json` (the classic head mesh, originally from the free DevForum "R6 IK + FK Blender Rig"; saved once, no Blender needed to use it) | Nothing to do. |
| Clothes / skin / robe textures | Made by `characters/textures.py` | `python setup.py`. For a new outfit, run it with `CHAR=name HOOD=r,g,b HOOD_D=r,g,b DENIM=r,g,b DENIM_D=r,g,b`. |
| Voice (Gemini "Puck") | Google AI Studio, free tier: https://aistudio.google.com/apikey | Create a key, then set it: Windows `setx GEMINI_API_KEY yourkey`; Mac/Linux `export GEMINI_API_KEY=yourkey`. Then run `python tools/tts_gemini.py script.txt raw.mp3 --whole --voice Puck`. Free tier: about 10 requests a day per model. |
| Speech-to-text (word times, captions) | faster-whisper, which downloads its model on first use (about 500 MB for `small`) | `python tools/transcribe.py voice.wav out --model small` |
| Background music | Not included. Use your own recording, or royalty-free music you have the rights to (YouTube Audio Library, Pixabay Music, Free Music Archive with CC licences). | Put it under the voice at about -8 dB (see RULES.md). |
| Horror drone + hit | Made in code by `mom666/make_audio.py` | No download. |
| Cloud GPUs | Modal: https://modal.com (needs an account; new accounts get free monthly credit) | Run `pip install modal`, then `modal setup` (it logs you in through the browser). After that `modal run mom666/modal_render.py ...` works. |
| Caption font | Arial Black (built into Windows) | On Mac/Linux, install Arial Black or change the font name in `tools/captions.py`. |
| Preview browser | Any Chrome/Edge (WebGL2) | `python three/server3.py`, then open the link it prints. |

## How to make a new short (in this order)
1. **Story (about 45-60 s).** Open with "In this town, [weird rule]". Then show the rule in 2-3 quick beats and the narrator breaking it, and end on a twist. Horror twists work best: the narrator is the thing, or the rule turns on them. Write 13-16 short lines. Make one strong visual for each line.
2. **Voice.** See `RULES.md#voice`. Make it with `project/tools/tts_gemini.py` (needs your own GEMINI_API_KEY), pitch it up, then transcribe it with word times (`tools/transcribe.py`). **The voice drives the timeline**, so set the shot times from the word times.
3. **Shot list.** For each line: which set, the camera move, who is on screen, the acting, and the face. Copy the `SH` table format in `mom.js`: `[name, start, end, mood, camera keys]`.
4. **Sets.** Copy `suburb.js` and change it. Build with `box`, `cyl`, `ball`, `tri`, `quad` and `wall`/`winFrame` (holes for doors and windows), then call `flush(W)` once. Give every room 12-20 story props (see the rules). Use Roblox-sized rooms: characters are 2.65 units tall, ceilings 4.6, doors 3.4.
5. **Cast.** Use `makeChar("benny" | "max", { outfit, hair, hairStyle, scale, bounce })`. Adults are scale 1.15-1.18 and kids 1.0. Every extra character (crowd, moms) uses the same body with another outfit and hair colour. That keeps the look consistent.
6. **Acting.** Layer the acting on top of `idle()` (breathing, weight shift). Use `gait()` driven by `path()` for walking and running (the stride follows the distance, so feet don't slide). Ease every turn (`ramp`). Add anticipation before big moves, a reaction about 0.25 s after a sound, and a whip-turn with a small overshoot for creepy moments. Faces switch on the word that triggers them.
7. **Test frames.** Render about 1 frame per shot at 540x960 and look at every one. Fix framing, clipping and faces, then repeat.
8. **Preview every frame.** Run `modal run modal_render.py --out preview --w 360 --h 640 --gpus 6` (about 2 min, about $0.30). Then build 30-frame contact sheets (see `RULES.md#checking`).
9. **Checking agent.** Start one agent with `CHECK_BRIEF.md`, rewritten for your story. It must open **every** sheet and report problems by frame range and category. Fix everything, re-preview, and re-check until it approves. (The example needed 4 rounds and 88 problems were fixed.)
10. **Final render.** Run `modal run modal_render.py --out final --w 1080 --h 1920 --gpus 10` (about 2 min per GPU). Download it with `modal volume get mom666-vol final .`.
11. **Mix and captions.** Mix the voice, `assets/background_sound.mp3` (always) and the horror bed (`make_audio.py`) with loudnorm to -14 LUFS. Burn word captions with `tools/captions.py` (3 words, yellow active word, at 74% of the frame height). Encode with `ffmpeg -framerate 30 -i final/f_%04d.png -i mix.wav -c:v libx264 -crf 23 -pix_fmt yuv420p`. Fix any number words Whisper mishears, such as "6 .66 a AM" -> "6:66 AM".
12. **Final check.** Pull a contact sheet from the encoded MP4, check that captions line up with the voice, measure the LUFS, and look for black frames.

## Making characters look the same every time
- Never rebuild the body differently. Always use `chars.js`. The body sizes are fixed in `BODY`: torso 1.0 x 0.5 x 1.0, arms and legs 0.5 x 0.5 x 1.0, bevel 0.03-0.04.
- The head is always `roblox_head.json`, the real classic Roblox head. Never use a sphere or a self-made head: it reads as fake or Lego.
- New characters change only the outfit texture colours, the hair style and colours, and the scale. Everything else is shared.
- To check a new character, render it in the studio (`?app=studio&who=...`) next to an approved one before using it in a scene.
