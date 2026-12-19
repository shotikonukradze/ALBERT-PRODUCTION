# ALBERT · The Vanishing City, Part 2

This fictional continuation begins on the closed brass handle of episode 004. The edit uses the owner's single 123.120-second Georgian take at its recorded speed. The closing impact is at 122.89 s. The last half second is silent black. The shot list is in film.py. The illustrated notebook and comparison cover use 2023 and 2026 to show the three-year difference.

## Local sources

- 05_Audio/Albert/E05 contains the private source MP3, decoded raw WAV, piano, foley, premix and mix. Keep the isolated recording local. The call at 28.28–30.47 s is the original take with three filtered reflections and a deep music dip.
- script.txt contains the spoken text and caption breaks. timing.json holds 275 aligned words, 1545 phone intervals and 75 cue groups. ALBERT_KA.srt is the caption sidecar. The MP4 already includes captions.
- stage.py draws the opening, door, night run and footsteps. lost.py controls the window silhouette, park, three lamp strikes and returning streets. journal.py stages the interior, notebook and closing door.
- The episode imports the existing 003 actor and scenery and 004 house, mother, lamp, bedroom, door and notebook desk art. The score uses the same local synthesizer with a new arrangement. inventory.json records local dependencies.

## Resume from the studio root

```powershell
$py = '09_Cache/venv/Scripts/python.exe'
& $py Episodes/005/build.py master
& $py Episodes/005/check.py
```

Build resumes completed segments in 09_Cache/e05. The current cache key covers episode-specific picture sources and alignment. Use a fresh key if changing shared artwork. Archive the existing master or change its name before a revision. Run sound.py only when changing the score or effects. The original MFA alignment and source stems are already saved.

The master is 07_Final_Videos/ALBERT_VANISHING_CITY_PART_2.mp4. The full-decode check writes a receipt and contact sheet in 13_Quality_Control, then passes the finished master to the existing mobile exporter.
