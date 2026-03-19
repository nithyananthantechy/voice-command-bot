try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    SPEECH_RECOGNITION_AVAILABLE = False
    sr = None
import threading
from typing import Optional, Callable


class VoiceRecognizer:
    def __init__(self, energy_threshold: int = 300, timeout: float = 5.0):
        if not SPEECH_RECOGNITION_AVAILABLE:
            raise ImportError("speech_recognition not installed. Run: pip install speechrecognition")
        self.recognizer = sr.Recognizer()
        self.energy_threshold = energy_threshold
        self.timeout = timeout
        self.is_listening = False
        self.listen_thread: Optional[threading.Thread] = None
        self.callback: Optional[Callable] = None
        self._setup_recognizer()
    
    def _setup_recognizer(self):
        self.recognizer.energy_threshold = self.energy_threshold
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.5
    
    def set_callback(self, callback: Callable):
        self.callback = callback
    
    def listen_once(self) -> Optional[str]:
        try:
            with sr.Microphone() as source:
                print("\n🎤 Listening... (speak now)")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=self.timeout, phrase_time_limit=10)
            
            print("🔄 Processing speech...")
            text = self.recognizer.recognize_google(audio)
            print(f"📝 Recognized: \"{text}\"")
            return text.lower()
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("❌ Could not understand audio. Please try again.")
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition service error: {e}")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def listen_continuously(self):
        self.is_listening = True
        while self.is_listening:
            try:
                with sr.Microphone() as source:
                    print("\n🎤 Listening...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=self.timeout, phrase_time_limit=10)
                
                print("🔄 Processing...")
                text = self.recognizer.recognize_google(audio)
                recognized_text = text.lower()
                print(f"📝 Recognized: \"{recognized_text}\"")
                
                if self.callback:
                    self.callback(recognized_text)
                    
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                print("❌ Could not understand. Please speak clearly.")
                continue
            except sr.RequestError as e:
                print(f"❌ Service error: {e}")
                continue
            except KeyboardInterrupt:
                print("\n👋 Stopping continuous listening...")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
    
    def start_listening_thread(self):
        if self.listen_thread and self.listen_thread.is_alive():
            print("Already listening...")
            return
        
        self.listen_thread = threading.Thread(target=self.listen_continuously, daemon=True)
        self.listen_thread.start()
        print("🧵 Voice recognition started in background thread")
    
    def stop_listening(self):
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
    
    def test_microphone(self) -> bool:
        try:
            with sr.Microphone() as source:
                print("🎤 Testing microphone...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("✅ Microphone is working!")
                return True
        except Exception as e:
            print(f"❌ Microphone error: {e}")
            return False
    
    def list_microphones(self) -> list:
        try:
            mics = sr.Microphone.list_microphone_names()
            print("Available microphones:")
            for i, mic_name in enumerate(mics):
                print(f"  {i}: {mic_name}")
            return mics
        except Exception as e:
            print(f"❌ Error listing microphones: {e}")
            return []
