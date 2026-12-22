@echo off
cd /d "%~dp0"
echo Checking MARVEL AI local setup...
echo.
python main.py --status
echo.
pause
