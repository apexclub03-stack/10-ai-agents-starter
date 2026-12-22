@echo off
cd /d "%~dp0"
echo Starting MARVEL AI Web UI...
echo Open: http://127.0.0.1:8000
echo.
python web_app.py
if errorlevel 1 (
  echo.
  echo If Python was not found, install Python 3.10+ and try again.
  echo Make sure Ollama is running and a model is installed: ollama pull qwen3.5:4b
)
echo.
pause
