# Obsidian Tasks Plugin - Setup Guide

**Date:** 2025-10-18  
**Status:** Active - Replaces Reminders Plugin

## Why Tasks Plugin?

✅ **Calendar integration** - See tasks on calendar dates  
✅ **Links work in Reading mode** - Proper UX!  
✅ **Hover previews** - Hover over task links to see file content  
✅ **Click to navigate** - Click tasks to jump to files  
✅ **More powerful** - Better queries, filtering, sorting  
✅ **Better maintained** - Active development, regular updates

## Task Format

### Basic Task with Due Date
```markdown
- [ ] Task description 📅 2025-10-20
```

### Task with Due Date and Time
```markdown
- [ ] Bronwyn Session 📅 2025-10-20 ⏰ 06:00
```

### All Date Types
- `📅 YYYY-MM-DD` = Due date (shows on calendar)
- `⏳ YYYY-MM-DD` = Scheduled date (when to start)
- `🛫 YYYY-MM-DD` = Start date
- `✅ YYYY-MM-DD` = Completion date (auto-added when done)
- `⏰ HH:MM` = Time

## Using the Calendar

### Open Calendar
1. **Right sidebar** → Click calendar icon
2. Or: **Command Palette** (Cmd+P) → "Calendar: Open"

### View Tasks
- **Dots on dates** = Tasks due that day
- **Click date** = See all tasks for that day
- **Hover over task** = Preview file content
- **Click task** = Jump to file

### Navigation
- **Today button** = Jump to current date
- **Arrow keys** = Navigate months
- **Click date** = Jump to that day

## Querying Tasks

### Show All Due Tasks
```markdown
```tasks
not done
due before tomorrow
```
```

### Show This Week's Sessions
```markdown
```tasks
description includes Bronwyn
due this week
```
```

### Show Overdue Tasks
```markdown
```tasks
not done
due before today
```
```

## Our Setup

### Client Sessions
Format: `- [ ] [[#📆 Date|Client Session]] - Time details 📅 YYYY-MM-DD ⏰ HH:MM`

Example:
```markdown
- [ ] [[#📆 Monday 20/10/2025|Bronwyn Session]] - 6:00 AM SK / 3:00 PM SYD 📅 2025-10-20 ⏰ 06:00
```

### Scripts Updated
- `add_future_sessions_bronwyn.sh` - Now generates Tasks format
- Future sessions automatically appear on calendar

## Migration Complete

✅ Converted all reminders to Tasks format  
✅ Script updated to use Tasks format  
✅ Calendar plugin enabled  
✅ Reminders plugin can be disabled

## Next Steps

1. **Reload Obsidian**
2. **Open Calendar** (right sidebar)
3. **Click on dates** to see tasks
4. **Disable Reminders plugin:**
   - Settings → Community plugins
   - Find "Reminder"
   - Toggle OFF

## Benefits

### Before (Reminders Plugin)
- ❌ Links only work in Edit mode
- ❌ No calendar view
- ❌ Limited functionality
- ❌ Poor UX design

### After (Tasks Plugin)
- ✅ Links work in Reading mode
- ✅ Calendar view with dots
- ✅ Hover previews work
- ✅ Click to navigate
- ✅ Powerful queries
- ✅ Better maintained

---

**Recommendation:** Disable Reminders plugin and use Tasks + Calendar exclusively.
