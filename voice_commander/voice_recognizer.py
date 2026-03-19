try:
    from vosk import Model, KaldiRecognizer
    import pyaudio
    VOSK_AVAILABLE = True
except ImportError:
    VOSK_AVAILABLE = False
    Model = None
    KaldiRecognizer = None
    pyaudio = None

import threading
import json
import os
from typing import Optional, Callable


class VoiceRecognizer:
    def __init__(self, energy_threshold: int = 300, timeout: float = 5.0):
        if not VOSK_AVAILABLE:
            raise ImportError("Vosk not installed. Run: pip install vosk")
        
        self.timeout = timeout
        self.is_listening = False
        self.listen_thread: Optional[threading.Thread] = None
        self.callback: Optional[Callable] = None
        self.model = None
        self.rec = None
        self.audio = None
        self._setup_recognizer()
    
    def _setup_recognizer(self):
        try:
            model_path = os.path.join(os.path.dirname(__file__), "vosk_model")
            if not os.path.exists(model_path):
                print("📥 Downloading Vosk model (first time only, ~50MB)...")
                import urllib.request
                import zipfile
                zip_path = os.path.join(os.path.dirname(__file__), "vosk_model_small.zip")
                urllib.request.urlretrieve(
                    "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip",
                    zip_path
                )
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(os.path.dirname(__file__))
                os.rename(
                    os.path.join(os.path.dirname(__file__), "vosk-model-small-en-us-0.15"),
                    model_path
                )
                os.remove(zip_path)
                print("✅ Vosk model downloaded!")
            
            self.model = Model(model_path)
            self.rec = KaldiRecognizer(self.model, 16000)
            self.audio = pyaudio.PyAudio()
        except Exception as e:
            print(f"⚠️  Voice setup error: {e}")
            raise
    
    def set_callback(self, callback: Callable):
        self.callback = callback
    
    def listen_once(self) -> Optional[str]:
        if not self.rec or not self.audio:
            return None
        
        try:
            stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=16000,
                input=True,
                frames_per_buffer=4096
            )
            
            print("\n🎤 Listening... (speak now)")
            self.rec.Reset()
            
            frames = []
            for _ in range(int(16000 / 4096 * 10)):
                data = stream.read(4096, exception_on_overflow=False)
                frames.append(data)
                if self.rec.AcceptWaveform(data):
                    break
            
            stream.stop_stream()
            stream.close()
            
            result = json.loads(self.rec.FinalResult())
            text = result.get("text", "").strip()
            
            if text:
                print(f"📝 Recognized: \"{text}\"")
                return text.lower()
            else:
                print("❌ Could not understand audio. Please try again.")
                return None
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def listen_continuously(self):
        self.is_listening = True
        if not self.rec or not self.audio:
            return
        
        stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=4096
        )
        
        self.rec.Reset()
        print("\n🎤 Voice recognition started. Speak commands...")
        
        try:
            while self.is_listening:
                data = stream.read(4096, exception_on_overflow=False)
                if self.rec.AcceptWaveform(data):
                    result = json.loads(self.rec.FinalResult())
                    text = result.get("text", "").strip()
                    if text and self.callback:
                        print(f"📝 Recognized: \"{text}\"")
                        self.callback(text.lower())
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            stream.stop_stream()
            stream.close()
    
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
        if self.audio:
            self.audio.terminate()
    
    def test_microphone(self) -> bool:
        try:
            if not self.audio:
                return False
            stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=16000,
                input=True,
                frames_per_buffer=1024
            )
            data = stream.read(1024)
            stream.close()
            print("✅ Microphone is working!")
            return True
        except Exception as e:
            print(f"❌ Microphone error: {e}")
            return False
    
    def list_microphones(self) -> list:
        if not self.audio:
            return []
        try:
            info = self.audio.get_device_count()
            print("Available microphones:")
            for i in range(info):
                print(f"  {i}: {self.audio.get_device_info_by_index(i)['name']}")
            return [self.audio.get_device_info_by_index(i)['name'] for i in range(info)]
        except Exception as e:
            print(f"❌ Error listing microphones: {e}")
            return []
