---
doc_type: session
topics: [handoff, next-steps, priorities]
audience: ai
status: active
---

# Next Action

**Last Updated:** 15/10/2025 20:37  
**Current Focus:** Debug and complete invoice generation system

---

## What We Just Did
- Fixed invoice generator to read from profile files (correct client info)
- Fixed Move Tasks script to find most recent PAST session
- Improved invoice layout (35/65 split, HR separator, proper alignment)
- Reorganized task file (Tasks, Notes, Communications sections)
- Renamed file: Bronwyn_Client_File.md → Bronwyn_Fitzpatrick_Task_Dashboard.md
- Fixed Shell Commands integration (obsidian:// URI with command IDs)

## What To Do Next

### 1. Debug Invoice Generation (PRIORITY - 15 min)
**Problem:** Only finding 1 session when there should be 2
**Expected:** Sessions 06/10 (5.25h) + 08/10 (1.50h) = 6.75h total
**Actual:** Only finding 06/10 (5.25h)

**Debug steps:**
1. Check session 08/10 format in task file (Remote session - different format?)
2. Verify "Not Created" status (might already be marked?)
3. Add debug output to see which sessions found vs filtered
4. Check if "Remote X hours" pattern matches regex

### 2. Generate Combined Invoice (10 min)
**Once both sessions found:**
- Generate invoice BF08102025 (dated with last session)
- Verify both sessions appear as line items
- Total should be 6.75 hours × $110 = $742.50
- Update both sessions in task file to "Created"

### 3. Generalize Invoice System (30 min)
**Current:** Hardcoded for Bronwyn
**Goal:** Work for any client

**Changes needed:**
- Remove hardcoded client info (read from any profile file)
- Make invoice prefix dynamic (extract from client name)
- Test with Tim's sessions
- Document in Bronwyn_Workflow_Guide.md

### 4. Apply Structure to Other Clients (Next session)
**Files to update:**
- Tim's task file
- Elizabeth's task file
**Copy from Bronwyn:**
- Section structure (Tasks, Notes, Communications)
- Action buttons (Invoice, Move Tasks, etc.)
- Icon choices (📑 🏃 📝 📧)

---

## Context You Need

**Invoice system flow:**
1. Read profile file for client info
2. Find unbilled sessions (regex: `###\s+(?:📆\s+)?Session:?`)
3. Filter: Skip if `xxx` in time OR session date > today
4. Extract hours from `Total = X hours`
5. Generate invoice number: `{initials}{DDMMYYYY}`
6. Create HTML with 35/65 column split
7. Update task file: `Not Created` → `Created`

**Known working:**
- Profile-based client info ✓
- Emoji session headers ✓
- Future session filtering ✓
- Placeholder filtering (xxx) ✓
- Invoice layout (35/65, HR separator) ✓

**Known issues:**
- Only finds 1 session (should find multiple)
- Session 08/10 not detected (needs investigation)
- Hardcoded for Bronwyn (needs generalization)

---

## Success Criteria

**Invoice generation works when:**
- ✅ Finds ALL unbilled sessions (not just 1)
- ✅ Generates combined invoice with multiple line items
- ✅ Invoice number uses last session date
- ✅ Updates all invoiced sessions in task file
- ✅ Works for any client (not just Bronwyn)

---

## Files to Check

**For debugging:**
- `/Projects/Consulting/Scripts/generate_invoice_auto.py` (invoice generator)
- `/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick_Task_Dashboard.md` (check session 08/10 format)

**For testing:**
- `/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/👤 Bronwyn_Profile.md` (client info source)
- `/Projects/Consulting/Invoices/BF*.html` (generated invoices)

---

**This file is the handoff. Read this to know what to do next.**
