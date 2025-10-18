# Apple Calendar Sync - Complete Setup Guide

**Date:** 2025-10-18  
**Status:** Ready to Install

## Three Ways to Sync

### **1. Auto-Sync on Save** ⚡ (Recommended)
- Watches client files
- Syncs immediately when you save
- Runs in background
- Lightweight overhead

### **2. Manual Button** 🔘
- Click button in Obsidian
- Syncs on demand
- Full control

### **3. Daily Cron** 📅
- Runs once per day
- Backup option
- Catches any missed syncs

---

## Quick Start

### **Option A: Auto-Sync (Recommended)**

**1. Install:**
```bash
/Users/len/Apex_Next/System/Scripts/install_calendar_sync.sh
```

**2. Test:**
- Edit Bronwyn's dashboard
- Save the file
- Check Apple Calendar (event should appear)

**3. Done!**
- Syncs automatically on every save
- Starts on login
- Runs in background

---

### **Option B: Manual Button Only**

**1. Add to Obsidian Shell Commands:**
- Settings → Community plugins → Shell commands
- Add new command:
  - **Shell command:** `/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh {{file_path:absolute}}`
  - **Alias:** Sync to Calendar
  - **ID:** (auto-generated)

**2. Add button to Bronwyn's dashboard:**
```markdown
<a href="obsidian://shell-commands?vault=Projects&execute=COMMAND_ID" title="Sync to Apple Calendar">📅 Sync Calendar</a>
```
(Replace COMMAND_ID with the actual ID from Shell Commands)

**3. Click button to sync**

---

### **Option C: Daily Cron**

**1. Edit crontab:**
```bash
crontab -e
```

**2. Add line:**
```
0 8 * * * /Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh >> /Users/len/Apex_Next/Users/Len/Projects/.logs/cron_sync.log 2>&1
```

**3. Save and exit**
- Runs every day at 8:00 AM
- Syncs all clients

---

## How It Works

### **File Watcher (Auto-Sync)**
1. `fswatch` monitors client files
2. When you save a file, it detects the change
3. Runs sync script in background
4. Updates Apple Calendar
5. No manual intervention needed

**Overhead:**
- Minimal CPU usage (only on file save)
- ~10-20 MB RAM
- Instant sync (< 1 second)

### **Sync Script**
1. Reads tasks with `📅` and `⏰`
2. Extracts date, time, description
3. Checks if event exists in Apple Calendar
4. Creates event if new
5. Skips if already exists (no duplicates)

---

## Installation Steps

### **1. Install fswatch** (if not already installed)
```bash
brew install fswatch
```

### **2. Run installer**
```bash
/Users/len/Apex_Next/System/Scripts/install_calendar_sync.sh
```

### **3. Verify it's running**
```bash
launchctl list | grep com.apex.calendar-sync
```

Should show the service running.

### **4. Test it**
1. Edit Bronwyn's dashboard
2. Add a test task: `- [ ] Test 20-10-2025 📅 2025-10-20 ⏰ 10:00 (18:00 SYD)`
3. Save the file
4. Check Apple Calendar
5. Event should appear in "Obsidian Clients" calendar

### **5. Set up notifications**
1. Open Apple Calendar
2. Right-click "Obsidian Clients" calendar
3. Get Info
4. Set default alert (e.g., "1 day before")

---

## Logs

Check logs to see what's happening:

```bash
# Main sync log
tail -f /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync.log

# Stdout
tail -f /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync_stdout.log

# Stderr (errors)
tail -f /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync_stderr.log
```

---

## Management Commands

### **Stop auto-sync:**
```bash
launchctl unload ~/Library/LaunchAgents/com.apex.calendar-sync.plist
```

### **Start auto-sync:**
```bash
launchctl load ~/Library/LaunchAgents/com.apex.calendar-sync.plist
```

### **Check status:**
```bash
launchctl list | grep com.apex.calendar-sync
```

### **Manual sync all clients:**
```bash
/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh
```

### **Manual sync one client:**
```bash
/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh /path/to/Client_Dashboard.md
```

---

## Workflow

### **Adding New Sessions**
1. Run "Add Future Sessions" in Obsidian
2. Save file (auto-syncs if enabled)
3. Or click "Sync Calendar" button
4. Events appear in Apple Calendar
5. Get notifications before sessions

### **Daily Routine**
1. Get notification from Apple Calendar
2. Click notification → See session details
3. Open Obsidian → Click session link
4. Work with client
5. Mark task complete in Obsidian

---

## Troubleshooting

### **Auto-sync not working**
1. Check if service is running: `launchctl list | grep com.apex`
2. Check logs for errors
3. Verify fswatch is installed: `which fswatch`
4. Restart service: `launchctl unload/load`

### **Events not appearing**
1. Check Apple Calendar permissions
2. Verify "Obsidian Clients" calendar exists
3. Run manual sync to test
4. Check logs for errors

### **Duplicate events**
1. Script checks for duplicates by title and date
2. If duplicates appear, delete calendar and re-sync
3. Check logs to see what's happening

---

## Performance

### **Auto-Sync Overhead**
- **CPU:** Minimal (only on file save)
- **RAM:** ~10-20 MB
- **Disk:** Log files grow slowly
- **Network:** None (local only)

### **Sync Speed**
- Single client: < 1 second
- All clients: 2-5 seconds
- No noticeable lag

---

## Recommended Setup

**For your workflow:**
1. ✅ **Enable auto-sync** (install_calendar_sync.sh)
2. ✅ **Add manual button** (for immediate sync if needed)
3. ✅ **Set up daily cron** (backup, catches any missed syncs)

**This gives you:**
- Automatic sync on save (primary)
- Manual override button (control)
- Daily backup sync (safety net)

---

## Next Steps

1. Run installer: `./install_calendar_sync.sh`
2. Test with Bronwyn's dashboard
3. Verify Apple Calendar shows events
4. Set up notifications
5. Add manual button to dashboard (optional)
6. Set up daily cron (optional)

---

**Once installed, your workflow is:**
1. Add sessions in Obsidian
2. Save file (auto-syncs)
3. Get Apple notifications
4. Work with clients
5. Everything stays in sync automatically!
