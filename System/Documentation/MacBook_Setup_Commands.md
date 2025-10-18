# MacBook Air Setup - Complete Command List

**Date:** 2025-10-18  
**Purpose:** Set up MacBook Air for Obsidian sync with Mac Mini

Copy and paste these commands into Terminal on your MacBook Air.

---

## Step 1: Install Homebrew (Package Manager)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**After installation, run these two commands (Homebrew will tell you to):**

```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

---

## Step 2: Install Syncthing

```bash
brew install syncthing
```

---

## Step 3: Start Syncthing

```bash
brew services start syncthing
```

**Wait 10 seconds, then open Syncthing web UI:**

```bash
open http://localhost:8384
```

---

## Step 4: Create Consulting Folder

```bash
mkdir -p ~/Obsidian/Consulting
```

---

## Step 5: Connect to Mac Mini

### On MacBook (in Syncthing web UI):

1. Click **"Actions"** → **"Show ID"**
2. Copy your Device ID

### On Mac Mini (in Syncthing web UI at http://localhost:8384):

1. Click **"Add Remote Device"**
2. Paste MacBook's Device ID
3. Click **"Save"**

### Back on MacBook:

1. You'll see a popup: "Mac Mini wants to connect"
2. Click **"Add Device"**
3. Check **"Auto Accept"**
4. Click **"Save"**

---

## Step 6: Accept Folder Share

### On Mac Mini:

1. Click **"Add Folder"**
2. **Folder Path:** `/Users/len/Apex_Next/Users/Len/Projects/Consulting`
3. **Folder Label:** `Consulting`
4. Click **"Sharing"** tab
5. Check **"MacBook Air"** (or whatever you named it)
6. Click **"Save"**

### On MacBook:

1. You'll see popup: "Mac Mini wants to share folder 'Consulting'"
2. **Folder Path:** `/Users/[your-username]/Obsidian/Consulting`
3. Click **"Save"**
4. Wait for sync to complete

---

## Step 7: Open in Obsidian

1. Open **Obsidian** (already installed)
2. Click **"Open folder as vault"**
3. Navigate to: `/Users/[your-username]/Obsidian/Consulting`
4. Click **"Open"**

---

## Verification

Check that files synced:

```bash
ls -la ~/Obsidian/Consulting/Clients
```

You should see:
- Bronwyn_Fitzpatrick folder

---

## Optional: Install Python (for future scripting)

```bash
brew install python@3.12
```

---

## Optional: Install Git (for version control)

```bash
brew install git
```

---

## That's It!

Your MacBook Air is now synced with Mac Mini via Syncthing.

**Test it:**
1. Edit a file on MacBook in Obsidian
2. Check Mac Mini - changes appear in < 1 second
3. Edit on Mac Mini
4. Check MacBook - changes appear instantly

---

## Troubleshooting

### Syncthing not starting:
```bash
brew services restart syncthing
```

### Check Syncthing status:
```bash
brew services list | grep syncthing
```

### View Syncthing logs:
```bash
tail -f ~/Library/Application\ Support/Syncthing/syncthing.log
```

### Reset and restart:
```bash
brew services stop syncthing
brew services start syncthing
open http://localhost:8384
```

---

## Remote SSH Script Running (Advanced)

### On Mac Mini - Enable Remote Login:

1. System Settings → General → Sharing
2. Enable **"Remote Login"**
3. Note your Mac Mini's IP address (e.g., 192.168.1.100)

### From MacBook - Run Scripts on Mac Mini:

```bash
# SSH into Mac Mini
ssh len@192.168.1.100

# Or run a command directly
ssh len@192.168.1.100 "/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh /Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
```

### Create Alias for Easy Access:

Add to `~/.zshrc` on MacBook:

```bash
# Add this to ~/.zshrc
alias macmini="ssh len@192.168.1.100"
alias sync-calendar="ssh len@192.168.1.100 '/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh'"
```

Then you can just type:
```bash
macmini  # SSH into Mac Mini
sync-calendar  # Sync calendar from MacBook
```

---

## What You Can Do Now

### On MacBook Air:
✅ Edit client dashboards
✅ Take session notes
✅ Mark tasks complete
✅ View all client files
✅ Changes sync to Mac Mini instantly
✅ Trigger Mac Mini scripts via SSH

### On Mac Mini:
✅ Full system access
✅ Run all scripts
✅ Git commits
✅ Calendar sync
✅ See MacBook changes instantly

### Workflow:
1. **Traveling:** Use MacBook to edit client files
2. **Client call:** View dashboard on MacBook
3. **After call:** Changes already on Mac Mini
4. **SSH from MacBook:** Run calendar sync script on Mac Mini
5. **Everything stays in sync**

---

## Next Steps

1. Run commands above on MacBook
2. Connect Syncthing devices
3. Wait for initial sync
4. Open vault in Obsidian
5. Test editing on both machines
6. Set up SSH for remote script running
