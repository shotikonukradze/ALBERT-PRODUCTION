# ALBERT production studio

Private Windows handoff for Claude Code. Open [HANDOFF.md](HANDOFF.md) for the six original films and pipeline map. Read [STYLE_GUIDE.md](STYLE_GUIDE.md) before changing shots. [CLAUDE.md](CLAUDE.md) and [AGENTS.md](AGENTS.md) are the current instructions.

## Setup on the existing PC

The migration checkout already exists at `D:\ALBERT-PRODUCTION`. Run these commands in PowerShell.

```powershell
Set-Location D:\ALBERT-PRODUCTION
.\SETUP.cmd
.\ALBERT.cmd verify
```

Setup already runs verify, so the last line is only for later checks. For a fresh checkout, authenticate Git for the private repository and run the following in a directory where the destination does not exist.

```powershell
git clone https://github.com/shotikonukradze/ALBERT-PRODUCTION.git D:\ALBERT-PRODUCTION
Set-Location D:\ALBERT-PRODUCTION
.\SETUP.cmd
```

Setup first checks the checkout environment and then the matching venv and Skia directory under D:\Astra_Animation_Studio\09_Cache. It does not modify those installations. If the Python packages are absent, setup creates an isolated 09_Cache\venv on D: and installs pinned binary wheels. Work and temporary files stay on D:. The original launcher ASTRA.cmd is preserved for historical jobs. Use ALBERT.cmd for this handoff.

**Workstation dependencies**

- Windows x64, CPython 3.12.3, pip 24.0. The six core pins are in requirements.lock. skia-python 144.1 and pybind11 3.1.0 are in Episodes/003/drawing-requirements.txt. The original site directory is 09_Cache/e03/lib in the old studio.
- FFmpeg and FFprobe 9.1-full_build-www.gyan.dev on PATH. The original build uses libx264 for lossless intermediate segments, h264_nvenc for the final picture and AAC audio. The source workstation has an NVIDIA GeForce RTX 2050, driver 617.42. A compatible NVIDIA encoder is needed for the original illustrated master command. The 3D branch also needs an OpenGL context.
- Montreal Forced Aligner 3.4.5 and its 216-package Windows environment live under D:\DataLabTools\envs\mfa. The georgian_cv dictionary and acoustic model live under D:\DataLabTools\mfa\pretrained_models. TOOLS.json pins the exact local hashes. External tool binaries and models are machine prerequisites. Setup verifies them without downloading executables or voice models. Preserve these files and the old studio if moving machines.
- To recover a missing environment on another D: machine, provision the same Python, NVIDIA driver and FFmpeg build. With Miniforge and conda-forge available, use `conda create -p D:\DataLabTools\envs\mfa -c conda-forge --file mfa-win64.lock` in a fresh prefix. Restore the two model files in TOOLS.json from the approved workstation. Verify the hashes before production. The original workstation is the tested target. Recovery on another system depends on those external packages and models.

`verify` performs no renders. It checks archived bytes, Python pins, imports, tools, known file references, captions, episode configuration, the template in memory and release receipts. It restores small alignment JSON inputs under the ignored cache. `ALBERT.cmd originals` additionally compares the checkout and master files against the original D: installation. If the original root moved, set the ALBERT_ORIGINAL environment variable before running the launcher.

## Create one illustrated episode with Claude Code

The user supplies a UTF-8 script, one complete recorded take and UTF-8 scene directions. Give those three paths to Claude. **Claude authors new shots and cues.** The launcher handles the existing technical pipeline. The following uses 007 as the next available ID. Pick a new ID for each subsequent job.

```powershell
.\ALBERT.cmd new 007 "D:\Inputs\script.txt" "D:\Inputs\voice.mp3" "D:\Inputs\directions.md"
```

1. New copies the source audio to ignored 05_Audio/Albert/E07, decodes a 48 kHz mono working WAV once and creates Episodes/007. The default timeline rounds up to 60 fps, adds 0.1 s of safety after the recording and 0.5 s of black. Adjust the timeline before production to match an explicit ending. Keep build.py, check.py, sound.py and episode.json consistent.
2. Claude listens for phrase boundaries and fills phrases.txt as described in [the template](12_Templates/illustrated/README.md). Use the installed FFmpeg silencedetect to find candidate gaps. Timing comes from the actual spoken words. Preserve the wording and punctuation.

```powershell
.\ALBERT.cmd align 007
```

3. Author the shot functions in scenes.py, emotion, movement, camera and transitions. Set the ordered shots list, emphasis words and any occlusions. Edit the event section of sound.py. The starter includes the existing score instruments and a quiet pad. Use the MFA timing and the supplied directions for events. The template rejects empty staging.
4. Run the preview once. Inspect 06_Previews/E07/sheet.jpg. Correct geometry, gaze, caption placement, timing and lighting. The master command mixes the audio, resumes cached shots, muxes, verifies and derives the phone preview.

```powershell
.\ALBERT.cmd preview 007
.\ALBERT.cmd render 007
```

Outputs are `07_Final_Videos/ALBERT_007.mp4`, `06_Previews/ALBERT_007_Mobile_720p.mp4`, the SRT and receipts under 13_Quality_Control. The master is 1080 × 1920, 60 fps, H.264, BT.709, yuv420p, AAC stereo at 48 kHz and faststart. The phone copy is a separate FFmpeg derivative below 15 MB. To check an existing output use `ALBERT.cmd check 007`. A completed master is never overwritten by the wrapper. Interrupted picture renders reuse successful source-keyed segments. For a mix audition use `ALBERT.cmd mix 007` before rendering.

## Recover an archived episode

Prefer the linked original release for playback. Do not render it just to test setup. For a deliberate rebuild in a separate clean checkout, run `ALBERT.cmd restore 006` then `ALBERT.cmd render 006`. Substitute the relevant ID. Restore checks local audio hashes before copying. For 001 it also restores the exact Saturn parents needed by the V3 finishing pass. The 002 build uses its original 3D entry point. For 003 the archived source is 30 fps. 004–006 keep their exact silent endings. Rechecking or rebuilding old projects writes receipts and contact sheets, so do this in a disposable checkout.

Keep original voice recordings, caches, old backups and all credentials out of Git. The large masters are release assets, outside the Git tree. Use only a private destination and explicit authorization for new uploads.

