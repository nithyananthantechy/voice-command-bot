# Voice Commander Bot 🤖

An AI-powered voice and text command bot for controlling your Windows/Mac/Linux computer.

## Features

- **Voice Recognition** - Speak commands naturally (requires microphone)
- **Text Commands** - Type commands directly in CLI
- **System Control** - Shutdown, restart, sleep, lock
- **App Control** - Open/close 20+ applications
- **Web Commands** - Search Google, open websites
- **System Info** - Time, date, IP, battery, disk space, CPU
- **Utilities** - Screenshot, empty trash, create files
- **Beautiful UI** - ASCII art banner, colored output

## Quick Start

### Windows
```batch
run.bat
```
Or:
```bash
python main.py
```

### Linux/Mac
```bash
./run.sh
```
Or:
```bash
python3 main.py
```

## Commands

### System Power
| Command | Description |
|---------|-------------|
| `shutdown` | Turn off computer |
| `restart` | Restart computer |
| `sleep` | Sleep mode |
| `lock` | Lock screen |

### System Info
| Command | Description |
|---------|-------------|
| `time` / `date` | Show current time and date |
| `system info` | Show system information |
| `ip address` | Show your IP address |
| `battery` | Show battery status |
| `disk space` | Show free disk space |
| `cpu usage` | Show CPU usage |

### Open Applications
| Command | Description |
|---------|-------------|
| `open notepad` | Open Notepad |
| `open calculator` | Open Calculator |
| `open browser` | Open Web Browser |
| `open chrome` | Open Google Chrome |
| `open firefox` | Open Firefox |
| `open edge` | Open Microsoft Edge |
| `open terminal` | Open Terminal/CMD |
| `open powershell` | Open PowerShell |
| `open vscode` | Open VS Code |
| `open file explorer` | Open File Explorer |
| `open settings` | Open System Settings |
| `open excel` | Open Excel |
| `open word` | Open Word |
| `open paint` | Open Paint |
| `open task manager` | Open Task Manager |
| `open music` | Open Music Player |

### Web Commands
| Command | Description |
|---------|-------------|
| `search [query]` | Search on Google |
| `google [query]` | Search on Google |
| `browse [website]` | Open a website |
| `open website [url]` | Open specific website |

### Utilities
| Command | Description |
|---------|-------------|
| `screenshot` | Take a screenshot |
| `empty trash` | Empty recycle bin |
| `show desktop` | Minimize all windows |
| `volume up` | Increase volume |
| `volume down` | Decrease volume |
| `mute` | Mute/unmute volume |
| `create file [name]` | Create a new file |
| `help` | Show all commands |
| `clear` | Clear screen |
| `exit` | Exit program |

## Voice Recognition

For voice commands, install additional dependencies:

```bash
pip install speechrecognition pyaudio
```

**Note:** On Windows, PyAudio may require Microsoft Visual C++ Redistributable.

### Voice Mode in WSL
Voice commands work best on native Windows. For WSL:
1. Install WSLg (Windows 11) for GUI audio
2. Or use voice from Windows directly

## Installation

### Requirements
- Python 3.7+
- Internet (for Google Speech Recognition)

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Voice Support (Optional)
```bash
pip install speechrecognition pyaudio
```

## Running

### Text Mode Only
```bash
python main.py
# Select mode 1 or press Enter
```

### Voice Mode
```bash
python main.py
# Select mode 2
```

### Mixed Mode
```bash
python main.py
# Select mode 3
```

## Project Structure

```
voice-commander-bot/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── run.sh                  # Linux/Mac launcher
├── run.bat                 # Windows launcher
├── README.md              # Documentation
└── voice_commander/
    ├── __init__.py        # Package init
    ├── bot.py             # Main bot class
    ├── command_handler.py # Command processing
    ├── app_controller.py  # System/app control
    └── voice_recognizer.py # Voice recognition
```

## Supported Systems

- **Windows** - Full support (all commands)
- **macOS** - Full support (most commands)
- **Linux** - Full support (varies by distro)

## License

MIT License - Free to use and modify.

---

**Made with ❤️ for productivity**
# voice-command-bot
