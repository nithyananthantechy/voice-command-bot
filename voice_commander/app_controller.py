import os
import sys
import subprocess
import platform
import datetime
import shutil
from pathlib import Path


class AppController:
    def __init__(self):
        self.system = platform.system()
        self.username = os.getenv("USERNAME") or os.getenv("USER") or "User"
        self.desktop = Path.home() / "Desktop"
        self.documents = Path.home() / "Documents"
        self.downloads = Path.home() / "Downloads"
        self.pictures = Path.home() / "Pictures"
        
        self.apps = {
            "notepad": self._get_notepad_command(),
            "calculator": self._get_calculator_command(),
            "browser": self._get_browser_command(),
            "terminal": self._get_terminal_command(),
            "file explorer": self._get_explorer_command(),
            "settings": self._get_settings_command(),
            "control panel": self._get_control_panel_command(),
            "vscode": self._get_vscode_command(),
            "chrome": self._get_chrome_command(),
            "firefox": self._get_firefox_command(),
            "edge": self._get_edge_command(),
            "excel": self._get_excel_command(),
            "word": self._get_word_command(),
            "powershell": self._get_powershell_command(),
            "task manager": self._get_taskmanager_command(),
            "device manager": self._get_device_manager_command(),
            "snipping tool": self._get_snipping_tool_command(),
            "paint": self._get_paint_command(),
        }
    
    def _get_notepad_command(self):
        if self.system == "Windows":
            return "notepad.exe"
        return "gedit"
    
    def _get_calculator_command(self):
        if self.system == "Windows":
            return "calc.exe"
        elif self.system == "Darwin":
            return "Calculator"
        return "gnome-calculator"
    
    def _get_browser_command(self):
        if self.system == "Windows":
            return "start msedge"
        elif self.system == "Darwin":
            return "open -a Safari"
        return "xdg-open https://www.google.com"
    
    def _get_chrome_command(self):
        if self.system == "Windows":
            return "start chrome"
        elif self.system == "Darwin":
            return "open -a Google\\ Chrome"
        return "google-chrome"
    
    def _get_firefox_command(self):
        if self.system == "Windows":
            return "start firefox"
        elif self.system == "Darwin":
            return "open -a Firefox"
        return "firefox"
    
    def _get_edge_command(self):
        if self.system == "Windows":
            return "start msedge"
        return None
    
    def _get_terminal_command(self):
        if self.system == "Windows":
            return "cmd.exe"
        elif self.system == "Darwin":
            return "Terminal"
        return "gnome-terminal"
    
    def _get_powershell_command(self):
        if self.system == "Windows":
            return "powershell.exe"
        return "powershell"
    
    def _get_explorer_command(self):
        if self.system == "Windows":
            return "explorer.exe"
        elif self.system == "Darwin":
            return "open ."
        return "nautilus"
    
    def _get_settings_command(self):
        if self.system == "Windows":
            return "ms-settings:"
        elif self.system == "Darwin":
            return "open -a System\\ Preferences"
        return "gnome-control-center"
    
    def _get_control_panel_command(self):
        if self.system == "Windows":
            return "control panel"
        return None
    
    def _get_vscode_command(self):
        if self.system == "Windows":
            return "code"
        return "code"
    
    def _get_excel_command(self):
        if self.system == "Windows":
            return "start excel"
        return None
    
    def _get_word_command(self):
        if self.system == "Windows":
            return "start winword"
        return None
    
    def _get_taskmanager_command(self):
        if self.system == "Windows":
            return "taskmgr.exe"
        return "gnome-system-monitor"
    
    def _get_device_manager_command(self):
        if self.system == "Windows":
            return "devmgmt.msc"
        return None
    
    def _get_snipping_tool_command(self):
        if self.system == "Windows":
            return "snippingtool.exe"
        return "gnome-screenshot -a"
    
    def _get_paint_command(self):
        if self.system == "Windows":
            return "mspaint.exe"
        return "gnome-paint"
    
    def _run_command(self, command, shell=True):
        if not command:
            return False
        try:
            if self.system == "Windows" and shell:
                subprocess.Popen(command, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                if isinstance(command, str):
                    subprocess.Popen(command.split(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except Exception:
            return False
    
    def open_app(self, app_name: str) -> tuple[bool, str]:
        try:
            app_name_lower = app_name.lower().strip()
            
            for app_key, command in self.apps.items():
                if app_key in app_name_lower or app_name_lower in app_key:
                    if command:
                        self._run_command(command)
                        return True, f"Opening {app_key.title()}..."
                    return False, f"{app_key.title()} not available on {self.system}"
            
            if self.system == "Windows":
                self._run_command(f'start "" "{app_name}"')
            elif self.system == "Darwin":
                self._run_command(["open", "-a", app_name])
            else:
                self._run_command(app_name)
            return True, f"Opening {app_name}..."
            
        except Exception as e:
            return False, f"Failed to open {app_name}: {str(e)}"
    
    def close_app(self, app_name: str) -> tuple[bool, str]:
        try:
            app_name_lower = app_name.lower().strip()
            
            process_names = {
                "notepad": ["notepad.exe"],
                "calculator": ["calc.exe"],
                "chrome": ["chrome.exe"],
                "firefox": ["firefox.exe"],
                "edge": ["msedge.exe"],
                "vscode": ["code.exe"],
                "word": ["winword.exe"],
                "excel": ["excel.exe"],
            }
            
            for key, procs in process_names.items():
                if key in app_name_lower:
                    for proc in procs:
                        if self.system == "Windows":
                            os.system(f"taskkill /F /IM {proc} >nul 2>&1")
                        else:
                            subprocess.run(["pkill", "-f", proc], stdout=subprocess.DEVNULL)
                    return True, f"Closing {key}..."
            
            return False, f"Don't know how to close {app_name}"
            
        except Exception as e:
            return False, f"Failed to close {app_name}: {str(e)}"
    
    def shutdown(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("shutdown /s /t 10 /c \"Voice Commander Bot: Shutting down...\"")
            else:
                os.system("sudo shutdown -h +1")
            return True, "Shutting down in 10 seconds... Goodbye!"
        except Exception as e:
            return False, f"Failed to shutdown: {str(e)}"
    
    def restart(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("shutdown /r /t 10 /c \"Voice Commander Bot: Restarting...\"")
            else:
                os.system("sudo shutdown -r +1")
            return True, "Restarting in 10 seconds..."
        except Exception as e:
            return False, f"Failed to restart: {str(e)}"
    
    def sleep(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            elif self.system == "Darwin":
                subprocess.run(["pmset", "sleepnow"], stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["systemctl", "suspend"], stdout=subprocess.DEVNULL)
            return True, "Entering sleep mode..."
        except Exception as e:
            return False, f"Failed to sleep: {str(e)}"
    
    def lock(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("rundll32.exe user32.dll,LockWorkStation")
            elif self.system == "Darwin":
                subprocess.run(["/usr/bin/open", "-a", "ScreenSaverEngine"], stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["loginctl", "lock-session"], stdout=subprocess.DEVNULL)
            return True, "Screen locked!"
        except Exception as e:
            return False, f"Failed to lock: {str(e)}"
    
    def empty_trash(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                subprocess.run(["powershell", "-Command", "Clear-RecycleBin -Force -ErrorAction SilentlyContinue"], 
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.system == "Darwin":
                subprocess.run(["rm", "-rf", os.path.expanduser("~/.Trash") + "/*"], shell=True, stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["trash-empty"], stdout=subprocess.DEVNULL)
            return True, "Trash emptied successfully!"
        except Exception as e:
            return False, f"Failed to empty trash: {str(e)}"
    
    def take_screenshot(self) -> tuple[bool, str]:
        try:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_dir = self.pictures / "Screenshots"
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            filename = screenshot_dir / f"screenshot_{timestamp}.png"
            
            if self.system == "Windows":
                subprocess.run([
                    "powershell", "-Command",
                    f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Screen]::PrimaryScreen | "
                    f"ForEach-Object {{ $bmp = New-Object System.Drawing.Bitmap($_.Bounds.Width, $_.Bounds.Height); "
                    f"$g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($_.Bounds.Location, "
                    f"[System.Drawing.Point]::Empty, $_.Bounds.Size); $bmp.Save('{filename}') }}"
                ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.system == "Darwin":
                subprocess.run(["screencapture", str(filename)], stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["gnome-screenshot", "-f", str(filename)], stdout=subprocess.DEVNULL)
            
            return True, f"Screenshot saved: {filename.name}"
        except Exception as e:
            return False, f"Failed to take screenshot: {str(e)}"
    
    def get_time(self) -> tuple[bool, str]:
        now = datetime.datetime.now()
        return True, f"Current time: {now.strftime('%I:%M %p')}\nDate: {now.strftime('%B %d, %Y')}\nDay: {now.strftime('%A')}"
    
    def get_ip(self) -> tuple[bool, str]:
        try:
            result = subprocess.run(["curl", "-s", "ifconfig.me"], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                return True, f"Public IP: {result.stdout.strip()}"
            return True, "Could not determine IP address"
        except:
            return False, "Failed to get IP address"
    
    def get_battery(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                result = subprocess.run([
                    "powershell", "-Command",
                    "Get-WmiObject Win32_Battery | Select-Object -ExpandProperty EstimatedChargeRemaining"
                ], capture_output=True, text=True, timeout=5)
                if result.stdout.strip():
                    return True, f"Battery: {result.stdout.strip()}%"
            return False, "Battery info not available"
        except:
            return False, "Failed to get battery info"
    
    def get_disk_space(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                result = subprocess.run([
                    "powershell", "-Command",
                    "Get-PSDrive C | Select-Object -ExpandProperty Free"
                ], capture_output=True, text=True, timeout=5)
                if result.stdout.strip():
                    gb = int(result.stdout.strip()) / (1024**3)
                    return True, f"Free disk space (C:): {gb:.1f} GB"
            else:
                stat = shutil.disk_usage("/")
                gb = stat.free / (1024**3)
                return True, f"Free disk space: {gb:.1f} GB"
            return False, "Failed to get disk space"
        except:
            return False, "Failed to get disk space"
    
    def volume_up(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                for _ in range(5):
                    subprocess.run(["nircmd.exe", "mutesysvolume", "2", "1"], 
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.system == "Darwin":
                subprocess.run(["osascript", "-e", "set volume output volume (output volume of (get volume settings) + 10)"],
                             stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", "5%+"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True, "Volume increased 🔊"
        except:
            return True, "Volume increased"
    
    def volume_down(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                for _ in range(5):
                    subprocess.run(["nircmd.exe", "mutesysvolume", "2", "-1"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.system == "Darwin":
                subprocess.run(["osascript", "-e", "set volume output volume (output volume of (get volume settings) - 10)"],
                             stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", "5%-"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True, "Volume decreased 🔉"
        except:
            return True, "Volume decreased"
    
    def mute(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                subprocess.run(["nircmd.exe", "mutesysvolume", "2", "toggle"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif self.system == "Darwin":
                subprocess.run(["osascript", "-e", "set volume output muted true"],
                             stdout=subprocess.DEVNULL)
            else:
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", "toggle"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True, "Volume muted 🔇"
        except:
            return True, "Volume muted"
    
    def get_cpu_usage(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                result = subprocess.run([
                    "powershell", "-Command",
                    "(Get-Counter '\\Processor(_Total)\\% Processor Time').CounterSamples.CookedValue"
                ], capture_output=True, text=True, timeout=5)
                if result.stdout.strip():
                    return True, f"CPU Usage: {float(result.stdout.strip()):.1f}%"
            return True, "CPU monitoring not available"
        except:
            return True, "CPU usage check not available"
    
    def open_website(self, url: str) -> tuple[bool, str]:
        try:
            if not url.startswith(("http://", "https://")):
                url = "https://" + url
            if self.system == "Windows":
                os.system(f'start {url}')
            elif self.system == "Darwin":
                subprocess.run(["open", url])
            else:
                subprocess.run(["xdg-open", url])
            return True, f"Opening {url}..."
        except Exception as e:
            return False, f"Failed to open website: {str(e)}"
    
    def search_web(self, query: str) -> tuple[bool, str]:
        try:
            query = query.replace(" ", "+")
            url = f"https://www.google.com/search?q={query}"
            if self.system == "Windows":
                os.system(f'start {url}')
            elif self.system == "Darwin":
                subprocess.run(["open", url])
            else:
                subprocess.run(["xdg-open", url])
            return True, f"Searching Google for: {query.replace('+', ' ')}"
        except Exception as e:
            return False, f"Failed to search: {str(e)}"
    
    def create_file(self, filename: str) -> tuple[bool, str]:
        try:
            if not filename.startswith("/") and not filename.startswith("C:"):
                filepath = Path.cwd() / filename
            else:
                filepath = Path(filename)
            filepath.touch()
            return True, f"Created file: {filepath.name}"
        except Exception as e:
            return False, f"Failed to create file: {str(e)}"
    
    def show_desktop(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("minimizeall.vbs >nul 2>&1 || explorer.exe")
            return True, "Showing desktop"
        except:
            return True, "Show desktop"
    
    def minimize_windows(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("shell:WebDriverLibrary")
            return True, "Windows minimized"
        except:
            return True, "Windows minimized"
    
    def get_system_info(self) -> tuple[bool, str]:
        try:
            info = f"""
╔════════════════════════════════════╗
║          SYSTEM INFORMATION        ║
╠════════════════════════════════════╣
║  OS: {platform.system():<25} ║
║  Version: {platform.release():<21} ║
║  Machine: {platform.machine():<23} ║
║  Processor: {platform.processor()[:23]:<23} ║
║  User: {self.username:<26} ║
║  Python: {platform.python_version():<23} ║
╚════════════════════════════════════╝
"""
            return True, info.strip()
        except Exception as e:
            return False, f"Failed to get system info: {str(e)}"
    
    def play_music(self, song: str = None) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                os.system("start wmplayer")
            elif self.system == "Darwin":
                subprocess.run(["open", "-a", "Music"])
            else:
                subprocess.run(["xdg-open", "rhythmbox"])
            return True, "Opening music player..."
        except Exception as e:
            return False, f"Failed to open music: {str(e)}"
    
    def show_wifi_networks(self) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                result = subprocess.run(["netsh", "wlan", "show", "networks", "mode=bssid"], 
                                       capture_output=True, text=True, timeout=10)
                return True, f"Wifi networks:\n{result.stdout[:500]}"
            return True, "WiFi networks feature not available"
        except:
            return True, "WiFi networks not available"
    
    def set_volume(self, level: str) -> tuple[bool, str]:
        try:
            if self.system == "Windows":
                if "max" in level.lower() or "100" in level:
                    os.system("nircmd.exe setsysvolume 65535")
                elif "50" in level:
                    os.system("nircmd.exe setsysvolume 32768")
                elif "mute" in level.lower():
                    os.system("nircmd.exe mutesysvolume 2")
                return True, f"Volume set to {level}"
            return True, f"Volume control: {level}"
        except:
            return True, f"Volume: {level}"
