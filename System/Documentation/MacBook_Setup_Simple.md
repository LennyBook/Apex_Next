# MacBook Air Setup - Simple Method

**Date:** 2025-10-18  
**One-command setup!**

---

## Method 1: Download and Run (Easiest)

On your MacBook Air, open Terminal and run:

```bash
curl -fsSL https://raw.githubusercontent.com/YOUR_GITHUB/Apex_Next/master/System/Scripts/setup_macbook.sh | bash
```

**Note:** Replace `YOUR_GITHUB` with your GitHub username if you push this to GitHub.

---

## Method 2: Copy Script Directly (No GitHub needed)

### Step 1: Copy the script

On Mac Mini, run this to display the script:

```bash
cat /Users/len/Apex_Next/System/Scripts/setup_macbook.sh
```

### Step 2: On MacBook Air

1. Open Terminal
2. Run: `nano setup_macbook.sh`
3. Paste the script content
4. Save: `Ctrl+O`, `Enter`, `Ctrl+X`
5. Make executable: `chmod +x setup_macbook.sh`
6. Run: `./setup_macbook.sh`

---

## Method 3: Transfer via AirDrop

1. On Mac Mini: Right-click `setup_macbook.sh` → Share → AirDrop
2. Send to MacBook Air
3. On MacBook Air:
   ```bash
   cd ~/Downloads
   chmod +x setup_macbook.sh
   ./setup_macbook.sh
   ```

---

## Method 4: Email Yourself

1. On Mac Mini: Email the script to yourself
2. On MacBook Air: Download attachment
3. Open Terminal:
   ```bash
   cd ~/Downloads
   chmod +x setup_macbook.sh
   ./setup_macbook.sh
   ```

---

## Method 5: USB Drive

1. Copy script to USB drive
2. Plug into MacBook Air
3. Run from USB

---

## What the Script Does

✅ Checks for Homebrew (installs if needed)  
✅ Installs Syncthing  
✅ Starts Syncthing service  
✅ Creates ~/Obsidian/Consulting folder  
✅ Shows your Device ID  
✅ Opens Syncthing Web UI  
✅ Displays next steps  

**Total time: 5-10 minutes** (mostly Homebrew installation)

---

## After Script Runs

Follow the on-screen instructions to:
1. Connect MacBook to Mac Mini in Syncthing
2. Accept folder share
3. Wait for sync
4. Open in Obsidian

---

## Troubleshooting

### Script fails to download:
- Use Method 2 (copy/paste) instead

### Homebrew installation asks for password:
- Enter your Mac password when prompted

### Syncthing doesn't start:
```bash
brew services restart syncthing
open http://localhost:8384
```

### Can't find Device ID:
- Open http://localhost:8384
- Click "Actions" → "Show ID"

---

## Quick Start (Recommended)

**Easiest method: AirDrop**

1. On Mac Mini: AirDrop `setup_macbook.sh` to MacBook
2. On MacBook: Open Terminal
3. Run:
   ```bash
   cd ~/Downloads
   chmod +x setup_macbook.sh
   ./setup_macbook.sh
   ```
4. Follow on-screen instructions
5. Done!
