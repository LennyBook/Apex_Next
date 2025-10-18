# Syncthing Setup Guide

**Last Updated:** 18/10/2025

## Overview

This guide covers setting up Syncthing to sync Apex user data between multiple machines (e.g., Len's Mac and Wife's Windows PC).

---

## Architecture

### What Gets Synced

```
Apex_Next/
├── System/                    # Optional (Git is primary)
└── Users/
    └── len/
        ├── Projects/          # ✅ SYNC (active work)
        ├── Archive/           # ✅ SYNC (permanent records)
        └── Config/            # ✅ SYNC (user settings)
```

### What Does NOT Get Synced

```
Users/len/Projects/.backups/   # Local only (7-day auto-cleanup)
.git/                          # Git handles this
.obsidian/workspace*           # Machine-specific
.DS_Store                      # macOS metadata
Thumbs.db                      # Windows metadata
*.tmp, *.log                   # Temporary files
```

---

## Installation

### macOS (Len's Machine)
```bash
# Install via Homebrew
brew install syncthing

# Or download from: https://syncthing.net/downloads/
```

### Windows (Wife's Machine)
1. Download from: https://syncthing.net/downloads/
2. Install SyncTrayzor (recommended GUI)
3. Or use official installer

---

## Configuration

### Step 1: Initial Setup (Both Machines)

**macOS:**
```bash
# Start Syncthing
syncthing

# Opens browser at: http://127.0.0.1:8384
```

**Windows:**
- Launch SyncTrayzor
- Opens automatically

### Step 2: Connect Machines

1. **On Len's Mac:**
   - Go to Actions → Show ID
   - Copy Device ID

2. **On Wife's Windows:**
   - Go to Actions → Add Remote Device
   - Paste Len's Device ID
   - Give it a name: "Len's Mac"

3. **On Len's Mac:**
   - Accept connection request from Wife's Windows
   - Give it a name: "Wife's Windows"

### Step 3: Add Folders to Sync

**On Len's Mac:**

1. **Add Projects Folder:**
   - Click "Add Folder"
   - Folder Path: `/Users/len/Apex_Next/Users/len/Projects`
   - Folder Label: `Len_Projects`
   - Share with: Wife's Windows
   - Click "Save"

2. **Add Archive Folder:**
   - Click "Add Folder"
   - Folder Path: `/Users/len/Apex_Next/Users/len/Archive`
   - Folder Label: `Len_Archive`
   - Share with: Wife's Windows
   - Click "Save"

3. **Add Config Folder:**
   - Click "Add Folder"
   - Folder Path: `/Users/len/Apex_Next/Users/len/Config`
   - Folder Label: `Len_Config`
   - Share with: Wife's Windows
   - Click "Save"

**On Wife's Windows:**

1. Accept each folder share request
2. Choose local paths:
   - `C:\Users\Wife\Apex_Next\Users\len\Projects`
   - `C:\Users\Wife\Apex_Next\Users\len\Archive`
   - `C:\Users\Wife\Apex_Next\Users\len\Config`

### Step 4: Configure Ignore Patterns

**For each synced folder, add these ignore patterns:**

```
// Backup folders (local only)
.backups
**/.backups

// Git repositories
.git
**/.git

// Obsidian workspace (machine-specific)
.obsidian/workspace.json
.obsidian/workspace
.obsidian/workspace-mobile.json
.obsidian/cache

// OS metadata
.DS_Store
Thumbs.db
desktop.ini
._*

// Temporary files
*.tmp
*.log
*.swp
*.swo
*~

// Node modules (if any)
node_modules
**/node_modules
```

---

## Network Configuration

### Local Network (Recommended)

**Both machines on same network:**
- Syncthing discovers automatically
- Fast sync speeds
- No internet required
- Most secure

**Settings:**
- Enable "Local Discovery" (default: ON)
- Enable "Global Discovery" (optional: OFF for privacy)
- Enable "Relay" (optional: OFF if always on same network)

### Remote Access (Optional)

**If machines are on different networks:**
- Enable "Global Discovery"
- Enable "Relay" (uses Syncthing's relay servers)
- Or configure port forwarding (advanced)

---

## Sync Modes

### Send & Receive (Default - Recommended)

**Use for:**
- `Projects/` - Both can edit
- `Archive/` - Both can add files
- `Config/` - Both can modify settings

**Behavior:**
- Changes on either machine sync to other
- Conflicts create `.sync-conflict` files
- Most flexible

### Send Only

**Use for:**
- One-way sync (e.g., backup to NAS)

### Receive Only

**Use for:**
- Read-only access on one machine

---

## Conflict Resolution

**When same file edited on both machines:**

1. Syncthing creates: `filename.sync-conflict-YYYYMMDD-HHMMSS.ext`
2. Review both versions
3. Keep the correct one
4. Delete the conflict file

**Prevent conflicts:**
- Communicate who's editing what
- Use Obsidian's sync for notes (if needed)
- Git for code (commit before syncing)

---

## Performance Tuning

### For Large Files (Game Assets, Videos)

**Settings → Folder → Advanced:**
- File Pull Order: `Random` (better for large files)
- Scanning: Adjust interval (default: 60s)
- Versioning: Keep old versions (optional)

### For Many Small Files (Code, Notes)

**Settings → Folder → Advanced:**
- File Pull Order: `Alphabetic` (better for small files)
- Scanning: Keep default (60s)
- Watch for Changes: Enable (faster detection)

---

## Monitoring

### Check Sync Status

**macOS:**
```bash
# Open web UI
open http://127.0.0.1:8384
```

**Windows:**
- SyncTrayzor shows status in system tray

### Verify Sync

1. Create test file on one machine
2. Wait ~60 seconds
3. Check appears on other machine
4. Delete test file

---

## Backup Strategy with Syncthing

### Layer 1: Syncthing (Real-time sync)
- **What:** Active projects between machines
- **Purpose:** Collaboration and redundancy
- **Frequency:** Real-time

### Layer 2: Time Machine (macOS)
- **What:** Full system backup
- **Purpose:** Disaster recovery
- **Frequency:** Hourly

### Layer 3: Windows Backup (Windows)
- **What:** Full system backup
- **Purpose:** Disaster recovery
- **Frequency:** Daily/Weekly

### Layer 4: Offsite Backup
- **What:** Critical data
- **Purpose:** Ultimate safety
- **Frequency:** Your schedule

---

## Troubleshooting

### Sync Not Working

1. **Check both machines are online**
2. **Check firewall settings:**
   - macOS: System Preferences → Security → Firewall → Allow Syncthing
   - Windows: Windows Defender → Allow Syncthing
3. **Check folder paths exist**
4. **Restart Syncthing**

### Slow Sync

1. **Check network speed**
2. **Disable global discovery** (use local only)
3. **Adjust scan interval** (increase to 300s)
4. **Check CPU usage** (pause other apps)

### Conflicts

1. **Review `.sync-conflict` files**
2. **Merge changes manually**
3. **Delete conflict files**
4. **Communicate before editing shared files**

---

## Security

### Local Network Only (Most Secure)

**Settings:**
- Local Discovery: ON
- Global Discovery: OFF
- Relay: OFF
- NAT Traversal: OFF

**Result:**
- Only works on same network
- No data leaves your network
- Fastest and most secure

### With Remote Access

**Settings:**
- Enable TLS encryption (default: ON)
- Use strong device names
- Don't share device IDs publicly

---

## Advanced: Selective Sync

**Sync only specific client folders:**

**On Wife's Windows (if she only needs specific clients):**

1. Don't sync entire `Projects/` folder
2. Instead, sync individual client folders:
   - `Users/len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick`
   - `Users/len/Projects/Consulting/Clients/Tim_Smith`

**Benefit:**
- Saves space on her machine
- Only syncs what she needs

---

## Maintenance

### Weekly
- Check sync status
- Review conflicts (if any)
- Verify important files synced

### Monthly
- Check disk space on both machines
- Review ignore patterns
- Update Syncthing (if new version)

### Yearly
- Review what's being synced
- Clean up old files
- Update documentation

---

## Future: Multi-User Setup

**When wife needs her own workspace:**

```
Apex_Next/
└── Users/
    ├── len/
    │   ├── Projects/    # Synced to wife's machine
    │   └── Archive/
    └── wife/
        ├── Projects/    # Her own workspace
        └── Archive/
```

**Each user:**
- Has own Syncthing folders
- Can choose what to share
- Independent workspaces

---

## Quick Reference

### Start Syncthing

**macOS:**
```bash
syncthing
```

**Windows:**
- Launch SyncTrayzor

### Web UI

**Both platforms:**
- http://127.0.0.1:8384

### Stop Syncthing

**macOS:**
```bash
# Ctrl+C in terminal
# Or: killall syncthing
```

**Windows:**
- Close SyncTrayzor

---

## Resources

- **Official Docs:** https://docs.syncthing.net/
- **Forum:** https://forum.syncthing.net/
- **GitHub:** https://github.com/syncthing/syncthing

---

**Questions or issues?** Update this document with solutions found.
