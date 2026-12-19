@echo off
setlocal
cd /d "%~dp0"
if not exist 09_Cache mkdir 09_Cache
set "TEMP=%CD%\09_Cache"
set "TMP=%TEMP%"
set "CUDA_CACHE_PATH=%TEMP%"
set "PIP_CACHE_DIR=%TEMP%\pip"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "DO_NOT_TRACK=1"
set "PYTHONUTF8=1"
set "PY=09_Cache\venv\Scripts\python.exe"
if not exist "%PY%" (
 python -m venv 09_Cache\venv || goto error
 "%PY%" -m pip install --only-binary=:all: -r requirements.lock || goto error
)
"%PY%" 08_Reusable_Tools\studio.py %*
if errorlevel 1 goto error
exit /b 0
:error
echo Studio stopped. See RESUME.md for recovery.
pause
exit /b 1
