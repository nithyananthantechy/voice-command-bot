#!/bin/bash
# Voice Commander Bot Launcher

echo "╔══════════════════════════════════════╗"
echo "║    VOICE COMMANDER BOT LAUNCHER       ║"
echo "╚══════════════════════════════════════╝"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "   Please install Python 3 from https://python.org"
    exit 1
fi

# Check if dependencies are installed
python3 -c "import speech_recognition" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Launch the bot
echo "🚀 Starting Voice Commander Bot..."
echo ""
python3 main.py
