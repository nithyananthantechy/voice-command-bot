import re
from .app_controller import AppController


class CommandHandler:
    def __init__(self, app_controller: AppController):
        self.app_controller = app_controller
        self.commands = self._build_commands()
        self.exit_flag = False
    
    def _build_commands(self) -> dict:
        ac = self.app_controller
        return {
            # System Power Commands
            r"(?i)^(shutdown|power off|turn off|shut down)$": lambda m: ac.shutdown(),
            r"(?i)^(restart|reboot)$": lambda m: ac.restart(),
            r"(?i)^(sleep|hibernate|standby)$": lambda m: ac.sleep(),
            r"(?i)^(lock|lock screen)$": lambda m: ac.lock(),
            r"(?i)^(logout|sign out)$": lambda m: ac.shutdown(),
            
            # Volume Commands
            r"(?i)^(volume up|increase volume|raise volume)$": lambda m: ac.volume_up(),
            r"(?i)^(volume down|decrease volume|lower volume)$": lambda m: ac.volume_down(),
            r"(?i)^(mute|silent|quiet)$": lambda m: ac.mute(),
            
            # Time & Info Commands
            r"(?i)^(time|what time|current time)$": lambda m: ac.get_time(),
            r"(?i)^(date|today|what date)$": lambda m: ac.get_time(),
            r"(?i)^(system info|system information|about)$": lambda m: ac.get_system_info(),
            r"(?i)^(ip address|my ip|check ip)$": lambda m: ac.get_ip(),
            r"(?i)^(battery|battery status)$": lambda m: ac.get_battery(),
            r"(?i)^(disk space|storage|free space)$": lambda m: ac.get_disk_space(),
            r"(?i)^(cpu|cpu usage|processor)$": lambda m: ac.get_cpu_usage(),
            r"(?i)^(wifi|wifi networks|available networks)$": lambda m: ac.show_wifi_networks(),
            
            # Application Commands - Open
            r"(?i)^open notepad$": lambda m: ac.open_app("notepad"),
            r"(?i)^open calculator$": lambda m: ac.open_app("calculator"),
            r"(?i)^open (?:the )?(?:web )?browser$": lambda m: ac.open_app("browser"),
            r"(?i)^open chrome$": lambda m: ac.open_app("chrome"),
            r"(?i)^open firefox$": lambda m: ac.open_app("firefox"),
            r"(?i)^open edge$": lambda m: ac.open_app("edge"),
            r"(?i)^open terminal$": lambda m: ac.open_app("terminal"),
            r"(?i)^open powershell$": lambda m: ac.open_app("powershell"),
            r"(?i)^open (?:file )?explorer$": lambda m: ac.open_app("file explorer"),
            r"(?i)^open settings$": lambda m: ac.open_app("settings"),
            r"(?i)^open control panel$": lambda m: ac.open_app("control panel"),
            r"(?i)^open vscode$": lambda m: ac.open_app("vscode"),
            r"(?i)^open excel$": lambda m: ac.open_app("excel"),
            r"(?i)^open word$": lambda m: ac.open_app("word"),
            r"(?i)^open task manager$": lambda m: ac.open_app("task manager"),
            r"(?i)^open paint$": lambda m: ac.open_app("paint"),
            r"(?i)^open snipping tool$": lambda m: ac.open_app("snipping tool"),
            r"(?i)^open music$": lambda m: ac.open_app("music"),
            r"(?i)^play music$": lambda m: ac.open_app("music"),
            r"(?i)^open spotify$": lambda m: ac.open_app("spotify"),
            
            # Close Applications
            r"(?i)^close notepad$": lambda m: ac.close_app("notepad"),
            r"(?i)^close calculator$": lambda m: ac.close_app("calculator"),
            r"(?i)^close chrome$": lambda m: ac.close_app("chrome"),
            r"(?i)^close firefox$": lambda m: ac.close_app("firefox"),
            r"(?i)^close edge$": lambda m: ac.close_app("edge"),
            r"(?i)^close vscode$": lambda m: ac.close_app("vscode"),
            
            # Screenshot
            r"(?i)^(take |capture |snap )?screenshot$": lambda m: ac.take_screenshot(),
            r"(?i)^(screen|ss)$": lambda m: ac.take_screenshot(),
            
            # Trash
            r"(?i)^empty trash$": lambda m: ac.empty_trash(),
            r"(?i)^clear trash$": lambda m: ac.empty_trash(),
            
            # Web Commands
            r"(?i)^search (.+)": lambda m: ac.search_web(m.group(1)),
            r"(?i)^google (.+)": lambda m: ac.search_web(m.group(1)),
            r"(?i)^browse (.+)": lambda m: ac.open_website(m.group(1)),
            r"(?i)^open website (.+)": lambda m: ac.open_website(m.group(1)),
            r"(?i)^go to (.+)": lambda m: ac.open_website(m.group(1)),
            
            # Desktop Commands
            r"(?i)^show desktop$": lambda m: ac.show_desktop(),
            r"(?i)^minimize$": lambda m: ac.minimize_windows(),
            r"(?i)^minimize windows$": lambda m: ac.minimize_windows(),
            
            # Bot Commands
            r"(?i)^(exit|quit|goodbye|bye)$": lambda m: self._exit_command(),
            r"(?i)^(help|commands|what can you do)$": lambda m: self._show_help(),
            r"(?i)^(clear|cls)$": lambda m: self._clear_screen(),
            r"(?i)^(about|who are you)$": lambda m: self._about(),
            r"(?i)^(hi|hello|hey)$": lambda m: self._greeting(),
            
            # File Commands
            r"(?i)^create file (.+)": lambda m: ac.create_file(m.group(1)),
        }
    
    def _exit_command(self) -> tuple[bool, str]:
        self.exit_flag = True
        return True, "Goodbye! Voice Commander Bot shutting down..."
    
    def _show_help(self) -> tuple[bool, str]:
        return True, """
╔════════════════════════════════════════════════════════════════════╗
║               🤖 VOICE COMMANDER BOT - COMMANDS 🤖                 ║
╠════════════════════════════════════════════════════════════════════╣
║  SYSTEM POWER:                                                    ║
║  • shutdown / power off - Turn off computer                       ║
║  • restart / reboot - Restart computer                             ║
║  • sleep / hibernate - Sleep mode                                 ║
║  • lock - Lock screen                                              ║
║                                                                    ║
║  SYSTEM INFO:                                                     ║
║  • time / date - Show current time and date                        ║
║  • system info - Show system information                           ║
║  • ip address - Show your IP address                               ║
║  • battery - Show battery status                                   ║
║  • disk space - Show free disk space                               ║
║  • cpu usage - Show CPU usage                                      ║
║  • wifi networks - Show available WiFi networks                     ║
║                                                                    ║
║  APPLICATION COMMANDS:                                            ║
║  • open notepad - Open Notepad                                     ║
║  • open calculator - Open Calculator                               ║
║  • open browser - Open Web Browser                                 ║
║  • open chrome/firefox/edge - Open specific browser                ║
║  • open terminal - Open Command Prompt/Terminal                    ║
║  • open powershell - Open PowerShell                               ║
║  • open file explorer - Open File Explorer                         ║
║  • open settings - Open System Settings                            ║
║  • open vscode - Open VS Code                                      ║
║  • open excel/word - Open MS Office apps                           ║
║  • open paint - Open Paint                                         ║
║  • open task manager - Open Task Manager                           ║
║  • open snipping tool - Open Screenshot tool                       ║
║  • open music / play music - Open Music Player                     ║
║                                                                    ║
║  WEB COMMANDS:                                                     ║
║  • search [query] - Search on Google                               ║
║  • google [query] - Search on Google                               ║
║  • browse [website] - Open a website                               ║
║  • open website [url] - Open a specific website                    ║
║                                                                    ║
║  UTILITY COMMANDS:                                                 ║
║  • screenshot / take screenshot - Capture screen                   ║
║  • empty trash - Empty recycle bin                                 ║
║  • show desktop - Minimize all windows                             ║
║  • create file [name] - Create a new file                          ║
║  • clear - Clear the screen                                        ║
║  • help - Show this help message                                   ║
║  • exit - Exit the program                                         ║
╚════════════════════════════════════════════════════════════════════╝
"""
    
    def _clear_screen(self) -> tuple[bool, str]:
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
        return True, ""
    
    def _about(self) -> tuple[bool, str]:
        return True, """
╔════════════════════════════════════════════════════╗
║         🤖 VOICE COMMANDER BOT v1.0 🤖            ║
╠════════════════════════════════════════════════════╣
║  Hello! I'm your personal AI assistant bot.        ║
║  I can help you control your computer with        ║
║  voice or text commands.                           ║
║                                                    ║
║  Features:                                         ║
║  ✓ Voice & Text commands                           ║
║  ✓ Open/Close applications                         ║
║  ✓ System control (shutdown, restart, etc.)        ║
║  ✓ Web browsing & searching                        ║
║  ✓ System information                              ║
║  ✓ Screenshot capture                              ║
║  ✓ And much more...                                ║
║                                                    ║
║  Type 'help' for all commands!                     ║
╚════════════════════════════════════════════════════╝
"""
    
    def _greeting(self) -> tuple[bool, str]:
        hour = __import__('datetime').datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        return True, f"{greeting}, {self.app_controller.username}! How can I help you today?"
    
    def process_command(self, command: str) -> tuple[bool, str]:
        command = command.strip()
        if not command:
            return False, "No command provided. Type 'help' for available commands."
        
        for pattern, handler in self.commands.items():
            match = re.search(pattern, command)
            if match:
                try:
                    if callable(handler):
                        result = handler(match)
                        if isinstance(result, tuple):
                            return result
                        return True, str(result)
                except Exception as e:
                    return False, f"Error executing command: {str(e)}"
        
        return False, f"Unknown command: '{command}'. Type 'help' for available commands."
    
    def should_exit(self) -> bool:
        return self.exit_flag
