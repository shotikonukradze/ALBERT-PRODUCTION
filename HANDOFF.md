# Studio handoff

This is a file-preserving migration of the Windows working studio. Episode numbering in the studio includes the two science episodes. The Vanishing City parts are **004–006**. The next unused slot at handoff is **007**. No successor story has been authored.

## Release map

The private links require a signed-in account with access. RELEASES.json records original sizes and SHA-256 hashes. The six full-resolution films are independent of the separate ALBERT viewing repository.

| ID | Original MP4 | Runtime | FPS | Production source |
|---|---|---:|---:|---|
|001|[Saturn V3](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-001/FINAL_VIDEO_V3_VOICED.mp4)|60 s|60|Episodes/001*.json, 04_Animations, 08_Reusable_Tools/voice_finish.py|
|002|[Earth rotation](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-002/EP02_EARTH_ROTATION.mp4)|60 s|60|Episodes/002, ModernGL, procedural sets and NASA texture|
|003|[Stop Time](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-003/ALBERT_STOP_TIME.mp4)|88.4 s|30|Episodes/003, original illustrated master|
|004|[Vanishing City 1](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-004/ALBERT_VANISHING_HOUSES.mp4)|96 s|60|Episodes/004, street, family, school, notebook and door|
|005|[Vanishing City 2](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-005/ALBERT_VANISHING_CITY_PART_2.mp4)|124 s|60|Episodes/005, entrance, running, houses and journal|
|006|[Vanishing City 3](https://github.com/shotikonukradze/ALBERT-PRODUCTION/releases/download/episode-006/ALBERT_PART_3.mp4)|109.2 s|60|Episodes/006, photo, clock chamber and older Albert|

Part 3 ends with older Albert in a shaft of light, young Albert and Nika watching, then a silent cut. The photograph and note are dated 2023. Nika lived at number 7 and Albert at 8. Clock 8 hides the window into the mother's living room. The clock mechanism starts at 87.54 s in Part 3. See future.py, vault.py and the corresponding shot timers before staging any continuation.

## What actually runs

The current system is Python and Skia. Detail and movement are drawn at frame time. The artwork lives in code, including supporting characters, wardrobe and buildings. The older stack is ModernGL/GLSL. Both use the studio's FFmpeg tools. No Remotion project, browser renderer, ElevenLabs API or cloud renderer is needed to reproduce this studio. Do not convert the original projects.

- 003/paint.py, cast.py, city.py, morning.py and evening.py supply drawing, the cast, architecture and sky. 004/town.py, night.py, clues.py and finale.py add the recurring street, interiors and supporting cast. 005/stage.py, lost.py and journal.py add dialogue, doors and notebook art. 006 imports them and adds memory3.py, vault.py and future.py. The import order is intentional. Run each episode in its own Python process from the root.
- 03_Assets/Albert has the original model, sprite strip (original.png), character sheets, 3D rig, 50-control manifest and tests. Legacy cutouts and the scuba sheet are alternate references. The default illustrated outfit is in cast.py. The original font and license are in 03_Assets/fonts. Blue Marble provenance is in Episodes/002/RESEARCH.md.
- 08_Reusable_Tools contains camera curves, editing, narration, verification and mobile export. 04_Animations holds geometry and shaders. 02_Scripts, 11_Research, existing style documents, analysis and the six compact skills preserve editorial context.
- Each illustrated episode carries its own build, alignment, scoring, caption and review configuration. The template adapter derives entry points from 006 using the original renderer and mixer. It excludes 006's story-specific timeline and effect cues. New scripts remain ordinary editable Python files.
- Reference images and QA sheets are for visual comparison. The master release tags point to the preserved production snapshot. Use the main branch for the Claude launcher, template, current instructions and checks.

## Private and machine-local files

Keep the old root at `D:\Astra_Animation_Studio` read-only. `LOCAL_AUDIO.json` is the hash index for the 42 local audio files. `ALBERT.cmd restore 006` copies the requested matching files to the same relative paths in this checkout. The original takes are under 05_Audio/Albert, including 001_original.mp3, E02/narration.mp3 and E03–E06/source.mp3. The separate originals are never needed to *watch* the release masters. A new episode requires only its own supplied take. Do not try to isolate speech from a release.

Superseded Saturn V1/V2 and the compressed Stop Time delivery remain in the old 07_Final_Videos. The V3 finishing tool requires the exact V2 parent. Restore 001 checks and copies both parent MP4s. The old 10_Backups and 09_Cache are private recovery state. The third-party video reference stays local, with its analysis in 01_References. Transient frame and take caches regenerate. Episode alignment-source JSON files restore the original MFA tiers to cache during setup. Model binaries remain in D:\DataLabTools. See README.md for recovery.

Original source, working-tree-only episodes and authorized character art were copied into a fresh repository. No historical Git objects, account configuration or tokens were imported. SOURCE_FILES.json covers the frozen migration payload. Local-only audio paths, older per-episode receipts and ASSET_MANIFEST.json record historical state. The six preferred masters are identified by RELEASES.json.

