# ALBERT · რა მოხდებოდა, დროის გაჩერება რომ შეგეძლოს?

An original 88.400-second fictional short. The supplied Georgian voice sets the pace throughout. The reference MP4 provided under a different filename was inspected for shape, staging, palette and type. No pictures or sound from that file are embedded.

## Open and resume
Use the studio root on D as the working directory. Open Episodes/003/ALBERT.cmd to play the final film, preview selected shots or resume rendering. Previous episodes have separate outputs. The video and editable scene artwork live locally. No external voice, generation or hosting service is needed.

| Time | Picture |
| --- | --- |
| 0–6.02 | Morning light. Albert wakes up, raises a hand and snaps. A ripple spreads past the clock and window. |
| 6.02–12.88 | Suspended flight, street traffic, coffee drops. |
| 12.88–22.96 | Walking through the frozen avenue, reading against a stopped clock. |
| 22.96–27.43 | Pull up over the roadway as Albert relaxes. |
| 27.43–37.38 | A greeting receives no reply. The friend holds a smile under the orange cap. |
| 37.38–55.16 | Silent radio, receding street, two untouched cups and diary marks against the watch. |
| 55.16–64.68 | Rooftop climb and decision. The second snap restores the scene clock. |
| 64.68–70.45 | Resume the flight, finish the pour and return to the street. |
| 70.45–88.40 | The friend continues speaking. Albert smiles. The book first read alone is shared at sunset. |

## Editing
- paint.py defines 540 × 960 stage coordinates, color washes, paper texture and the cached vector layers. cast.py adapts the existing expression channels to the purple 2D mascot in this reference. city.py animates local clocks and independently moving depth layers. morning.py and evening.py contain the acting and blocking. film.py holds cuts, transitions, caption rendering and the closing signature.
- script.txt transcribes the supplied recording. The timestamps and vertical bars mark phrase starts and caption breaks. timing.json holds local Georgian MFA alignments. ALBERT_KA.srt exports the same words for editing. Reuse this timing for the current take. The final question follows the spelling in the supplied brief. Albert acts through gestures and expression during voiceover.
- The local source MP3, 48 kHz raw voice, piano, effects, premix and mix are in 05_Audio/Albert/E03. Edit sound.py to change the original score or effects. The script expects the unshortened 48 kHz mono decode of the original MP3 as raw.wav. It does not alter that file. Use the local Georgian bold font and license in 03_Assets/fonts.
- Run with 09_Cache/venv/Scripts/python.exe. In addition to the studio lock, 09_Cache/e03/lib contains the packages pinned in drawing-requirements.txt. Additional local tools are FFmpeg, FFprobe and NVENC. Only initial alignment used the existing Georgian MFA models.
- preview.py accepts any times in seconds. build.py clips tests nine short motion sequences. build.py master uses four workers and writes completed three-second intermediates under 09_Cache/e03 by artwork signature. Reuse them for a new audio mux. A source change creates a new cache. The last take is shorter. Do not run simultaneous masters.
- Run 08_Reusable_Tools/verify.py 07_Final_Videos/ALBERT_STOP_TIME.mp4 --fps30 followed by Episodes/003/audit.py. Verification checks both streams, creates a phone copy from the master, tests timing and extracts frames from all 19 shots in 06_Previews/E03/delivery.jpg. The local receipts are in 13_Quality_Control.

