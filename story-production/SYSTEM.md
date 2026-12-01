# Story production system (standing rule, set by the user 2026-11-29)

Read this, `SKILL_LIBRARY.md` and `MEMORY.md` at the start of every story session. Do not start a story until the
user gives its concept.

## The rule

The skill library is a production team. Each story gets its own team. There is no fixed combination.

1. **Analyse the story first:** subject, genre, target emotions, visual style and atmosphere, characters and
   movement, scenes, environments and camera, production risks.
2. **Pick skills from the real library** (`SKILL_LIBRARY.md`). Read each picked skill's instructions before use.
   - Use every skill that genuinely helps. Never force one that does not fit.
   - Do not reuse the last story's set by habit. Do not skip a skill just because it was unused before.
   - Exactly one render engine per story; craft skills and notes layer on top of it.
3. **Skill Selection Report before production** (in chat, and saved to `stories/<slug>.md`):
   - Story concept and genre
   - Recommended skills: what each one practically does for this story
   - Which production stage uses each skill
   - Skills deliberately excluded, and why
   - Extra techniques recommended for this story
   - **External software:** Blender or other programs needed? Which parts, why. Or "none".
   - **References:** exactly which screenshots, images, videos, files or recordings the user must provide. Or "none".
4. **Apply the skills during production,** not only in the plan. Re-open a skill's instructions when its stage
   arrives (script, characters, staging, voice, camera, sound, render, QA).
5. **Add own ideas** only where they improve this story: originality, hook, retention, emotion, transitions,
   expressions and movement, visual storytelling, animation, sound, ending. No complexity for its own sake.
6. **Keep memory current** in `MEMORY.md` and `stories/<slug>.md` during production, not only at the end:
   concept and approved decisions, chosen skills and purpose, script and scene breakdown, characters,
   animation and camera decisions, asset and file locations, external software, done work, open issues, fixes,
   next steps. Commit and push after each approved stage (cloud containers are temporary).

## Standing facts
- Claude cannot hear audio: the user judges voice, music and SFX levels.
- The user's own script is used word for word.
- Each engine's stage gates (user approves each step) stay in force.

## Standing rule: fresh characters every story (user, 2026-12-01)
Every new story gets completely new character names and new-looking characters (new avatar mixes, not a reused
avatar folder under a new name). Never repeat a name or a character from an earlier story. Exception: a direct
sequel, the same connected storyline, or the user explicitly asks for a returning character.
Before naming anyone, check `MEMORY.md` > "Used characters" and add the new ones there.
