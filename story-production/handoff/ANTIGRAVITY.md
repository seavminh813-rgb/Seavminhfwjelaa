# Handoff for Google Antigravity (or any AI coding agent)

Everything needed to continue the user's "In this town" story videos without the earlier chat. Read this whole file
first, then `story-production/SYSTEM.md` and `story-production/MEMORY.md`.

## 1. Repo and branch
- GitHub repo: `seavminh813-rgb/Seavminhfwjelaa`. Working branch: `claude/fervent-darwin-devjt2`. Never push to `main`.
- User's PC clone: `C:\Users\User\Documents\GitHub\Seavminhfwjelaa` (pushes go through GitHub Desktop).
- Video engine: `skills/town-story-engine/` (its own `CLAUDE.md` explains it; written for beginners).
- Story notes and memory: `story-production/` (`SYSTEM.md` = standing rules, `MEMORY.md` = project memory,
  `SKILL_LIBRARY.md` = catalogue of skills, `stories/<slug>.md` = one file per story).

## 2. Standing rules from the user (always follow)
1. Before any new story: write a **Skill Selection Report** (concept/genre, skills used and why, stages, excluded
   skills, extra techniques, external software, references needed) and wait for approval. Don't start a story until
   the user gives a concept. Keep `story-production/MEMORY.md` and the story file updated during production.
2. **Fresh characters every story**: brand-new names and new-looking characters; never reuse a name or a character
   from an earlier story unless it's a direct sequel or the user asks. Check `MEMORY.md` > "Used characters".
3. Show the script and get approval before building.
4. Swearing is allowed when the user asks (Picked Last uses it); keep the first 7 s clean (YouTube ad limits).
5. Captions: ALL CAPS, high on screen (`"captions": "caps_high"` in plan.json).
6. Never commit `bounce/clips/` (videos, audio, frames), `keys.env` or `settings.json`. Never ask for passwords,
   keys or cookies in chat. Don't close the user's open Blender window or the Blender MCP process.
7. You can't hear audio: ask the user to listen to the voice and music.

## 3. Tools on the user's PC
- Windows, Python 3.12.10, FFmpeg, Blender 5.3, `kokoro_onnx` voice. Voice settings in
  `skills/town-story-engine/settings.json`: Kokoro `am_adam`, speed 1.2, pitch 1.35.
- Known issue: the Windows "python" Store alias can break hooks. Fix: Settings > Apps > App execution aliases,
  turn off `python.exe` and `python3.exe`.

## 4. The engine in one page (`skills/town-story-engine/`)
Run all of these from `skills/town-story-engine`:
```
python setup_check.py [--fix]                          check/install everything
python make_video.py new <name> --text "script..."     start a video (bounce/clips/<name>/)
python make_video.py voice <name> --target <sec>       narration + word timings (timings.json)
python make_video.py check <name>                      staging problems; must be 0 before rendering
python make_video.py preview <name>                    540x960 render + contact sheets
python make_video.py final <name>                      1080x1920, quality "final" (slow: ~4 h for 67 s on the PC)
python bounce/tools/story_render.py bounce/clips/<name> --res 1080x1920 --samples 8 --quality preview --jobs 4
                                                       faster full-size render (simpler lighting)
python bounce/tools/story_render.py ... --segs 9,10,11 re-render only some segments (resume after a crash)
python bounce/tools/mix_avatar.py <recipes.json>       make new characters by mixing bundled avatars
```
- Staging lives in `bounce/clips/<name>/plan.json` (format in the docstring of `bounce/tools/plan_story.py`).
  Because `clips/` is gitignored, each story keeps a generator: `story-production/stories/<slug>_plan.py`.
- Sets: `bounce/render/sets.py` (looks), `bounce/render/setlib/<set>.py` + `<set>.json` (saved sets).
- Props: `bounce/render/proplib.py` (builders) + `bounce/core/propinfo.py` (sizes, hand items, seats).
- Verbs: walk run fall drop sink pop jump hop pose look nod shock wave point face turn hold sit lie sleep eat
  ride give hug high_five fly land hide vanish show, plus new `launch` (crouch, rocket up, smoke, gone) and
  `rumble` (floor shaking under someone, `"until"`).
- Floating signs/counters: beat `"signs": [{"text": "5 LEFT", "pos": [x,y,z] or "over": "who", "show", "hide"}]`.
- Faces: angry blank blushing cry dizzy evil furious grin happy joy love neutral pain sad scream shock sleep smug
  sob sus talk teary terror worried.
- Check tags: PICTURE (line names something not on screen; waive with `"not_shown"`), BACK, BLOCK, INSIDE, EDGE,
  TINY, CLIP, PROP, overlap (keep people about 4 studs apart).

## 5. Story 1: "Library books tell the FUTURE!" (`future_library`) - DONE
- 67 s, delivered to the user (cloud 720x1280 render upscaled to 1080x1920). Notes: `stories/future-library.md`.
- Characters used (never reuse): Leo, Jax, Mom, the teacher, Miss Hush.

## 6. Story 2: "Picked LAST = Launched into SPACE" (`picked_last`) - RENDERING
- Concept: in this town, whoever is picked last in gym gets launched into space. Loophole: if the school bell rings
  before the last pick, the captain goes up instead. 60 s, 269 words (`stories/picked-last.script.txt`).
- Story file: `stories/picked-last.md`. Plan generator: `stories/picked_last_plan.py` (38 beats, check 0 problems).
- Characters (new mixes; recipes in `stories/picked_last_cast.json`; folders in `assets/avatars_classic/`):
  Ozzie (narrator, green hoodie, `ozzie`), Wren (little sister, tiny, pink hair, `wren`), Coach Boulder (bald, red
  shirt, `coach_boulder`), Trent (captain, blue jacket, `trent`), Kevin (in space, `kevin`). Background kids:
  theo, lily, milo, ivy, dex (plan `avoid_extras` stops older faces appearing as extras).
- New sets: `gym` (court, hole in the roof above (0,-3), wall bars + bell at x 15, clock pad at (-2,-13.7,10.5),
  bleachers screen-left) and `space` (stars, Earth, look `space`). New props: clock_255/258/300, school_bell,
  whistle, dodgeball, clipboard.
- Picture waivers shown to the user: bleachers, wall (bars), give (figure of speech), hands (both arms up).

### To render it on the PC
1. Pull `claude/fervent-darwin-devjt2`.
2. `cd skills/town-story-engine`
3. `python make_video.py new picked_last --text "<exact text of story-production/stories/picked-last.script.txt>"`
   (delete `bounce/clips/picked_last` first if it exists).
4. `python make_video.py voice picked_last --target 60`
5. `python ../../story-production/stories/picked_last_plan.py`
6. `python make_video.py check picked_last` -> must print `0 problem(s)`.
7. Fast: `python bounce/tools/story_render.py bounce/clips/picked_last --res 1080x1920 --samples 8 --quality preview --jobs 4`
   Best (slow): `python make_video.py final picked_last`.
8. Output: `bounce/clips/picked_last/out.mp4`. Look at a few frames before sending it to the user.

## 7. Render times measured so far
| where | size | settings | time |
|---|---|---|---|
| cloud (4 CPU cores, no GPU) | 360x640 | samples 4 | 76 min for 67 s |
| cloud | 720x1280 | samples 12, quality auto(final) | ~5.3 h for 67 s |
| user's PC (GPU) | 1080x1920 | `final` | ~4 h estimated for 67 s (stopped) |
| user's PC | 1080x1920 | `--quality preview --samples 8` | not measured yet (expected much faster) |
Cloud containers shut down when idle: keep a process the agent tracks running, and resume with `--segs`.

## 8. References
- `story-production/references/xenost.md`, `xenost-videos.md`: study of the YouTuber Xenost (4.6 words/s,
  ~0.9 cuts/s, title = first sentence, ALL CAPS captions about 15% from the top, question ending).
- `skills/town-story-engine/.claude/skills/town-story-scripts/SKILL.md`: script rules, scorecard (write at 15+/22).
- `skills/town-story-engine/bounce/STORY_PIPELINE.md`: staging rules (hook in the first second, a cut every
  1-2 s, the picture shows what the line says).
- `skills/town-story-engine/CHARACTERS.md`: characters; `bounce/BOUNCE_ANIMATION_GUIDE.md`, `STYLE.md`: look.
- Vault notes (Roblox knowledge): `python "fwjelaa vault/_tools/vault.py" "<question>"` (see `AGENTS.md`).
