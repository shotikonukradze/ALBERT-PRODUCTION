# Pipeline
Python 3.12, ModernGL, glcontext, NumPy, Pillow, SciPy, PyYAML for skill checks. requirements.lock pins the environment. Existing FFmpeg with h264_nvenc and FFprobe on PATH. The adapter chosen for WGL was AMD Radeon Graphics. NVENC used the RTX 2050. 4× multisampled geometry resolves to RGBA followed by lens distortion, radial motion softening, light streaks, grain, grading and captions. A seeded fractal sky atlas is built in 09_Cache. No cloud rendering, remote generation, telemetry plugins, frame interpolation or still-image warping.

## Inputs
Episodes/001.json supplies seed, accent, duration in integer seconds, module and [start,end,Georgian,action] rows. Edit the Python shot module for choreography. Screen position uses a 9:16 perspective gate, camera at (0,0,6) looking down −Z. Frame n is evaluated at n/60. Independent depth layers, parametric meshes, instanced moving ice and analytic planet/ring intersections share the gate. See 04_Animations/transitions.py for optical pass, eclipse, orbital timing, easing and projection functions. The actual portal samples a second perspective render. 05_Audio/score.py defines the score and cues.

## Process
Use ASTRA.cmd or run these from the project root with 09_Cache/venv/Scripts/python.exe as python.

    python 04_Animations/sheet.py
    python 04_Animations/render.py still --times 1 9.8 16 22 35 40 51 59 --name shot
    python 04_Animations/render.py preview --times 9 11 --width 360 --fps 60 --name crossing
    python 04_Animations/render.py master
    python 05_Audio/score.py
    python 08_Reusable_Tools/mux.py
    python 08_Reusable_Tools/verify.py

Master supports --clean for a caption-free picture. Muxing again replaces the default delivery, so name alternate versions separately. --voice on mux.py expects a timed Voice.wav and writes FINAL_VIDEO_VO.mp4 with the bed reduced by 8 dB. Never upload recordings. Review pronunciation before release.

## Delivery
Five-second sections are closed and renamed only after successful encoding. A content fingerprint includes the scene sources, rig, episode and sampling options. Keep the installed dependencies and fonts stable. When replacing a font or changing renderer versions, start with an empty *new* cache directory. Verify the result with a complete picture and audio decode. Preserve the existing final while editing other episodes. Exact pixel values can vary by graphics driver.

## V1.1 revisions
Run ASTRA.cmd option 8 to resume the revised Saturn cut or use 08_Reusable_Tools/saturn_v2.py preview for a proof. The standalone master command uses the original MP4 hash in 13_Quality_Control/FINAL_VIDEO.json, with keyframes at 12 and 29 seconds. It checks matching captions, copies frames 720–1739 and all original AAC packets, then renders changed ranges with their own fingerprints in 09_Cache/saturn-v2. Output is FINAL_VIDEO_V2.mp4. The original renderer and its V1 fingerprint remain intact. If future edits affect a copy interval, revise its boundaries and validation before assembling. Run verify.py with the revised master path explicitly.

## Automatic mobile delivery
Master verification now calls 08_Reusable_Tools/mobile.py. FFmpeg analyzes and compresses the finished MP4 with two-pass x264 and a duration-based bitrate budget. It writes an Android-compatible fast-start MP4 with 720 × 1280, 30 fps, yuv420p and 48 kHz stereo AAC. Only previews under 15,000,000 bytes that pass the duration, format and full decode checks reach 06_Previews. The script checks the master hash before and after export. Subsequent runs reuse a verified preview when the master, preset and output hashes match.

For a standalone retry from the studio root run `09_Cache\venv\Scripts\python.exe 08_Reusable_Tools\mobile.py 07_Final_Videos\FINAL_VIDEO_V2.mp4`. Replace the input with the finished episode path. Scratch files stay on D. Do not rerun the 3D renderer for this step.

## Creator narration · Saturn V3
1. Store the approved unedited recording under 05_Audio/Albert/001_original.mp3. This directory and local backups are excluded from Git. For future stories use a new ID, take and output path. There is no voice model.
2. Audition in Georgian. Use FFmpeg silencedetect with n=-39dB and d=0.105 as suggestions. Confirm the starts, tails, punctuation and breaths by ear. In Episodes/001_v3_sync.json each row is source onset, source offset, destination onset in seconds and caption text. Use the actual spoken phrases. Position the main reveal and closing question first. Preserve the original interword timing. Divide neighboring phrases in the middle of a quiet break.
3. Run 08_Reusable_Tools/narration.py then check_voice.py under the studio interpreter. For a new episode call narration.process with its own configuration, source, music, effects, stem folder and SRT path. The raw stem preserves every sample after the standard 48 kHz decode. Only silence is inserted. Tighten phrase gain, high-pass at 67 Hz and soften strong peaks in the processed stem. Reduce the music by an additional 9.5 dB during speech. Keep every effect on its original timeline with gentler attenuation. Aim for −16 LUFS and −2 dBTP before AAC. Audition and check peaks after encoding.
4. Captions begin about 90 ms before speech and close within 0.26 s of phrase end. Prefer a clean base for future edits. Saturn V2 already has baked captions. voice_finish.py --proof tests only the affected strip against the original timeline. The command without flags uses the original V2 master as the base, composites the corrected band only where captions differ and caches that picture for remixing. The camera, rig and animation curves are unchanged. The V3 file is separate. The normal verifier decodes the result and exports the phone copy.
5. Keep the source recording and masters local. Only share a finished derivative when explicitly authorized. Never assume that sharing approval carries forward to another episode.

## Version 2
Launcher options A and B play Episode 02 and its phone copy. C resumes the production. Option 2 includes the 50-control acting system for new episodes. Use Episodes/002/README.md for timing files, transitions and scene layout. Load the verified voice clock once and use acting.Speech for visible dialogue. Render only the master. verify.py runs mobile.py against that master. The Episode 02 phone receipt ends in _MOBILE.json.
