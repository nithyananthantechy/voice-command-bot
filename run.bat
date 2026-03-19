#!/bin/bash
# Voice Commander Bot Launcher for Windows

@echo off
chcp 65001 >nul
color 0A
echo ╔══════════════════════════════════════╗
echo ║    VOICE COMMANDER BOT LAUNCHER     ║
echo ╚══════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% ne 0 (
    echo ❌ Python is not installed!
    echo    Please install Python from https://python.org
    pause
    exit /b 1
)

REM Install dependencies if needed
python -c "import speech_recognition" 2>nul
if %errorlevel% ne 0 (
    echo 📦 Installing dependencies...
    pip install -r requirements.txt
)

REM Launch the bot
echo 🚀 Starting Voice Commander Bot...
echo.
python main.py
pause
