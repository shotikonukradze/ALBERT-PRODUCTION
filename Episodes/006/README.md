# ALBERT · The Vanishing City · Part 3

Episode 006 starts at the closed door of 005. Original fiction. The entire story and all dialogue come from one owner-supplied Georgian recording. Its 109.200 s clock is unchanged. Keep source.mp3 and the WAV stems private in 05_Audio/Albert/E06.

## Continuity and timing

- memory3.py imports the earlier ALBERT cast, rooms, house number, book and door. The dated photograph reprises the 2023 notebook entry. Three passages mark three attempts.
- vault.py builds the hall from the existing clock motif. The stopped clocks start together at 87.54 s. The taps on the glass are at 65.87, 66.14 and 66.49 s. The clock for number 8 conceals the view into the family room.
- future.py uses Albert’s existing head and facial animation. Silver temples, the long coat and pocket watch distinguish the older Albert in the beam of light.
- film.py owns camera cuts, grading and Georgian caption highlights. timing.json holds 233 aligned words, 1,325 phones and 63 subtitle cues. ALBERT_KA.srt accompanies the burned-in captions.
- sound.py creates the local piano, atmosphere, knock, paper, mechanism and bell stems. No voice synthesis or retiming. The picture cuts to black at 108.800 s for the final 24 frames.

## Resume

From D:/Astra_Animation_Studio use the following commands only if rebuilding or resuming. Existing completed image segments in 09_Cache/e06 are reused. Preserve the delivered master before revising it. Choose a new cache directory after edits to shared assets.

```powershell
$py = '09_Cache/venv/Scripts/python.exe'
& $py Episodes/006/build.py master
& $py Episodes/006/check.py
```

The master is 07_Final_Videos/ALBERT_PART_3.mp4. Check.py decodes the master, measures motion, audio and the ending, writes the receipt in 13_Quality_Control and runs the existing preview exporter. The supplied take, alignment and score are already saved.

