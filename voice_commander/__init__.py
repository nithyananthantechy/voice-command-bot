#!/usr/bin/env python3
"""
AI Voice Command Bot
A voice and text command handler for controlling your laptop and applications.
"""

from .bot import VoiceCommanderBot
from .command_handler import CommandHandler
from .voice_recognizer import VoiceRecognizer
from .app_controller import AppController

__version__ = "1.0.0"
__all__ = ["VoiceCommanderBot", "CommandHandler", "VoiceRecognizer", "AppController"]
