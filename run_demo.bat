@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Environnement virtuel introuvable. Executez d'abord les commandes du README.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m uvicorn main:app --reload
