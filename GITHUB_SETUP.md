# Voice Commander Bot - GitHub Setup

## Step 1: Create GitHub Repository

1. Go to: https://github.com/new
2. **Repository name:** `voice-commander-bot`
3. **Description:** `AI Voice Commander Bot - Control your computer with voice or text commands`
4. Select: **Public** (or Private if you prefer)
5. Check: **Add a README file** ❌ (uncheck this - we already have one)
6. Click **Create repository**

## Step 2: Push Your Code

After creating the repo, run these commands in your terminal:

```bash
cd ~/voice-commander-bot

# Add the remote (if not already added)
git remote add origin https://github.com/nithyananthantechy/voice-commander-bot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Verify

Go to: https://github.com/nithyananthantechy/voice-commander-bot

You should see all your code uploaded!

---

## Build EXE on Windows

1. Download/clone the repo on Windows
2. Double-click `build_exe.bat`
3. Wait for build to complete
4. Find your EXE at `dist\VoiceCommanderBot.exe`

Or manually build:
```batch
pip install pyinstaller speechrecognition
pyinstaller --onefile --console main.py --name VoiceCommanderBot
```
