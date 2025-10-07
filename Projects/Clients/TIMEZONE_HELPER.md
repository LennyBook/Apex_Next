# Timezone Helper - Slovakia ↔ Sydney

**Purpose:** Quick reference for scheduling client sessions across timezones

---

## Current Time Difference

**Right Now (October 2025):**
- **Slovakia:** CEST (Central European Summer Time) - UTC+2
- **Sydney:** AEDT (Australian Eastern Daylight Time) - UTC+11
- **Difference:** 9 hours (Sydney ahead)

**Example:**
- 07:00 Bratislava = 16:00 Sydney
- 08:00 Bratislava = 17:00 Sydney

---

## Typical Session Times

### Bronwyn (Most Common)

**Your Summer (Slovakia DST, March-October):**
- **Sydney 15:00 (3:00PM)** = **Bratislava 06:00 (6:00AM)**
- **Sydney 16:00 (4:00PM)** = **Bratislava 07:00 (7:00AM)** ← Most common

**Your Winter (Slovakia Standard, November-February):**
- **Sydney 15:00 (3:00PM)** = **Bratislava 05:00 (5:00AM)**
- **Sydney 16:00 (4:00PM)** = **Bratislava 06:00 (6:00AM)**

---

## DST Transition Periods

### When Clocks Change

**Sydney DST:**
- **Starts:** First Sunday in October (clocks forward 1 hour)
- **Ends:** First Sunday in April (clocks back 1 hour)

**Slovakia DST:**
- **Starts:** Last Sunday in March (clocks forward 1 hour)
- **Ends:** Last Sunday in October (clocks back 1 hour)

### Transition Confusion Period

**~1 Month Gap (March-April and October-November):**
- One location changes DST before the other
- Time difference shifts by 1 hour during this period
- **Be extra careful scheduling during these months**

---

## Quick Reference Table

| Slovakia Time | Sydney Time (Summer) | Sydney Time (Winter) |
|---------------|---------------------|---------------------|
| 05:00 | 14:00 | 15:00 |
| 06:00 | 15:00 | 16:00 |
| 07:00 | 16:00 | 17:00 |
| 08:00 | 17:00 | 18:00 |
| 09:00 | 18:00 | 19:00 |
| 10:00 | 19:00 | 20:00 |

**Note:** "Summer" = Slovakia CEST (March-October), "Winter" = Slovakia CET (November-February)

---

## Scheduling Best Practices

### For Weekly Sessions (Bronwyn)

**Preferred Times:**
- **Sydney 15:00-16:00** (3:00PM-4:00PM)
- **Bratislava 06:00-08:00** (6:00AM-8:00AM depending on season)

**Avoid:**
- Very early Bratislava time (<06:00)
- Very late Sydney time (>18:00 - Bronwyn's evening)

### For Quarterly Sessions (Other Clients)

**Flexible scheduling:**
- Check current time difference
- Confirm with client before session
- Send reminder with both times

---

## Obsidian Calendar Integration

**When creating appointments, use this format:**

```markdown
## Bronwyn Session - 14/10/2025
**Sydney Time:** 15:00 (3:00PM)
**Bratislava Time:** 06:00 (6:00AM)
**Duration:** ~5 hours
**Type:** Weekly session (computer + yoga)
```

**Dataview query to show upcoming sessions:**

```dataview
TABLE 
  sydney_time as "Sydney",
  bratislava_time as "Bratislava",
  duration as "Duration"
FROM "Projects/Clients"
WHERE file.name = "appointments"
AND date >= date(today)
SORT date ASC
LIMIT 10
```

---

## Quick Conversion

**To convert Sydney → Bratislava:**

**Current Period (October 2025):**
- Sydney time - 9 hours = Bratislava time
- Example: 16:00 Sydney - 9 = 07:00 Bratislava

**Check DST status:**
- If unsure, use: https://www.timeanddate.com/worldclock/converter.html
- Or ask AI: "What time is 3PM Sydney in Bratislava on [date]?"

---

## Notes

- Always confirm time with client day before session
- Send calendar invite with both times
- During DST transition months (March, April, October, November), double-check
- Bronwyn is flexible if time needs to shift by 30-60 minutes

---

**Last Updated:** 07/10/2025  
**Next DST Change:** Last Sunday October 2025 (Slovakia ends DST)
