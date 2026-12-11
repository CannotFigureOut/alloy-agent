@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" server_control.py stop
set APP_EXIT=%errorlevel%
".venv\Scripts\python.exe" ".tools\neo4j_control.py" stop
if not "%APP_EXIT%"=="0" exit /b %APP_EXIT%
exit /b %errorlevel%
