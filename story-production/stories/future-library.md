# Future Library (`future_library`)

Status: good-quality video sent to user (cloud 720x1280 render, upscaled to 1080x1920) | Engine: `town-story-engine` | Started: 2026-11-29
User request: idea #20, "In this town, the library contains books about events that haven't happened", 67 s.

## Skill Selection Report

**Concept and genre:** Eerie-funny "In this town" mystery with a twist. Library books show what will happen, and
it always does. Emotions: curiosity in the hook, dread when the narrator finds a book about his mom, relief and a
laugh at the end. Look: warm library by day, blue moonlit library for the climax.

**Selected skills (skill: practical purpose: stages)**
- `town-story-engine` + `make-town-video`: the render engine and its stage order (new, plan.json, voice, check,
  preview, final). It has the user's cast, the PC voice settings and a shot checker. Stages: all production.
- `town-story-scripts`: rule plus consequence in sentence 1, loophole planted by ~25 s and paid off, loved one in
  danger by ~40 s, villain with a face, callback ending, 288-word budget (67 s x 4.3 words/s, within 5%),
  scorecard >= 15/22. Stages: script, titles.
- `STORY_PIPELINE.md` 0b/0c (hook): beat 1 shows the rule firing with big motion from frame 1 (a line is read
  aloud and the event happens instantly). Stages: staging, check.
- `STORY_PIPELINE.md` 0d (new sets) and prop library: no library set or book prop exists. Build a `library` set
  (catalogue Bookshelf 15077805709, Wall Clock 116789605263815, desks and chairs) and props `book`,
  `book_glowing`, `banana`. Stages: before staging.
- `new-character`: a Librarian villain mixed from bundled clothes (no API key needed). Stage: characters.
- `BOUNCE_ANIMATION_GUIDE.md` + `STYLE.md`: spring animation and grade stay locked; reactions (shock, scream)
  on the reveal beats. Stages: staging, preview review.
- Vault notes `Genre Playbook - Horror and Story` (build, spike, release; a signature sound),
  `Stylized Lighting Recipes` (night = blue hue, less saturation, ambient about a third, still readable on a
  phone), `Anticipation` (hold before each reveal). Stages: script rhythm, set lighting, staging.
- `quality-score` with `rubrics/world.md`: independent score of the new library set (min 8.5) before it is used.
  Stage: after the set is built.

**Excluded (skill: why)**
- `roblox-town-shorts`, `blocky-3d-story-video`: same genre, but a second engine adds nothing; the town engine has
  the cast, voice and checker.
- `2d-vintage-animation`, `2d-modern-animation`, `vox-documentary`: wrong look (flat cartoon, stick figure,
  archival documentary).
- `make-anim`: the engine's move library covers every action needed; no Roblox animation file is wanted.
- `make-model`, `fwjelaa-blender-modeling`: no reference picture; book, banana and shelf are simple engine props.
- `make-map`, `fwjelaa-worldbuilding`, `fwjelaa-vfx`: Roblox Studio tools; this video is not filmed in Studio.
  The engine's own sparkle and camera kick cover the effect.
- All game-code skills (DataStores, remotes, UI, monetization): not a game.

**Extra techniques recommended**
- Readable book page close-ups: the text on the page says the event before it happens, so the rule works with
  the sound off.
- A signature "rule fires" sound (page flip + sparkle) every time a book comes true.
- Wall clock countdown to 6:00 for the climax (ticking accent, counter on screen).
- Lighting shift from warm day to blue after-hours library for the climax.
- Last shot mirrors the first (the banana), so a replay loops smoothly.

**External software:** Blender, for drawing every frame (the engine renders in Blender EEVEE). Now runs in the
cloud session through `bpy` 5.3 (CPU, slower) or on the user's PC (Blender 5.3).

**References needed from user:** none. Optional: a picture if the Librarian must look a certain way; an
instrumental music file (otherwise an automatic bed is made); a voice recording to replace Kokoro.

## Story direction (to confirm before the full script)
- Rule: library books show things that haven't happened yet, and they always come true.
- Hook: a kid reads "Jax slips on a banana" and Jax falls that instant.
- Me: Leo (red). Book found with Leo's name; inside: "At 6:00, Mom disappears."
- Villain: the Librarian, strict about due dates.
- Loophole (said like trivia early): an overdue book never comes true.
- Climax: Leo hides Mom's book while the Librarian hunts him; the clock passes the due time; Mom stays.
- Button: the next day Leo reads one book on purpose: "Jax slips on a banana." Callback to frame 1.

## Approved decisions
- 2026-11-29: Skill Selection Report and story direction approved by user.
- 2026-11-29: Script v1 approved as is (title "Overdue"). No "comment below" call to action at the end (user dropped it).
- 2026-11-29: After the Xenost study (`references/xenost-videos.md`) user chose: script v3 = v2 comeback
  ("Shh, Miss Hush. This is a library.") + question ending "What would your book say? Comment it." (308 words,
  67.0 s at 4.6 words/s); title "Library books tell the FUTURE!" (title = sentence 1); captions ALL CAPS high
  (plan.json `"captions": "caps_high"`, new style in post.py); set gets posters, QUIET signs, DUE 6:00 stamp.

## Script
Current: v3 (308 words) in `future-library.script.txt`; pictures table in
`skills/town-story-engine/scripts/future_library.md`. Title options: Overdue, Due at Six, Spoiler Alert.

## Built (2026-11-30)
- Set `library` + `library_night` (`bounce/render/setlib/library.py`): back-wall shelves (own cutaway), front desk
  (surface `front_desk`), reading tables (`table_l`, `table_r`, seats `table_l1/2`, `table_r1/2` facing camera),
  shelf aisles at x 12.5/16 ("last shelf"), signs QUIET PLEASE / SHHH! / DUE DATES MATTER / RETURNS, wall clock pad
  at (-1.3, -13.7, 8.4). Night: moonlight, desk lamp, exit sign. Test sheet `future-library_set_v1.jpg`.
- Props (`proplib.py`/`propinfo.py`): book, book_leo, book_glow, book_open, page_jax, page_pizza, page_leo,
  book_blank, banana, banana_peel, umbrella, clock_515/540/559/600 (place at pos z = centre - 1.6), bookcase (tip
  with path pitch), due_stamp. Text faces +y, reads correctly. Test scene `bounce/scenes/libtest.py`.
- Characters: `misshush` (grandma hair + glasses, principal suit), `teacher_f` (nora hair, teacher shirt/tie).
  Built by mixing body.png regions (new_character.py needs a Windows Roblox install). Sheet `future-library_cast_v1.jpg`.
- Cast plan: Leo = red, Jax = jax, Mom = mom, teacher = teacher_f, Miss Hush = misshush.

## Voice and staging (2026-11-30)
- Voice: Kokoro am_adam, pitch 1.35, `--target 67` -> 67.0 s, 308 words, 4.6 words/s, longest pause 0.23 s.
- plan.json: generated by `story-production/stories/future_library_plan.py` (44 beats, captions caps_high).
  Rerun it in a fresh container, then `python make_video.py check future_library`.
- check: 0 problems. Picture waivers shown to the user: pizza (read off the page), fell (the book falls), hands
  (handover), table (set's reading table), hugged (hold pose), give (spoken).
- Cast: leo=red, jax=jax, mom=mom, teacher=teacher_f, hush=misshush.

## Preview reviews (2026-11-30)
- PC preview 1: framing problems in beats 0, 1, 2, 5, 6, 8, 10, 12, 18, 19, 26, 29, 30, 33, 41; night too dark.
  Fixed in `5a87572` (shots, new look `lib_night`).
- PC preview 2: still wrong 0 (Jax's hoodie in front, close shot saw only the book's top), 18 (camera under the bed),
  41 (chair backs; both tables were one occluder). Fixed: actors moved, book lands by the bed, one occluder per
  table, side view of the callback fall. Verified with cloud test renders (`future-library_fix_beats_0_41.jpg`).
- Quick 1080 upscale of preview 2 on the PC: `bounce/clips/future_library/out_1080_quick.mp4` (not the final).

## Done
- 2026-11-30: cloud HQ render 720x1280, samples 12, 4 jobs: about 5.3 h of render time, then lanczos upscale to 1080x1920 (crf 17). Sent to user.
  Cloud container shuts down when idle: keep a Bash background waiter running (re-arm every 2 h) and resume with `--segs`.
- 2026-11-30: cloud render 360x640, samples 4, 4 jobs: 76 min for 67 s. Sent to user's phone (all fixes in).
- Blender 5.3 (`bpy`) set up headless in the cloud session; engine `setup_check` passes; Kokoro voice installed
  and set to am_adam, speed 1.2, pitch 1.35.

## Open issues
- Cloud render pace: ~7.5 s per frame at 540x960 with 4 jobs (demo). 67 s preview ~3 h here; final 1080x1920
  likely 10+ h here. Final render should run on the user's PC.
- To build before staging: library set, props book/book_glowing (page text, blank swap)/banana/umbrella,
  bookcase tip-over, Miss Hush character. Check: dropping props with height, door swing, throw.

## Next step
- Review preview contact sheets, fix, then final render (PC recommended: 1080x1920 is ~4x the pixels).
