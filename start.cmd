@echo off
cd /d "%~dp0"
set "PYTHON="
if exist "%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" set "PYTHON=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if not defined PYTHON set "PYTHON=python"
"%PYTHON%" analyze.py
if errorlevel 1 goto end
start "" "output\charts.html"
start "" http://127.0.0.1:8765
"%PYTHON%" main.py
:end
pause
