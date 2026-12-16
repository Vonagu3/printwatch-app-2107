@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python run.py %*
) else (
  py -3.12 run.py %*
)
if errorlevel 1 (
  echo Check Python 3.12 and Tkinter. Try: py -3.12 -m tkinter
  if "%~1"=="" pause
  exit /b 1
)
