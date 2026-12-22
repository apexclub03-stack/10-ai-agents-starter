@echo off
cd /d "%~dp0"
echo Starting MARVEL AI Initiative (J.A.R.V.I.S.)...
echo.
python main.py --chat
if errorlevel 1 (
  echo.
  echo If Python was not found, install Python 3.10+ and try again.
  echo Make sure Ollama is running and a model is installed: ollama pull qwen3.5:4b
)
echo.
pause
