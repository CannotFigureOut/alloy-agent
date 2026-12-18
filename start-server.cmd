@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Missing .venv\Scripts\python.exe
  exit /b 1
)
".venv\Scripts\python.exe" ".tools\neo4j_control.py" start
if errorlevel 1 exit /b %errorlevel%
".venv\Scripts\python.exe" server_control.py start
exit /b %errorlevel%
