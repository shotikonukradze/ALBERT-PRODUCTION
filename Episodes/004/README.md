# ALBERT 004 · ქალაქი, სადაც ყოველ ღამე ერთი სახლი ქრება

The city where one house disappears every night. Original fiction. The creator's Georgian take sets the clock. The 94.960 s recording plays continuously with 1.040 s of tail. The camera holds on the closed door after the final word and cuts to black on frame 5729 (zero based).

## Edit from the studio root

- Keep the local source take and 48 kHz decode in `05_Audio/Albert/E04`. Never upload those files. `script.txt`, `timing.json` and `ALBERT_KA.srt` carry the 29 lines, word and phone alignment and 50 subtitle cues. Captions are also in the picture. Use the saved timings unless the take changes.
- `film.py` controls shots, transitions and Georgian type. `town.py` shares the street, lamps, mother, Nika, park and both numbered houses. `night.py` controls the curtain, bedroom, lock and lamp sequences. `clues.py` handles the school, photograph and miniature map. `finale.py` handles the knocks, pursuit, restraint and unbroken last push. `dial.py` adapts the original clock for midnight.
- The visual dependency is the existing illustrated actor, scenery and drawing stack in Episodes/003 with the studio's cinematic and Albert acting modules. The supplied compressed reference was used for comparison only. No footage from the previous episode is composited here.
- Run the following commands individually in PowerShell as needed. Each final build reuses completed lossless segments in `09_Cache/e04`. Choose a new master name before making revisions to keep this delivery.

```powershell
$py = '09_Cache/venv/Scripts/python.exe'
& $py Episodes/004/look.py
& $py Episodes/004/sound.py
& $py Episodes/004/build.py master
& $py Episodes/004/check.py
```

The sound script creates the original piano and foley stems, ducks them against the local narration and masters the mix. The studio verifier in check.py permits the deliberate closing black hold. It decodes the master, measures loudness and true peak, writes receipts and a sheet in 13_Quality_Control and invokes the existing mobile exporter. The master is `07_Final_Videos/ALBERT_VANISHING_HOUSES.mp4`.

## Dramatic timing

| Seconds | Action |
|---|---|
| 0–12.59 | Shutters and lock, then a noise by the window |
| 12.59–37.60 | Five lamps extinguish. Nika waves at no. 7. Mother draws the curtains |
| 37.60–50.65 | A park fills the same space and a passerby does not recognize Nika |
| 50.65–56.48 | Empty desk marks and the missing pupil in the photo |
| 56.48–67.26 | The old map reveals seven replacements |
| 67.26–78.56 | Waiting for midnight. The last light marks no. 8 |
| 78.56–90.08 | Three knocks, Nika calls, Mother catches Albert |
| 90.08–96 | Push toward brass handle, whisper, silence, black |

