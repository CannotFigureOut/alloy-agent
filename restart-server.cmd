@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" ".tools\neo4j_control.py" start
if errorlevel 1 exit /b %errorlevel%
".venv\Scripts\python.exe" server_control.py restart
exit /b %errorlevel%
