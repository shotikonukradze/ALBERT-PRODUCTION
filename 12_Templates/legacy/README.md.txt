# WonderLoop • Astra Animation Studio

**The Ring Detective** follows Albert through his magnifying glass into Saturn’s icy rings. A race between two particles sets up the bigger mystery of a clear lane and its tiny keeper, Pan.

[Play the 60-second episode](07_Final_Videos/FINAL_VIDEO.mp4) · [Albert sheet](03_Assets/Albert/ALBERT_SHEET.png) · [Storyboard](02_Scripts/STORYBOARD.md) · [Timed Georgian](02_Scripts/001_KA.srt) · [QA](13_Quality_Control/QA_REPORT.md)

## Windows
Double-click ASTRA.cmd. Choose 1 to watch, 2 to start a new story with a short prompt in an interactive Codex session, 3 to rebuild the first episode, 4 to mix a supplied recording, 5 to verify or 6 to render the character sheet. New topics require Codex to write and check bespoke staging. Only a ChatGPT-authenticated session is launched. A local brief is retained if Codex is unavailable. Subscription usage limits apply.

The delivered master has Georgian captions, original music and effects. There is no speech. For narration, record against the SRT, keep the opening at time zero, export a 60 s 48 kHz file to 05_Audio/Voice.wav and use option 4. This produces a separate VO master. Review the Georgian reading before release.

The editable project is Python and GLSL. Assets are parametric. See [pipeline](PRODUCTION_PIPELINE.md), [skills](SKILLS.md), [identity](03_Assets/Albert/ALBERT_STYLE_GUIDE.md), [resume](RESUME.md) and [research](11_Research/SATURN.md). Original media, private artwork, previews, WAVs and masters stay local. The source repository contains the rig, procedural scenes, typography, scripts and generation instructions. Use [manifest](ASSET_MANIFEST.json) for local media recovery. No public publication.

## Studio 1.1
[Watch Saturn V2](07_Final_Videos/FINAL_VIDEO_V2.mp4) · [Georgian script](02_Scripts/NARRATION_KA_V2.txt) · [Timed cues](02_Scripts/001_v2_KA.srt) · [Shot plan](02_Scripts/STORYBOARD_V2.md) · [Review](13_Quality_Control/QA_V2.md)

ASTRA.cmd option 7 plays the revised film. Option 8 resumes and verifies it from the original. Options 1 and 3–5 still address V1. Option 2 automatically includes the current voice, pacing, character and camera guides for the next story.

## Phone previews
Every master that passes verify.py gets a companion in 06_Previews named after the master with the suffix _Mobile_720p.mp4. [Watch Saturn V2 on mobile](06_Previews/FINAL_VIDEO_V2_Mobile_720p.mp4). For a fresh copy from an existing master, use the standalone command in PRODUCTION_PIPELINE.md.

## Saturn V3 · Georgian narration
[Full voiced master](07_Final_Videos/FINAL_VIDEO_V3_VOICED.mp4) · [Mobile copy](06_Previews/FINAL_VIDEO_V3_VOICED_Mobile_720p.mp4) · [Georgian captions](02_Scripts/001_v3_KA.srt) · [Voice QA](13_Quality_Control/QA_V3.md)

The earlier unvoiced versions remain available. ASTRA.cmd option 9 plays V3. The original recording and processed audio stay local. Follow the creator narration section of PRODUCTION_PIPELINE.md for subsequent episodes.
