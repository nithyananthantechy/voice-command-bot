import os
import sys
import platform
from datetime import datetime
from .voice_recognizer import VoiceRecognizer, SPEECH_RECOGNITION_AVAILABLE
from .command_handler import CommandHandler
from .app_controller import AppController


class VoiceCommanderBot:
    def __init__(self):
        self.name = "Voice Commander Bot"
        self.version = "1.0.0"
        self.author = "AI Assistant"
        self.system = platform.system()
        self.app_controller = AppController()
        self.command_handler = CommandHandler(self.app_controller)
        self.voice_recognizer = None
        self.voice_enabled = False
        self.running = True
        self.username = self.app_controller.username
        
        if SPEECH_RECOGNITION_AVAILABLE:
            try:
                self.voice_recognizer = VoiceRecognizer()
            except Exception:
                pass
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_banner(self):
        banner = f"""
{'='*60}
   █████╗ ███████╗ ██████╗██╗██╗██╗   ██╗███████╗██████╗ 
  ██╔══██╗██╔════╝██╔════╝██║██║██║   ██║██╔════╝██╔══██╗
  ███████║███████╗██║     ██║██║██║   ██║███████╗██████╔╝
  ██╔══██║╚════██║██║     ██║██║██║   ██║╚════██║██╔══██╗
  ██║  ██║███████║╚██████╗██║██║╚██████╔╝███████║██║  ██║
  ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝
{'='*60}
"""
        print(banner)
    
    def show_welcome(self):
        self.show_banner()
        hour = datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        
        print(f"  {greeting}, {self.username}! Welcome to Voice Commander Bot")
        print(f"  ─────────────────────────────────────────────────────")
        print(f"  📅 Date: {datetime.now().strftime('%B %d, %Y')}")
        print(f"  ⏰ Time: {datetime.now().strftime('%I:%M %p')}")
        print(f"  💻 System: {self.system} ({platform.release()})")
        print(f"  ─────────────────────────────────────────────────────")
        print(f"  Type 'help' for available commands")
        print(f"  Press Ctrl+C anytime to exit")
        print(f"{'='*60}\n")
    
    def show_status(self):
        status = "✓ Voice" if self.voice_enabled else "✗ Text"
        print(f"\n[{status}] ", end="")
    
    def enable_voice(self) -> bool:
        if not SPEECH_RECOGNITION_AVAILABLE or not self.voice_recognizer:
            print("\n✗ Voice recognition not available.")
            print("  Install: pip install speechrecognition pyaudio")
            print("  Falling back to text-only mode.")
            return False
        try:
            if self.voice_recognizer.test_microphone():
                self.voice_enabled = True
                print("\n✓ Voice recognition enabled! 🎤")
                return True
            else:
                print("\n✗ Could not enable voice recognition.")
                print("  Falling back to text-only mode.")
                return False
        except Exception as e:
            print(f"\n✗ Voice recognition error: {e}")
            return False
    
    def disable_voice(self):
        self.voice_enabled = False
        print("\n✓ Switched to text-only mode")
    
    def process_text_command(self, command: str) -> tuple[bool, str]:
        return self.command_handler.process_command(command)
    
    def process_voice_command(self) -> tuple[bool, str]:
        if not self.voice_recognizer:
            return False, "Voice recognition not available"
        print("\n🎤 Listening... (speak now)")
        text = self.voice_recognizer.listen_once()
        
        if text:
            return self.process_text_command(text)
        else:
            return False, "No voice input detected. Please try again."
    
    def run_text_mode(self):
        self.show_welcome()
        
        while self.running:
            try:
                self.show_status()
                user_input = input(">>> ").strip()
                
                if not user_input:
                    continue
                
                cmd_lower = user_input.lower()
                
                if cmd_lower == "voice":
                    if self.enable_voice():
                        self.voice_enabled = True
                    continue
                
                if cmd_lower == "text":
                    self.disable_voice()
                    continue
                
                if cmd_lower == "listen":
                    if self.voice_enabled:
                        success, message = self.process_voice_command()
                        if message:
                            print(message)
                            if success and "shutting down" in message.lower():
                                break
                    else:
                        print("Enable voice mode first: type 'voice'")
                    continue
                
                if cmd_lower.startswith("listen "):
                    if self.voice_enabled:
                        text = user_input[7:].strip()
                        if text:
                            success, message = self.process_text_command(text)
                            if message:
                                print(message)
                        else:
                            success, message = self.process_voice_command()
                            if message:
                                print(message)
                    else:
                        print("Enable voice mode first: type 'voice'")
                    continue
                
                success, message = self.process_text_command(user_input)
                
                if message:
                    print(message)
                
                if self.command_handler.should_exit():
                    break
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except EOFError:
                print("\n\n👋 Session ended.")
                break
            except Exception as e:
                print(f"Error: {e}")
        
        self.running = False
    
    def run(self):
        self.show_welcome()
        
        voice_available = SPEECH_RECOGNITION_AVAILABLE and self.voice_recognizer is not None
        
        print("─── MODE SELECTION ───────────────────")
        print("  [1] Text Mode (type commands)")
        if voice_available:
            print("  [2] Voice Mode (speak commands)")
            print("  [3] Mixed Mode (both)")
        print("─────────────────────")
        
        try:
            choice = input("Select mode [1]: ").strip() or "1"
            
            if choice == "2" and voice_available:
                if self.enable_voice():
                    self.run_voice_only_mode()
                else:
                    self.run_text_mode()
            elif choice == "3" and voice_available:
                self.enable_voice()
                self.run_mixed_mode()
            else:
                self.run_text_mode()
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
        finally:
            self.cleanup()
    
    def run_voice_only_mode(self):
        print("\n🎤 VOICE ONLY MODE - Press Ctrl+C to exit\n")
        while self.running:
            try:
                success, message = self.process_voice_command()
                if message:
                    print(message)
                    print()
                
                if self.command_handler.should_exit():
                    break
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
    
    def run_mixed_mode(self):
        print("\n🎤 MIXED MODE - Type commands or say 'listen' for voice\n")
        while self.running:
            try:
                self.show_status()
                user_input = input(">>> ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == "listen":
                    success, message = self.process_voice_command()
                    if message:
                        print(message)
                else:
                    success, message = self.process_text_command(user_input)
                    if message:
                        print(message)
                
                if self.command_handler.should_exit():
                    break
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
    
    def cleanup(self):
        if self.voice_recognizer is not None:
            self.voice_recognizer.stop_listening()
        print("\n✓ Cleanup complete. See you next time!")
