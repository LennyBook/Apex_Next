# Session Template Workflow

**Purpose:** Efficient workflow for managing client session templates and placeholders

---

## Template Format

### Future Sessions (Not Yet Scheduled)
```markdown
### 📆 Session Monday 17/11/2025
**Time:** TBA  
**Invoice:** Not Created

**Completed:**
- [ ] TBA
```

**Why TBA:**
- ✅ Clear placeholder (To Be Announced/Assigned)
- ✅ Consistent across all fields
- ✅ Easy to search and replace
- ✅ Industry standard abbreviation

### Completed Sessions
```markdown
### 📆 Session: Monday 13/10/2025
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 1 hours. Total = 6.75 hours  
**Invoice:** BF13102025 **·** **Created:** 13/10/2025 **·** **Sent:** TBA **·** **Paid:** TBA

**Completed:**
- [x] Task description ✅ 2025-10-13
```

---

## Workflow Actions

### 1. 📝 Prepare Session (Before Session)
**Button:** `📝 Prepare Session` in Actions

**What it does:**
1. Finds next session with `TBA` placeholders
2. Prompts for session details:
   - Start time (e.g., 7:00 AM)
   - End time (e.g., 1:00 PM)
   - In-person hours
   - Remote hours
3. Calculates total hours
4. Updates **Time:** line
5. Leaves **Completed:** as `TBA` for you to fill during session

**When to use:** Day before or morning of session

---

### 2. ✅ Move Tasks (After Session)
**Button:** `✅ Move Tasks` in Actions

**What it does:**
1. Finds completed tasks in Ongoing Tasks section
2. Moves them to current session's Completed section
3. Marks tasks with completion date
4. Cleans up Ongoing Tasks

**When to use:** End of session or next day

---

### 3. 💰 Invoice (When Ready to Bill)
**Button:** `💰 Invoice` in Actions

**What it does:**
1. Finds unbilled sessions
2. Generates HTML invoice
3. Updates invoice numbers
4. Marks sessions as billed

**When to use:** Weekly or when ready to send invoice

---

## Template Consistency

### Bold Labels Pattern
**All status labels should be bold for readability:**

✅ **Correct:**
```markdown
**Invoice:** BF13102025 **·** **Created:** 13/10/2025 **·** **Sent:** TBA **·** **Paid:** TBA
```

❌ **Incorrect:**
```markdown
**Invoice:** BF13102025 **·** Created: 13/10/2025 **·** Sent: TBA **·** Paid: TBA
```

### Separator Pattern
**Use bold middle dots (`**·**`) not pipes (`|`):**

✅ **Correct:** `**·**`  
❌ **Incorrect:** `|`

**Why:** Pipes cause link checker false positives

---

## Token Efficiency

**Why scripts instead of manual instructions:**

1. **Token savings:** One button click vs. explaining steps each time
2. **Consistency:** Script ensures same format every time
3. **Speed:** Instant vs. back-and-forth clarification
4. **Reliability:** No human error in formatting
5. **Scalability:** Works for all clients with same pattern

**Example:**
- Manual: ~500 tokens per session prep (explain, clarify, execute)
- Script: ~50 tokens (click button, confirm)
- **Savings: 90% fewer tokens**

---

## Future Enhancements

### Planned Scripts
1. **📧 Email Invoice** - Send invoice directly from dashboard
2. **📨 General Check-in** - Template email for client check-ins
3. **📅 Quarterly Update** - Quarterly summary email
4. **📆 Annual Review** - Annual review and planning

### Sentinel Integration
- Detect sessions with `TBA` that are past due
- Warn if session completed but not invoiced
- Track average session duration per client
- Alert if unbilled hours exceed threshold

---

## Setup in Obsidian

### Shell Commands Plugin

**Add command:**
1. Settings → Shell Commands
2. Add new command
3. Command: `/Users/len/Apex_Next/System/Config/shell/prepare_next_session.sh Bronwyn`
4. Alias: `Prepare Bronwyn Session`
5. Get command ID
6. Update dashboard button href

**Button format:**
```html
<a href="obsidian://shell-commands?vault=Projects&execute=COMMAND_ID" 
   title="Prepare next session template">📝 Prepare Session</a>
```

---

**Created:** 17/10/2025  
**Status:** Script ready, needs Obsidian shell command setup  
**See also:** `move_completed_tasks.sh`, `generate_invoice.py`
