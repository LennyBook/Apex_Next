# Obsidian Calendar & Reminders Setup

**Purpose:** Configure Obsidian to show dual time zones and send session reminders  
**Last Updated:** 17/10/2025

---

## 🎯 Your Requirements

1. **Always know what time it is in both zones** (Slovakia + Sydney)
2. **Get reminders before sessions** with both time zones shown
3. **Get reminder before Oct 26** about time change
4. **Match Apple Calendar** for consistency

---

## 📅 Obsidian Calendar Plugin Setup

### Option 1: World Clock in Dashboard (Recommended)

Add this to the top of your Consulting Dashboard or Bronwyn's Dashboard:

```markdown
## 🌍 Current Time

**Slovakia:** `= date(now).toFormat("HH:mm")`  
**Sydney:** `= date(now + dur("9 hours")).toFormat("HH:mm")` (Oct 5-25)  
**Sydney:** `= date(now + dur("10 hours")).toFormat("HH:mm")` (Oct 26+)

**Time Difference:** 9 hours (until Oct 26, then 10 hours)
```

### Option 2: Use Obsidian Calendar Plugin Settings

1. Open **Settings** → **Calendar**
2. Under **Time Format**, set to: `HH:mm`
3. Enable **Show week numbers**
4. Set **Week starts on**: Monday

### Option 3: Custom CSS for Dual Time Display

Create a CSS snippet to show both times in calendar events:

```css
/* Dual timezone display in calendar */
.calendar-event::after {
    content: " (Sydney: " attr(data-sydney-time) ")";
    color: var(--text-muted);
    font-size: 0.9em;
}
```

---

## 🔔 Obsidian Reminders Plugin Setup

### Install & Configure

1. **Install Reminders Plugin:**
   - Settings → Community Plugins → Browse
   - Search "Reminders"
   - Install and Enable

2. **Configure Settings:**
   - Open Settings → Reminders
   - **Reminder Format:** `(@YYYY-MM-DD HH:mm)`
   - **Default Reminder Time:** 06:00
   - **Show in Sidebar:** ✅ Enabled
   - **Notification Sound:** ✅ Enabled
   - **Show Desktop Notifications:** ✅ Enabled

3. **Test Notification:**
   - Create a test reminder: `- [ ] Test (@2025-10-17 17:30)`
   - Check if notification appears

---

## 📋 Session Reminders Format

### In Bronwyn's Dashboard

**Current Format (Already Added):**
```markdown
- [ ] Session: Monday 20/10/2025 - 6:00 AM Slovakia / 3:00 PM Sydney (@2025-10-20 06:00)
- [ ] Session: Monday 27/10/2025 - 6:00 AM Slovakia / 4:00 PM Sydney (@2025-10-27 06:00)
- [ ] Session: Monday 03/11/2025 - 6:00 AM Slovakia / 4:00 PM Sydney (@2025-11-03 06:00)
```

**What This Does:**
- ✅ Shows both time zones in the reminder text
- ✅ Triggers notification at 6:00 AM Slovakia time
- ✅ Appears in Obsidian sidebar
- ✅ Desktop notification pops up

### DST Change Reminder

**Already Added:**
```markdown
- [ ] ⏰ Time Change Tomorrow: Slovakia falls back Oct 26 - Bronwyn's time shifts to 4:00 PM Sydney (you stay 6:00 AM) (@2025-10-25 18:00)
```

**What This Does:**
- ✅ Reminds you at 6:00 PM on Oct 25 (day before change)
- ✅ Clear message about what changes
- ✅ Confirms your time stays at 6:00 AM

---

## 📱 Apple Calendar Integration

### Session Events Format

**Event 1: Monday, October 20, 2025**
```
Title: Bronwyn Session - 6:00 AM Slovakia / 3:00 PM Sydney
Start: October 20, 2025 @ 6:00 AM
End: October 20, 2025 @ 12:00 PM (adjust as needed)
Alert: 15 minutes before
Repeat: None
Time Zone: Europe/Bratislava
Notes: 
- 6:00 AM Slovakia = 3:00 PM Sydney
- 9-hour time difference
- Last session before time change
```

**Event 2: Monday, October 27, 2025**
```
Title: Bronwyn Session - 6:00 AM Slovakia / 4:00 PM Sydney
Start: October 27, 2025 @ 6:00 AM
End: October 27, 2025 @ 12:00 PM
Alert: 15 minutes before
Repeat: Weekly (every Monday)
Time Zone: Europe/Bratislava
Notes:
- 6:00 AM Slovakia = 4:00 PM Sydney
- 10-hour time difference (after Oct 26 change)
- Bronwyn's time shifted to 4:00 PM
```

### DST Change Reminder

**Reminder: Saturday, October 25, 2025**
```
Title: ⏰ Time Change Tomorrow - Slovakia Falls Back
Date: October 25, 2025 @ 6:00 PM
Alert: At time of event
Notes:
- Slovakia ends DST tomorrow (Oct 26 @ 3:00 AM → 2:00 AM)
- Time difference becomes 10 hours (was 9)
- Monday's session: Bronwyn shifts to 4:00 PM Sydney
- You stay at 6:00 AM Slovakia
- Update recurring calendar events
```

---

## 🌍 Time Zone Reference Widget

### Add to Dashboard

Create a simple reference table you can always see:

```markdown
## 🕐 Time Zone Quick Reference

| Your Time (Slovakia) | Sydney Time | Difference | Period |
|---------------------|-------------|------------|--------|
| 6:00 AM | 3:00 PM | +9 hours | Oct 5-25, 2025 |
| 6:00 AM | 4:00 PM | +10 hours | Oct 26 - Mar 28, 2026 |
| 6:00 AM | 3:00 PM | +9 hours | Mar 29 - Apr 4, 2026 |
| 7:00 AM | 3:00 PM | +8 hours | Apr 5 - Oct 3, 2026 |

**Current:** Oct 17, 2025 → 6:00 AM Slovakia = 3:00 PM Sydney (9 hours)
```

---

## 🔧 Advanced: Dataview Time Converter

If you want a live time converter in Obsidian:

```markdown
## 🌍 Live Time Converter

**Current Time (Slovakia):** `= date(now).toFormat("HH:mm")`

**Sydney Time:**
- If Oct 5-25: `= date(now + dur("9 hours")).toFormat("HH:mm")`
- If Oct 26-Mar 28: `= date(now + dur("10 hours")).toFormat("HH:mm")`
- If Mar 29-Apr 4: `= date(now + dur("9 hours")).toFormat("HH:mm")`
- If Apr 5-Oct 4: `= date(now + dur("8 hours")).toFormat("HH:mm")`

**Time Until Next Session:**
`= date("2025-10-20T06:00") - date(now)`
```

---

## ✅ Setup Checklist

### Obsidian Setup
- [ ] Install Reminders plugin
- [ ] Configure notification settings
- [ ] Test reminder notification
- [ ] Add world clock to dashboard (optional)
- [ ] Verify reminders appear in sidebar

### Calendar Setup
- [ ] Add Oct 20 session to Apple Calendar (6:00 AM / 3:00 PM Sydney)
- [ ] Add Oct 27 session to Apple Calendar (6:00 AM / 4:00 PM Sydney)
- [ ] Set Oct 27+ as recurring weekly event
- [ ] Add Oct 25 DST reminder to Apple Calendar
- [ ] Verify time zones are correct (Europe/Bratislava)

### Verification
- [ ] Check Obsidian reminder shows in sidebar
- [ ] Check desktop notification works
- [ ] Check Apple Calendar syncs correctly
- [ ] Verify both show same times
- [ ] Test notification sound

---

## 🎯 How It Works

### Morning of Session (e.g., Oct 20 @ 6:00 AM)

**5:45 AM:**
- 📱 Apple Calendar: "15 minutes before Bronwyn Session"
- 💻 Obsidian: Desktop notification appears
- 📋 Obsidian Sidebar: Shows upcoming reminder

**6:00 AM:**
- ⏰ Session starts
- You know it's 3:00 PM in Sydney (shown in both calendars)

### Day Before Time Change (Oct 25 @ 6:00 PM)

**6:00 PM:**
- 📱 Apple Calendar: "Time Change Tomorrow"
- 💻 Obsidian: Desktop notification
- 📝 Reminder: "Bronwyn shifts to 4:00 PM Sydney, you stay 6:00 AM"

**Action:**
- Update recurring Apple Calendar event (change Sydney time to 4:00 PM)
- Obsidian reminders already correct (already show 4:00 PM for Oct 27+)

---

## 📊 Benefits

✅ **Always know both times** - No mental math needed  
✅ **Never miss a session** - Dual notifications (Obsidian + Apple)  
✅ **Proactive DST alerts** - Reminded day before change  
✅ **Consistent across devices** - Same info in Obsidian and Apple Calendar  
✅ **Clear communication** - Both times shown in every reminder  

---

## 🆘 Troubleshooting

### Obsidian Reminders Not Showing?

1. **Check Plugin Enabled:**
   - Settings → Community Plugins → Reminders (should be enabled)

2. **Check Reminder Format:**
   - Must be: `(@YYYY-MM-DD HH:mm)`
   - Example: `(@2025-10-20 06:00)`

3. **Check Notification Settings:**
   - Settings → Reminders → Show Desktop Notifications (enabled)
   - System Preferences → Notifications → Obsidian (allowed)

4. **Refresh Obsidian:**
   - Cmd+R to reload
   - Check sidebar for reminders list

### Apple Calendar Not Syncing?

1. **Check Time Zone:**
   - Event should be in "Europe/Bratislava" time zone
   - Not "Floating" or "UTC"

2. **Check iCloud Sync:**
   - System Preferences → Apple ID → iCloud → Calendars (enabled)

3. **Check Calendar Selection:**
   - Make sure event is in synced calendar (not "On My Mac")

### Times Don't Match?

1. **Check Current Period:**
   - Oct 5-25: 9-hour difference
   - Oct 26+: 10-hour difference

2. **Verify DST Status:**
   - Slovakia: DST ends Oct 26
   - Sydney: DST started Oct 5

3. **Use Reference Table:**
   - Check "Time Zone Quick Reference" in dashboard

---

## 📝 Quick Copy-Paste Templates

### For Obsidian (Future Sessions)

```markdown
- [ ] Session: Monday DD/MM/YYYY - 6:00 AM Slovakia / 3:00 PM Sydney (@YYYY-MM-DD 06:00)
```

### For Apple Calendar (Future Sessions)

```
Title: Bronwyn Session - 6:00 AM Slovakia / 3:00 PM Sydney
Start: [Date] @ 6:00 AM
Alert: 15 minutes before
Time Zone: Europe/Bratislava
```

---

**Last Updated:** 17/10/2025  
**Next Review:** After Oct 26 time change
