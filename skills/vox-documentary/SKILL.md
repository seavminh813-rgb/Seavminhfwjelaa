---
name: vox-documentary
description: Use when the user wants a Vox-style or "Vintage Dossier" documentary video (dark archival desk, typewriter labels, red pen and strings, living maps, gliding camera) about a true story such as a crime, incident, war origin, British Raj or 70s-90s event, e.g. "make a vox style documentary", "vintage dossier video", "documentary video about how WW2 started". Runs the staged Vintage Dossier pack (topics, research, length, script, asset list, build, changes) with Remotion.
---

# Vox-style documentary (Vintage Dossier pack)

The full pack lives in `pack/` next to this file. It is a self-contained project folder with its own `CLAUDE.md`,
`MASTER-PROMPT.md` (the contract), setup script, Remotion engine, tools and five sub-skills.

## Start

1. Copy the pack into a fresh working folder (never work inside the plugin folder):
   `cp -r <this skill's base directory>/pack ./dossier-studio` (Windows: `xcopy /E /I`). If `./dossier-studio`
   already exists with a `02-videos/_ledger.md`, reuse it so past topics are remembered.
2. From now on, every path is relative to that folder (the "pack root").
3. Read `MASTER-PROMPT.md` in full, then `CLAUDE.md`, and follow them exactly: one stage per turn, stop and wait for
   the user, build only after they say "start".
4. Run `bash 00-setup/setup.sh` once per new chat (idempotent).

## Sub-skills

They sit in `pack/.claude/skills/` and load on their own when a session is opened inside the copied folder. In this
session read them directly when the stage needs them:

| Stage | File |
|---|---|
| 1-5 topics, research, length, script, asset list | `.claude/skills/dossier-script/SKILL.md` |
| Voice trim and word alignment | `.claude/skills/dossier-voice-sync/SKILL.md` |
| Look, motion, camera, sound rules | `.claude/skills/dossier-style/SKILL.md` |
| Component catalogue and layout recipes | `.claude/skills/dossier-creative-toolkit/SKILL.md` |
| 7 build, mix, QA, render | `.claude/skills/dossier-pipeline/SKILL.md` |

## Rules carried from the pack

- Never claim to hear audio; ask the user to judge SFX levels.
- Never ship third-party footage or music; the user adds music themselves.
- Render time is about 5 x the video length; say the estimate at Stage 3.
- In a cloud session the folder is temporary: tell the user to download the MP4 at once.
