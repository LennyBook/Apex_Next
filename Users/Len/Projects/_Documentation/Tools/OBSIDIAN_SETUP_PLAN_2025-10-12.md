---
doc_type: tool
topics: ['obsidian', 'setup', 'planning']
audience: both
status: complete
---

# Obsidian Setup & Testing Plan - 2025-10-12

**Date:** 12/10/2025 07:35 CEST  
**Purpose:** Get Obsidian working for tomorrow's Bronwyn session  
**Priority:** HIGH - You need this working by tomorrow

---

## 🎯 **Your Immediate Need**

**Tomorrow:** Bronwyn session  
**Current:** Still using Dropbox Paper → export to .md  
**Goal:** Use Obsidian directly for client work

**What you need working:**
1. ✅ Update Bronwyn's tasks in Obsidian
2. ✅ Track billable hours
3. ✅ See what needs to be done
4. ✅ Record what was done

---

## ✅ **What's Already Working**

**File Structure (Bronwyn):**
- ✅ `profile.md` - Client info, contact, equipment
- ✅ `client_history_complete.md` - All historical work (read-only)
- ✅ `work_log_2025.md` - Current year work (tasks + hours + notes)
- ✅ `communications/sms_recent_2024-2025.md` - SMS log

**This is CORRECT.** Don't change it.

**Data Status:**
- ✅ Computer_Work_2025.md data is captured in per-client work_log_2025.md files
- ✅ Can phase out Computer_Work_2025.md (move to Archives/)

---

## 🚀 **What We Need to Test NOW**

### **1. Basic Obsidian Workflow (30 min)**

**Test with Bronwyn's files:**

1. **Open Obsidian** → Navigate to Bronwyn's work_log_2025.md
2. **Add a task:**
   ```markdown
   [ ] Test task for tomorrow's session
   ```
3. **Mark a task complete:**
   ```markdown
   [x] Test task for tomorrow's session
   ```
4. **Add a session record:**
   ```markdown
   ## 13/10/2025 7:00-12:00 = 5.00 + Remote 0.25. Total = 5.25.
   [ ] Worked on X
   [ ] Discussed Y
   [ ] Updated Z
   ```
5. **Save and verify** - Does it work? Can you read it? Is it clear?

**If this works → You're ready for tomorrow.**

---

### **2. Obsidian Bases (Optional - Can Wait)**

**Purpose:** Visual dashboard of clients, tasks, invoices  
**Status:** Not essential for tomorrow  
**When:** After basic workflow is working

**What Bases would give you:**
- Table view of all clients (status, last session, next action)
- Filter by active/inactive
- Sort by priority
- Inline editing

**Can test this AFTER tomorrow's session.**

---

## 📋 **Workflow for Tomorrow's Bronwyn Session**

**Before session:**
1. Open Obsidian
2. Navigate to: `Projects/Consulting/Clients/Bronwyn_Fitzpatrick/work_log_2025.md`
3. Review pending tasks (checkboxes without `[x]`)
4. Note what needs to be done

**During session:**
1. Check off completed tasks as you go
2. Add new tasks as they come up
3. Take notes inline

**After session:**
1. Add session header with date, hours, total
2. Summarize what was done
3. Save file
4. **Later:** Use this for invoice generation

**Example:**
```markdown
## 13/10/2025 7:00-12:00 = 5.00 + Remote 0.25. Total = 5.25.
[x] Updated Tasks List and Blood Pressure files
[x] Setup better remote access via iCloud
[x] Discussed health diary organization
[ ] Follow up: Hearing Aids connect to PC for Facetime (next session)
[ ] Follow up: Cremorne Medical Centre Health records
```

---

## 🔧 **zshrc Clarification**

**RESOLVED:**

**What we have:**
- `zshrc_master.sh` (in Apex_Next/System/Config/shell/) - Master copy in Git
- `~/.zshrc` (in your home directory) - Active file your shell uses

**They are NOW SYNCED** (I just copied current ~/.zshrc to zshrc_master.sh and committed).

**Going forward:**
1. **I edit:** `zshrc_master.sh` (so it's tracked in Git)
2. **I tell you:** "Run the update script"
3. **You run:** `/Users/len/Apex_Next/System/Scripts/update_zshrc.sh`
4. **You run:** `source ~/.zshrc` (to reload changes)

**Why this matters:**
- `zshrc_master.sh` is in Git → Portable to new machines
- Automatic backups before updates
- Safe deployment (shows diff, asks confirmation)

**You do NOT need to run `source ~/.zshrc` automatically** - I'll tell you when.

---

## 📁 **Computer_Work_2025.md Status**

**Current state:**
- Contains 2025 work data (August, September, October)
- Same data is in Bronwyn's `work_log_2025.md`
- Still being updated in Dropbox Paper

**Decision:**
- ✅ Data is captured in per-client files
- ✅ Can phase out Computer_Work_2025.md
- ✅ Move to `Archives/` or keep as reference

**Action:**
- **After tomorrow's session:** Stop updating Computer_Work_2025.md
- **Use:** Obsidian directly (Bronwyn's work_log_2025.md)
- **Archive:** Move Computer_Work_2025.md to Archives/ or Reference/

---

## 🎯 **Testing Checklist**

**Before tomorrow's session:**

- [ ] Open Obsidian
- [ ] Navigate to Bronwyn's work_log_2025.md
- [ ] Can you read it clearly?
- [ ] Can you edit it easily?
- [ ] Can you add checkboxes?
- [ ] Can you mark tasks complete?
- [ ] Can you add session records?
- [ ] Does it save correctly?
- [ ] Can you find it again easily?

**If all YES → You're ready.**

**If any NO → We fix it NOW.**

---

## 📊 **What Happens After Tomorrow**

**Once basic workflow is working:**

1. **Test invoice generation** (use Bronwyn's work_log_2025.md)
2. **Setup Obsidian Bases** (visual dashboard)
3. **Install Shell Commands plugin** (one-click invoice generation)
4. **Install Buttons plugin** (one-click actions)
5. **Setup Calendar integration** (track sessions)

**But NOT before basic workflow is proven.**

---

## 🚧 **Data Migration (After Obsidian is Working)**

**Two sources:**
1. `/Users/len/Downloads/To Bring into Apex Next` - Dropbox Paper exports
2. `/Users/len/Apex/Projects` - Old Apex data

**Priority:**
1. **First:** Get Obsidian working for tomorrow
2. **Then:** Migrate remaining client data
3. **Then:** Migrate other projects (writing, games, etc.)

**Don't migrate until workflow is proven.**

---

## ✅ **Summary**

**What's working:**
- ✅ File structure (Bronwyn template)
- ✅ Data captured (work_log_2025.md)
- ✅ zshrc synced and tracked in Git
- ✅ Session management (ss/se commands)

**What we need to test:**
- ⏳ Basic Obsidian workflow (open, edit, save)
- ⏳ Can you use it for tomorrow's session?

**What can wait:**
- ⏸️ Obsidian Bases (visual dashboard)
- ⏸️ Plugins (Shell Commands, Buttons)
- ⏸️ Data migration (Downloads, old Apex)
- ⏸️ File naming standardization

**Priority:** **TEST OBSIDIAN NOW** for tomorrow's session.

---

## 🎯 **Next Steps (Right Now)**

1. **Open Obsidian** (I'll guide you)
2. **Navigate to Bronwyn's work_log_2025.md**
3. **Test basic editing** (add task, mark complete, add session record)
4. **Verify it works**
5. **If yes:** You're ready for tomorrow
6. **If no:** We fix it immediately

**Ready to test?**
