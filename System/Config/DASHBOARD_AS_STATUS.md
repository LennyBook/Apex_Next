---
doc_type: system-design
purpose: "Dashboard as status + date-based tracking + escalation system"
last_updated: 2025-10-25
---

# Dashboard as Status - Complete Design

## Core Philosophy

**Files ARE the status. Location IS the status. Checkboxes ARE the tracking.**

You don't need separate tracking systems. The dashboard itself IS the single source of truth:

- **File location** = Current state (To Send → Sent → Paid)
- **Checkboxes** = What you've done (Created/Sent/Paid)
- **Dates in content** = When things are due
- **Grouped by project** = Organized by business area

---

## Part 1: Date-Based Tracking & Escalation

### The Problem
You have many dates across different dashboards:
- Session dates (already scheduled)
- Invoice due dates (payment pending)
- Task due dates (project deadlines)
- Event dates (meetings, milestones)
- Renewal dates (subscriptions, licenses)

**All exist within their dashboards. You want to see:** "What has a date that hasn't passed yet?"

### The Solution: Apex Dashboard Summary View

**Create new section in main Apex dashboard:**

```markdown
# Apex Next - Dashboard Summary

## 📅 Upcoming Dates (Not Yet Passed)

### 💼 Consulting
- **27 Oct 2025** - Bronwyn session (Monday)
- **03 Nov 2025** - Bronwyn session (Monday)
- **24 Nov 2025** - BF_20102025 payment due
- **24 Nov 2025** - BF_13102025 payment due

### 🎮 Games
- **15 Nov 2025** - Deep Sea NN Wars demo release
- **30 Dec 2025** - Asteroid Game update deadline

### ✍️ Writing
- **31 Oct 2025** - X post schedule for week
- **15 Nov 2025** - Article submission due
```

**How it works:**
1. You manually extract dates with past/future status
2. Group by project/dashboard
3. See what's coming up at a glance
4. Identifies dates that have passed without action (escalation)

### Escalation: Dates That Have Passed

**Design:** Dashboard shows dates with visual escalation:

```markdown
## ⚠️ PAST DUE (Needs Action)

### 💰 Invoicing
- **24 Oct 2025** - BF_08102025 payment due ← NOT YET SENT
- **24 Oct 2025** - TB_10102025 payment due ← NOT YET MARKED PAID

### ✅ Tasks to Cleanup
- **22 Oct 2025** - Article feedback (unchecked, overdue)
- **19 Oct 2025** - System maintenance (unchecked, overdue)
```

**Escalation Levels:**
1. **Not yet passed** - Normal display
2. **Passed today** - Yellow/warning
3. **Passed >3 days** - Orange/alert
4. **Passed >7 days** - Red/urgent

### Implementation

**Manual (for now):**
Each dashboard should have a "Date Tracking" section:

```markdown
## 📅 Important Dates

- Session: 27 Oct 2025 (Monday 6:00 AM Sydney time)
- Payment Due: 24 Nov 2025 (Invoice BF_20102025)
- Payment Due: 24 Nov 2025 (Invoice BF_13102025)
```

**Then:** Script reads all dashboards, extracts dates, shows upcoming + past due

### Future: Automated Date Extraction

**Script needed:** `extract_dashboard_dates.py`

```python
# Pseudo-code
1. Find all markdown files in /Clients/ and /Projects/
2. Extract lines matching date patterns (DD MMM YYYY, DD/MM/YYYY, etc.)
3. Compare to today's date
4. Group by project
5. Mark as "Upcoming", "Today", "Overdue"
6. Output to Apex dashboard
```

**This solves:**
- [ ] Cleanup forgotten tasks that weren't checked off
- [ ] See all upcoming dates at a glance
- [ ] Identify what needs action (overdue items)
- [ ] Organize by project/dashboard

---

## Part 2: Invoice File Movement

### Current Question
**Outstanding with subfolders OR single location with manual script?**

**Answer: Single location with manual script** (Your preference is right)

### Why Single Location is Better

**Option A: Subfolders (Current)**
```
Outstanding/
├── To Send/
│   ├── BF_20102025.html
│   └── BF_20102025.pdf
├── Sent/
│   └── BF_20102025.pdf
```
**Pros:** Clear stages
**Cons:** Multiple steps, complexity, "hidden" in subfolders

**Option B: Single folder with script (Recommended)**
```
Outstanding/
├── BF_20102025.html (status: created)
├── BF_20102025.pdf (status: created → sent)
├── BF_13102025.pdf (status: sent → paid)
└── EC_30072025.pdf (status: sent → paid)
```

All in one place. Script moves them to Paid/YYYY/ when you run it.

### New Workflow with Script

**File movement script: `move_paid_invoices.py`**

```bash
# Run this when you check [x] Paid on dashboard:
python3 move_paid_invoices.py

# Script finds all invoices in Outstanding/ that have been marked Paid
# Moves them to Paid/YYYY/ (keeping PDF only)
# Removes HTML files
```

**How it knows which ones to move:**
1. Reads all dashboards (Bronwyn, Tim, Elizabeth, etc.)
2. Finds all [x] Paid checkboxes
3. Extracts invoice numbers
4. Moves matching PDFs: Outstanding/ → Paid/YYYY/
5. Keeps only .pdf in Paid/ (deletes .html)
6. Prints summary: "Moved 3 invoices to Paid/2025/"

**Your manual process:**
1. Client pays (external notification)
2. You update dashboard: [ ] Paid → [x] Paid
3. Run script (once per week or when needed)
4. Script moves files automatically

### Optional: Complete Session Button

The "Complete Session" button in Bronwyn's dashboard can do this:

**Current:** Moves uncompleted tasks to Ongoing Tasks section

**Enhanced:** Could also:
- Move paid invoices to Paid/ folder
- Update all checkboxes
- Generate next session template
- Archive completed session

**Not needed right now** - Manual workflow works fine

---

## Part 3: Dashboard Organization

### Standardize Structure (All Clients)

**Bronwyn format (good model):**
```markdown
# Bronwyn Fitzpatrick - Consulting Dashboard

**Contact:** bronwyn.fitzpatrick@icloud.com
**Rate:** $110/hour
**Last Updated:** 25/10/2025

## Session History

### 📆 Monday 27 Oct 2025
**Status:** Upcoming
**Times:** [To be filled]
**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid
```

**Elizabeth old format (needs update):**
```markdown
# 2025
## October
- [ ] 21/10/2025 Remote 1.25 hours for: System & App updates, testing.
```

**How to handle Elizabeth:**
1. Keep old file as reference/archive
2. Create new `Elizabeth_Calnan.md` dashboard (Bronwyn format)
3. Extract old sessions as completed entries
4. Use new format going forward
5. For current invoice: Use scripts as-is (they should work)

**For Elizabeth's current invoice:**
- Old file format, new scripts should still work
- Scripts look for client name, amount, hours
- Should extract fine

---

## Part 4: Session Scheduling & Calendars

### The Script: `generate_upcoming_sessions.py`

**Status:** EXISTS and WORKS
**Location:** `/Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts/.archive/generate_upcoming_sessions.py`

**What it does:**
- Generates list of upcoming Mondays (next 4 weeks)
- Creates session template (full markdown section)
- Inserts into dashboard

**Two modes:**

**Mode 1: List upcoming sessions**
```bash
python3 generate_upcoming_sessions.py list 4

Output:
- [ ] Session: Monday 27/10/2025
- [ ] Session: Monday 03/11/2025
- [ ] Session: Monday 10/11/2025
- [ ] Session: Monday 17/11/2025
```

**Mode 2: Generate session template**
```bash
python3 generate_upcoming_sessions.py template 27/10/2025

Output:
#### 📆 Monday 27 Oct 2025
**Actions:** [Generate Invoice] [Complete Session]
**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid
...
```

### Action Items for Sessions

**In the template:**
```markdown
**Actions:**
[💰 Generate Invoice] [✅ Complete Session]
```

**These need Obsidian Shell Commands setup:**
- **Generate Invoice:** Runs `generate_invoice_with_line_items.py`
- **Complete Session:** Runs `complete_session.py` + file movements

### Calendar Entries & Reminders

**Question:** Which dates need reminders?

**Answer:** Only dates that are truly appointments:
- Session dates (Mondays with clients) → Calendar + reminder ✅
- Invoice due dates (payment pending) → Dashboard only (not alarm)
- Task deadlines → Dashboard with escalation

**For session reminders:**
- Add to Mac Calendar app automatically?
- Or just dashboard is enough?

**Recommendation:** Dashboard is enough for now. If needed later, add calendar entries via script.

---

## Part 5: Consolidating Documentation

### Current files we created:

**Too many similar files:**
1. INVOICE_SYSTEM_DESIGN.md (complex, 5-part lifecycle)
2. INVOICE_WORKFLOW_CORRECTED.md (simplified, correct)
3. INVOICE_ACTION_PLAN.md (action items)

**Should consolidate to:**
- **INVOICE_WORKFLOW_CORRECTED.md** - Keep as primary reference
- Archive the other two to /System/Config/.archive/
- Use ACTION_PLAN as separate checklist

---

## Summary: What You Need to Know

### File Location = Status ✅
- **Outstanding/** = Generated, awaiting send or payment
- **Paid/YYYY/** = Paid invoices (PDF only)
- **Sent** subfolder = Optional (scripts can track this)

### Dashboard = Tracking ✅
- Checkboxes (Created/Sent/Paid) are manual tracking
- You update them as you do actions
- That's all the tracking needed

### Dates across all projects ✅
- Extract to Apex dashboard summary
- Show upcoming + overdue
- Escalate if past due without action
- Script needed: `extract_dashboard_dates.py`

### Scripts that exist ✅
- `generate_upcoming_sessions.py` - Generate session placeholders
- `complete_session.py` - Move uncompleted tasks
- `move_paid_invoices.py` - Move invoices to Paid/ (script to create)
- `extract_dashboard_dates.py` - Aggregate dates (script to create)

### Email template ✅ (Deferred to you)
- Basic version works
- Enhancement: Query profile for name/greeting
- Can implement when ready

---

## Implementation Priority

### Week 1
- [ ] Move to single Outstanding/ folder (no subfolders)
- [ ] Test Elizabeth invoice generation with old file format
- [ ] Create `move_paid_invoices.py` script
- [ ] Restore `generate_upcoming_sessions.py` to main Scripts/

### Week 2
- [ ] Create Elizabeth_Calnan.md dashboard (new format)
- [ ] Create Tim_Boyce.md dashboard (new format)
- [ ] Test session scheduling script
- [ ] Set up Obsidian Shell Commands for Generate/Complete buttons

### Week 3
- [ ] Create `extract_dashboard_dates.py` script
- [ ] Add "Upcoming Dates" section to Apex dashboard
- [ ] Test escalation display (dates past due)
- [ ] Cleanup old Elizabeth_Tasks_2025.md file

---

**Philosophy: Dashboard IS the status. Files ARE the storage. Dates ARE grouped by project.**

Done.
