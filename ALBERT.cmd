@echo off
setlocal
cd /d "%~dp0"
if /i not "%CD:~0,2%"=="D:" (echo Run the studio from a D: checkout. & exit /b 1)
if not exist 09_Cache mkdir 09_Cache
set "TEMP=%CD%\09_Cache"
set "TMP=%TEMP%"
set "PIP_CACHE_DIR=%TEMP%\pip"
set "CUDA_CACHE_PATH=%TEMP%"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "DO_NOT_TRACK=1"
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONNOUSERSITE=1"
set "OPENBLAS_NUM_THREADS=1"
set "PYTHONPATH="
set "PY=%CD%\09_Cache\venv\Scripts\python.exe"
if not defined ALBERT_ORIGINAL set "ALBERT_ORIGINAL=D:\Astra_Animation_Studio"
if not exist "%PY%" if exist "%ALBERT_ORIGINAL%\09_Cache\venv\Scripts\python.exe" set "PY=%ALBERT_ORIGINAL%\09_Cache\venv\Scripts\python.exe"
if exist "%ALBERT_ORIGINAL%\09_Cache\e03\lib\skia.cp312-win_amd64.pyd" set "PYTHONPATH=%ALBERT_ORIGINAL%\09_Cache\e03\lib"
if /i "%~1"=="setup" (
 if not exist "%PY%" (
  py -3.12 -m venv 09_Cache\venv || exit /b 1
 )
 "%PY%" -B production.py dependencies
 if errorlevel 1 (
  if not exist 09_Cache\venv\Scripts\python.exe py -3.12 -m venv 09_Cache\venv
  if not exist 09_Cache\venv\Scripts\python.exe exit /b 1
  09_Cache\venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.lock -r Episodes\003\drawing-requirements.txt || exit /b 1
  09_Cache\venv\Scripts\python.exe -B production.py verify
  exit /b
 )
 "%PY%" -B production.py verify
 exit /b
)
if not exist "%PY%" (echo Run SETUP.cmd first. & exit /b 1)
"%PY%" -B production.py %*
exit /b %errorlevel%
