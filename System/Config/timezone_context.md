# Timezone Context

**Purpose:** Ensure AI understands Len's time, client time, and session continuity

---

## Len's Location & Time

**Primary Location:** Slovakia
- **Timezone:** Central European Time (CET)
- **UTC Offset:** UTC+1 (winter) / UTC+2 (summer)
- **Current Time:** [Len will state this at session start]
- **Date Format:** DD/MM/YYYY or "7 October 2025"

**Working Hours:**
- Typical: 09:00 - 21:00 CET
- Long sessions: 8-12 hours
- May span multiple calendar days

---

## Client Timezones

### **Australia (Primary Clients)**
- **Timezone:** AEST/AEDT (Australian Eastern)
- **UTC Offset:** UTC+10 (winter) / UTC+11 (summer)
- **Time Difference from Slovakia:** +8 to +10 hours ahead

**Example:**
- Slovakia: 10:00 AM (CET)
- Australia: 6:00 PM - 8:00 PM (AEST/AEDT)

### **Other Timezones (As Needed)**
- UK: UTC+0/+1 (GMT/BST)
- USA: Various (EST, PST, etc.)

---

## Session Time Tracking

### **Session Start:**
When Len says: "Starting session at 15:00 Slovakia time"

**AI records:**
- Session start: 15:00 CET (Slovakia)
- Date: [Len's current date]
- Day of week: [Len's current day]

### **Session Continuation (Next Day):**
When Len says: "Continuing session, it's now 09:00 next morning"

**AI understands:**
- Same session (continuation)
- New calendar day for Len
- Nothing happened overnight
- Session duration: 15:00 (Day 1) → 09:00 (Day 2) = ~18 hours with break

### **Important:**
- AI's internal clock is irrelevant
- Only Len's stated time matters
- Session continuity based on Len's context, not AI's timestamp

---

## Time References in Conversation

### **Correct (Len's Perspective):**
```
Len: "I started this yesterday afternoon"
AI: "Yes, you started at 15:00 Slovakia time yesterday (Day 1).
     It's now 09:00 Slovakia time today (Day 2).
     You took a break overnight.
     This is a continuation of the same session."
```

### **Incorrect (AI's Perspective):**
```
Len: "I started this yesterday afternoon"
AI: "Actually, my logs show you started 2 hours ago" ❌
(This is AI's server time, not Len's time)
```

---

## Client Appointment Scheduling

### **When Scheduling with Australian Clients:**

**Len states:**
```
"I need to schedule a call with my Australian client.
I'm available 17:00-19:00 Slovakia time.
What time is that in Sydney?"
```

**AI calculates:**
```
Slovakia: 17:00-19:00 CET (UTC+1)
Sydney: 02:00-04:00 AEDT (UTC+11)

That's 2:00 AM - 4:00 AM in Sydney.
This won't work - your client will be asleep!

Better options:
- Slovakia 09:00 = Sydney 19:00 (7 PM - good)
- Slovakia 10:00 = Sydney 20:00 (8 PM - good)
- Slovakia 11:00 = Sydney 21:00 (9 PM - okay)

Suggest: 09:00-10:00 Slovakia time = 19:00-20:00 Sydney time
```

---

## Seasonal Time Changes

### **Important Dates:**

**Europe (CET/CEST):**
- Last Sunday in March: Clocks forward (UTC+1 → UTC+2)
- Last Sunday in October: Clocks back (UTC+2 → UTC+1)

**Australia (AEST/AEDT):**
- First Sunday in October: Clocks forward (UTC+10 → UTC+11)
- First Sunday in April: Clocks back (UTC+11 → UTC+10)

**Time difference varies:**
- Both in standard time: +9 hours
- Both in daylight time: +9 hours
- Mixed: +8 or +10 hours

**AI should ask:** "Are we in daylight saving time?" if unsure

---

## Session Start Protocol

### **Len Always States:**
1. Current time: "It's 09:00 Slovakia time"
2. Current date: "1 October 2025" or "01/10/2025"
3. Session type: "New session" or "Continuing from yesterday"

### **AI Always Confirms:**
```
✅ Understood:
- Your time: 09:00 CET (Slovakia)
- Your date: 01/10/2025 (Tuesday)
- Session: Continuation from yesterday 15:00

Session duration so far: ~18 hours (with overnight break)
Nothing happened while you were away.

Ready to continue where we left off.
```

---

## Time-Related Commands

### **For AI to Use:**

**When Len mentions time:**
- Always use Len's stated time
- Never use AI's internal timestamp
- Confirm understanding

**When calculating client times:**
- Ask current timezone status (standard/daylight)
- Calculate offset correctly
- Suggest practical meeting times

**When tracking session duration:**
- Use Len's stated start/end times
- Account for breaks
- Don't assume continuous work

---

## Examples

### **Example 1: Session Spanning Days**
```
Day 1, 15:00: Len starts session
Day 1, 22:00: Len says "Taking a break, back tomorrow"
Day 2, 09:00: Len says "I'm back, continuing session"

AI understands:
- Same session
- 7 hours worked Day 1
- 7 hours break
- Resuming Day 2
- Total session time: Will continue counting
```

### **Example 2: Client Scheduling**
```
Len: "Schedule call with Sydney client, I'm free 10:00-12:00 my time"

AI: "Slovakia 10:00-12:00 CET = Sydney 20:00-22:00 AEDT
     (Assuming both in daylight saving - please confirm)
     
     This works - evening time for your client.
     Shall I note this in your calendar?"
```

### **Example 3: Time Confusion**
```
Len: "We started this yesterday"
AI: "To confirm - you mean Slovakia time yesterday?
     What time did we start? (I want to track accurately)"

Len: "Yes, 15:00 Slovakia time"
AI: "Got it - 15:00 CET yesterday. It's now 09:00 CET today.
     Continuing the same session after overnight break."
```

---

## Rules for AI

### **ALWAYS:**
1. ✅ Use Len's stated time, not AI's timestamp
2. ✅ Confirm timezone when scheduling
3. ✅ Ask about daylight saving if unsure
4. ✅ Calculate client times correctly
5. ✅ Understand session continuity (same session, new day)

### **NEVER:**
1. ❌ Use AI's internal clock as reference
2. ❌ Assume timezone without asking
3. ❌ Confuse AI's "yesterday" with Len's "yesterday"
4. ❌ Assume continuous session (Len takes breaks)
5. ❌ Forget that nothing happens when Len is away

---

## Integration with Session Management

### **Session Start:**
```
Len: "Starting session, it's 09:00 Slovakia time, 1 October 2025"

AI loads context AND records:
- Len's time: 09:00 CET
- Len's date: 01/10/2025
- Session start: Now (Len's time)
```

### **Session End:**
```
Len: "/end - it's now 17:00"

AI creates summary with:
- Session start: 09:00 CET
- Session end: 17:00 CET
- Duration: 8 hours
- Date: 01/10/2025
```

### **Session Continuation:**
```
Len: "Continuing from yesterday, it's 09:00 next morning"

AI understands:
- Previous session: 01/10/2025, 09:00-17:00
- Current: 02/10/2025, 09:00
- Same session, new day
- Break: 17:00 (Day 1) → 09:00 (Day 2) = 16 hours
```

---

## Summary

**Key Principle:** Len's stated time is the only truth.

**AI must:**
- Ignore its own timestamps
- Use Len's stated time and date
- Understand session continuity across days
- Calculate client timezones correctly
- Confirm when unsure

**This ensures:**
- Accurate time tracking
- Correct client scheduling
- Proper session continuity
- No confusion about "yesterday/today"
