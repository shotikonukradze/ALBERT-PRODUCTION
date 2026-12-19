# ALBERT for Claude Code

@AGENTS.md

This is the production checkout. Work from the repository root on D:. Use the supplied Georgian script, one recorded performance and the scene directions. Read STYLE_GUIDE.md, then the relevant parts of HANDOFF.md. Inspect the last few moments of the preceding master or its QA sheet if continuity matters. Read an individual skill from .agents/skills only at the stage where it helps.

1. Run `SETUP.cmd` on first use. It verifies the established environment without drawing. Use the next unused three-digit ID starting at 007. Follow README.md. Leave D:\Astra_Animation_Studio and existing releases intact.
2. Use `ALBERT.cmd new` with the ID and the three supplied files. Determine phrase boundaries from the recording. Keep the original text and punctuation. Split captions with spaced vertical bars. Run `align` once and work from timing.json, including breaths and held reactions.
3. Author the new staging in the generated scenes.py and cue the score in its sound.py. The template deliberately refuses empty staging. Use the imported cast and sets directly. Do not build an alternate renderer. Use the previous hero's final pose, prop state, lighting and camera direction at the first frame of a direct continuation.
4. Run one small preview sheet, check cues and the most important movement, fix the actual issues and render once. Resume partial builds from cached segments. Report the master, mobile derivative and QA paths. Keep source-only changes in Git. Require explicit authorization before releasing a new master.

Do not use ASTRA.cmd option 2 here. That legacy option invokes a different assistant. Claude Code can author the scenes and use ALBERT.cmd directly.

