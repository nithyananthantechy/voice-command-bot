#!/usr/bin/env python3
"""
Voice Commander Bot - Main Entry Point
A voice and text command handler for controlling your laptop.
"""

import sys
from voice_commander.bot import VoiceCommanderBot


def main():
    bot = VoiceCommanderBot()
    bot.run()


if __name__ == "__main__":
    main()
