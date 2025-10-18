# Apple Calendar Sync - Setup Guide

**Date:** 2025-10-18  
**Status:** Ready to Test

## Overview

Sync your Obsidian client tasks to Apple Calendar automatically. This gives you:
- ✅ System notifications for upcoming sessions
- ✅ Single source of truth (Obsidian client files)
- ✅ Apple Calendar integration
- ✅ Works across all Apple devices

## How It Works

1. **You maintain tasks in Obsidian** (Bronwyn's dashboard, etc.)
2. **Run sync script** (manual or automatic)
3. **Tasks appear in Apple Calendar** (in "Obsidian Clients" calendar)
4. **Apple sends you notifications** (based on your Calendar settings)

## Task Format Required

The script looks for tasks with this format:
```markdown
- [ ] Bronwyn Session 20-10-2025 📅 2025-10-20 ⏰ 06:00 (15:00 SYD)
```

**Required elements:**
- `- [ ]` - Unchecked task
- `📅 YYYY-MM-DD` - ISO date format
- `⏰ HH:MM` - 24-hour time

## Usage

### **Sync Single Client**
```bash
/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh /path/to/Client_Dashboard.md
```

### **Sync All Clients**
```bash
/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh
```

### **From Obsidian (Shell Commands Plugin)**
Add a button to client dashboards:
```markdown
<a href="obsidian://shell-commands?vault=Projects&execute=sync_client" title="Sync to Apple Calendar">📅 Sync Calendar</a>
```

## Setup Steps

### **1. Test the Script**
```bash
cd /Users/len/Apex_Next/System/Scripts
./sync_to_apple_calendar.sh /Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md
```

### **2. Check Apple Calendar**
1. Open Apple Calendar app
2. Look for "Obsidian Clients" calendar (created automatically)
3. Verify Bronwyn's sessions appear

### **3. Set Up Notifications**
In Apple Calendar:
1. Right-click "Obsidian Clients" calendar
2. Get Info
3. Set default alert (e.g., "1 day before" or "1 hour before")

### **4. Automate (Optional)**
Add to cron to run daily:
```bash
# Run every day at 8:00 AM
0 8 * * * /Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh
```

Or add button to Obsidian dashboard to sync manually.

## Features

### **Smart Sync**
- ✅ Checks if event already exists (no duplicates)
- ✅ Creates "Obsidian Clients" calendar automatically
- ✅ Handles multiple clients
- ✅ Skips invalid dates

### **What Gets Synced**
- ✅ All unchecked tasks with `📅` and `⏰`
- ✅ Client name in event title
- ✅ Correct date and time
- ✅ 1-hour duration (default)

### **What Doesn't Sync**
- ❌ Completed tasks (checked boxes)
- ❌ Tasks without dates
- ❌ Tasks without times

## Workflow

### **When You Add Sessions**
1. Run "Add Future Sessions" script in Obsidian
2. New sessions added to Bronwyn's dashboard
3. Run sync script
4. Sessions appear in Apple Calendar
5. Apple sends notifications

### **Daily Routine**
1. Check Apple Calendar for today's sessions
2. Get notification before session
3. Open Obsidian → Click session
4. Work with client
5. Mark task as complete in Obsidian

## Troubleshooting

### **Events Not Appearing**
- Check Apple Calendar permissions
- Verify "Obsidian Clients" calendar exists
- Run script with verbose output

### **Duplicate Events**
- Script checks for duplicates by title and date
- If duplicates appear, delete and re-sync

### **Wrong Time**
- Verify task has `⏰ HH:MM` in 24-hour format
- Check system timezone settings

## Benefits

### **Single Source of Truth**
- ✅ Obsidian client files = master data
- ✅ Apple Calendar = view/notifications
- ✅ No manual duplication

### **Cross-Device**
- ✅ Works on Mac, iPhone, iPad
- ✅ iCloud sync
- ✅ Notifications everywhere

### **Flexible**
- ✅ Manual sync when needed
- ✅ Automatic sync via cron
- ✅ Button in Obsidian

---

**Next Steps:**
1. Test sync script with Bronwyn's dashboard
2. Check Apple Calendar
3. Set up notifications
4. Add sync button to Obsidian (optional)
