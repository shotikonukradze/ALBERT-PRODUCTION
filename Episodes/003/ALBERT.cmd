@echo off
setlocal
cd /d "%~dp0..\.."
set "PY=09_Cache\venv\Scripts\python.exe"
set "TEMP=%CD%\09_Cache\e03"
set "TMP=%TEMP%"
set "PYTHONUTF8=1"
set "MASTER=07_Final_Videos\ALBERT_STOP_TIME.mp4"
echo ALBERT  /  STOP TIME
echo 1  Play film
echo 2  Play phone copy
echo 3  Render sample frames
echo 4  Resume build and verify
echo 5  Check existing master and phone copy
choice /c 12345 /n /m "Select 1 to 5  "
if errorlevel 5 goto verify
if errorlevel 4 goto build
if errorlevel 3 goto frames
if errorlevel 2 goto mobile
start "" "%MASTER%"
exit /b
:mobile
start "" "06_Previews\ALBERT_STOP_TIME_Mobile_720p.mp4"
exit /b
:frames
"%PY%" Episodes/003/preview.py 1 3.8 6.9 11.83 16.3 21.6 26 30 33 38.5 43 54 59.8 64.5 67.2 69.6 72 76 83 88 || goto error
start "" "06_Previews\E03\sheet.jpg"
exit /b
:build
if not exist "05_Audio\Albert\E03\mix.wav" "%PY%" Episodes/003/sound.py || goto error
"%PY%" Episodes/003/build.py master || goto error
:verify
"%PY%" 08_Reusable_Tools/verify.py "%MASTER%" --fps30 || goto error
"%PY%" Episodes/003/audit.py || goto error
echo Checks passed.
pause
exit /b
:error
echo Check the error above. Completed takes stay cached.
pause
exit /b 1
