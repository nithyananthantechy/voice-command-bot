@echo off
chcp 65001 >nul
color 0A
echo ╔══════════════════════════════════════════╗
echo ║   VOICE COMMANDER BOT - BUILD EXE       ║
echo ╚══════════════════════════════════════════╝
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Install from python.org
    pause
    exit /b 1
)

REM Install PyInstaller
echo [1/4] Installing PyInstaller...
pip install pyinstaller -q

REM Install Dependencies
echo [2/4] Installing Dependencies...
pip install speechrecognition pyaudio -q

REM Build EXE
echo [3/4] Building EXE (this may take a few minutes)...
pyinstaller --onefile --console --name VoiceCommanderBot main.py

echo [4/4] Done!
echo.
echo ═══════════════════════════════════════════════════
echo   EXE created: dist\VoiceCommanderBot.exe
echo ═══════════════════════════════════════════════════
echo.
echo Press any key to open the dist folder...
explorer dist
pause
