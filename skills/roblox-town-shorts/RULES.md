# Rules (each one fixed a real mistake)

## Look
- **Grade:** no ACES. Use `renderer.toneMapping = NoToneMapping` and add `look.js` `shadingLook()` after `OutputPass` (standard view + medium-high contrast). ACES washed out the skin and hair.
- **Bloom:** threshold at 1.15 or more. Lower values make white faces glow over their black lines, so the expressions turn brown and faded.
- **Face sticker:** matte `MeshLambertMaterial`, transparent with `alphaTest`, small polygon offset (-0.5 / -2). Hide it from GTAO with `gtaoSkipDecals(gtao, scene)`. Otherwise a pale "paper" rectangle shows around the face, and the fringe shows through.
- **Matte everything:** skin roughness about 0.78 and hair roughness about 0.68, with no metalness or clearcoat on hair. Shiny skin and shiny hair-pieces make the characters look like **Lego**.
- **Hair:** use `hair.js` volumes (puffy, chunky pointed fringe, closed crown). Thin shells that hug the head look like a Lego hair piece.
- **Faces:** classic Roblox faces (small black eyes, thin brows, line mouths), NOT big cartoon eyes. Mapping:
  - smile = Smile, happy = Laughing Fun, angry = Furious George, gritted = Not Again!, smug = Skeptic
  - nervous = Nervous, scared = Uh Oh (round eyes and "o"), shocked = Shocked, sad = Sad, cry = Crybaby
  - sleepy = -_-, evil = Stitchface, silly = Friendly Grin (creepy wide grin)
  - "Frightful" reads as ANGRY, not scared. Don't use it for fear.
- **Head size:** keep the faces about 0.9x the size of the docs face, centred about 0.04 below the head centre. If they are bigger or lower, the mouth sticks out below the chin when the head tilts down.
- **Skin bounce:** the head gets a little of the hoodie colour on its underside (`addBounce`). For moms use a neutral warm colour, not pink.

## Sets and detail
- Give every room 12-20 readable story props: beds, lamps, posters, shelves, toys, calendar, fruit bowl, kettle, rugs, plants, coats, frames. "Nothing in details" is the top complaint.
- Streets need houses on both sides, lawns, fences, mailboxes, bins, bikes, hoops, trees, lamps, poles and wires, a street sign and parked cars.
- **Keep the subject clear.** Check every shot for poles, cars, trees or window bars crossing a face or a sign. Move the object or the camera.
- Windows you look through need an inside frame, a sill and curtains. Remove the centre bars when a face sits behind them.
- Avoid z-fighting: stickers and magnets sit at least 5 mm off a surface.

## Camera
- Never put the camera closer than about 0.4 to any mesh, and never let it pass through a head. Push past shoulders, not through them.
- Don't let a push-in crop key text (a clock's "AM", a sign's last digit).
- A face that matters has to be readable: shoot it front-on or at 3/4. A face lying in bed is seen from above, from the foot of the bed.
- Use lens 24-50 on portrait 9:16 (vFOV = 2*atan(12/lens)). A long lens from further away avoids "cone heads".

## Acting
- Give everyone a live idle (breathing, weight shift, head drift). No statue frames longer than about 1 s.
- Walking and running come from `path()` + `gait()`, so the stride follows the distance.
- Turns are eased. Whip-turns get a small overshoot.
- Never toggle an object on or off mid-shot. Slide it instead (the duvet slides down when he sits up).
- Props held in hands are WORLD objects placed at the hand every frame (`holdPan`). Never parent them to an arm and hope they line up.
- Check hands against walls and other bodies, and keep 0.3 or more between characters.

## Voice
- **Default voice:** Gemini TTS "Puck", via `tts_gemini.py --whole --voice Puck` (the free tier allows about 10 requests a day per model, so generate the whole script in one request).
- **Higher pitch** (the "In this town" narrator sound): `ffmpeg -af "asetrate=44100*1.35,aresample=44100"`. This is a tape-style speed-up, so the pitch rises with it: about 164 Hz -> about 216 Hz, at about 4.2 words a second.
- Start the voice at 0.4 s. Transcribe it with faster-whisper (small) to get word times, then time every shot to the words.
- **Background sound:** your own track, about 8 dB under the voice (`volume=-4.4dB` on a typical music bed), faded out when the horror starts.
- **Horror bed:** `make_audio.py` makes a low drone that builds from the creepy beat, plus a deep hit on the final reveal. Recorded SFX are better if you have the rights to them.
- **Loudness:** final mix through `loudnorm=I=-14:TP=-1.5:LRA=11`.

## Checking (NON-NEGOTIABLE)
1. Preview EVERY frame at 360x640 on Modal.
2. Build contact sheets of 30 frames each (6x5, with frame numbers).
3. One checking agent opens EVERY sheet: no sampling, no "spot checks". It reports problems by frame range in these categories: CLIP, POSE, FACE (it must match the spoken line), DETAIL, CAMERA, LIGHT, CONTINUITY. It ends with a verdict.
4. Fix everything it reports, re-preview, and re-check until it approves. Only then render 1080x1920.
5. Never call a video perfect from samples. If the agent skipped any sheet, send it back to open them.

## Rendering on Modal
- **Image:** `mcr.microsoft.com/playwright/python:v1.48.0-jammy` with `add_python="3.11"`.
- **Chromium flags:** `--use-angle=gl-egl --ignore-gpu-blocklist`. This uses the real T4 GPU. Without it you get SwiftShader on the CPU, which is slow.
- **One job per container port:** bind the HTTP server to port 0 (containers can run 2 jobs).
- **Cost guide:** a 360p preview of 1680 frames on 6 T4s takes about 2 min (about $0.30). The 1080p final on 10 T4s takes about 2 min each (about $0.60-1). Check your own Modal pricing.

## Credits and rights
- The classic faces and the R6 head shape are Roblox designs. `setup.py` downloads the faces from Roblox's public Creator Hub docs at setup time; they aren't shipped. Check Roblox's terms before monetising.
- The head mesh is from the free DevForum "R6 IK + FK Blender Rig".
- Use only background music and SFX you have the rights to.
