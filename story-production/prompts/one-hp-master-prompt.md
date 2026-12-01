# Master prompt: "1 HP" Roblox story

Paste everything in the box below into Claude Code (or Antigravity) opened in the `Seavminhfwjelaa` repo on the PC.

```text
You are making a vertical "In this world..." Roblox-style story Short with the town-story-engine in this repo.
Branch: claude/fervent-darwin-devjt2 (pull first, never push to main). Work from skills/town-story-engine.

READ FIRST (in this order, don't skip):
1. story-production/handoff/ANTIGRAVITY.md  (repo, rules, commands, render times)
2. story-production/SYSTEM.md and story-production/MEMORY.md  (standing rules, used characters)
3. skills/town-story-engine/CLAUDE.md, bounce/STORY_PIPELINE.md, .claude/skills/town-story-scripts/SKILL.md
4. story-production/references/xenost-videos.md  (pace 4.6 words/s, ~1 cut per second, title = first sentence,
   ALL CAPS captions high on screen, question ending)

THE STORY (user's idea; keep every beat, tighten the wording into a spoken script):
In this world, every Roblox player spawns with a random amount of HP floating above their head, and if it hits
zero, your account gets deleted forever. Most players spawn with 10,000 HP; rich players buy extra hearts with
Robux to become invincible. When I spawned in, the whole lobby stopped and stared: above my head was a tiny,
flickering red "1 HP". Even a single drop of rain or a tiny trip could wipe me out. My own squad turned on me,
laughing and throwing snowballs to watch me panic. I ran into the Forbidden Obby to escape and got cornered on a
crumbling bridge above boiling lava. As the squad leader aimed a laser gun at me, I read the tiny glitch text
under my health bar: "1 HP Passive: reflects 100% of incoming damage times a thousand." He pulled the trigger,
the laser bounced off my chest, and his 50,000 HP vanished in one second. Now the whole server is begging to
join my team. Should I forgive them, or wipe the lobby?

STEP 1 - SKILL SELECTION REPORT (show it, then WAIT for my OK):
Concept/genre, emotions and look; skills used (skill: purpose: stages); skills excluded and why; extra
techniques; external software (Blender); references needed from me. Save it to
story-production/stories/one-hp.md (start from stories/_TEMPLATE.md).

STEP 2 - SCRIPT (show it, then WAIT for my OK):
- 60 seconds, about 270 words (count them). First person "I". First sentence 12 words or fewer, with the rule AND
  the consequence, e.g. "In this world, if your HP hits zero, your account is deleted."
- Something big moves in the first second (an HP bar hits 0 and a player poofs into pixels).
- Plant the passive early as a joke nobody reads (the "tiny glitch text" is visible but unread by ~15 s).
- Squad leader with a face; my squad turns on me by ~20 s; lava bridge by ~35 s; reveal at ~75%; action climax
  (laser reflects); end on the question "Should I forgive them, or wipe the lobby?" (no "comment below").
- Swearing is fine if I ask for it; keep the first 7 seconds clean.
- Score it on the town-story-scripts scorecard (15+/22) and show the score.

STEP 3 - CHARACTERS (all NEW; standing rule):
Brand-new names and new-looking characters, never anyone from MEMORY.md "Used characters" (Leo, Jax, Mom,
Miss Hush, the teacher, Ozzie, Wren, Coach Boulder, Trent, Kevin). Suggested: me = Nico (1 HP), squad leader =
Blaze (50,000 HP, rich, gold outfit), squad = Tikka and Rook, plus lobby extras. Build them with
bounce/tools/mix_avatar.py from a recipes file in story-production/stories/one_hp_cast.json; render a lineup
sheet and show me before staging. Add them to MEMORY.md "Used characters".

STEP 4 - SETS, PROPS, EFFECTS (build what's missing, test-render each, show me):
- Sets: "lobby" (bright Roblox spawn area: spawn pad, checkered floor, shop stall "HEARTS - 99 ROBUX"), and
  "lava_obby" (floating obby platforms, a crumbling bridge, glowing orange lava below, a "FORBIDDEN OBBY" sign).
  Follow bounce/render/setlib/gym.py and space.py as examples; add <set>.json metadata.
- HP bars over heads: use plan.json "signs" over each actor ("10,000 HP" green, "1 HP" small red, flicker by
  show/hide every few frames; "50,000 HP" gold over Blaze, dropping to "0 HP").
- Props: snowball (hand + thrown path), laser_gun (hand), heart (shop item), glitch_text (tiny text under my bar).
- Effects: laser beam (thin glowing box prop on a path that reverses), reflect flash, Blaze "deleted" = vanish
  with sparkle + glitch sfx, a raindrop gag early (one drop almost hits me).
- Verbs: walk/run/fall/point/hold/shock/launch/vanish already exist; add only what's missing (e.g. "throw").

STEP 5 - STAGING:
Write story-production/stories/one_hp_plan.py (generates bounce/clips/one_hp/plan.json, like
picked_last_plan.py): 35-45 beats, "captions": "caps_high", "avoid_extras" with every earlier character's
avatar, a new picture every ~1 s, every object/place/action a line names is on screen.
Commands:
  python make_video.py new one_hp --text "<approved script>"
  python make_video.py voice one_hp --target 60
  python ../../story-production/stories/one_hp_plan.py
  python make_video.py check one_hp      -> fix until "0 problem(s)"; show me any picture waivers
Test-render the hook, the lava bridge and the laser reflect at low res and look at the frames before the full render.

STEP 6 - RENDER (fast, full size):
  python bounce/tools/story_render.py bounce/clips/one_hp --res 1080x1920 --samples 8 --quality preview --jobs 4
Tell me the time per segment after the first few, then look at frames from the finished out.mp4 before telling
me it's done. Remind me to listen to the audio (you can't hear it).

RULES THE WHOLE TIME:
- Keep story-production/stories/one-hp.md and MEMORY.md updated; commit and push code and notes (never videos,
  bounce/clips/, keys.env or settings.json).
- Don't close my open Blender window. Never ask for passwords, keys or cookies.
- Cartoon peril only (no gore). "Account deleted" is shown as a pixel poof, not anything scary-real.
- Explain each step to me in one short line; I'm on Windows and not a coder.
```
