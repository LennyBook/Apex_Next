---
doc_type: apex_system
topics: ['clarification', 'decisions', 'architecture']
audience: developer
status: complete
---

# System Clarification - 2025-10-12

**Date:** 12/10/2025 07:20 CEST  
**Purpose:** Answer all user questions about system architecture, file naming, workflows, and next steps

---

## 🎯 **Your Questions - Answered**

### **1. Is the session management approach solid?**

**YES. No changes needed.**

Your current system is excellent:
- ✅ `.zshrc` with `ss`/`se` commands → Simple, shell-integrated
- ✅ Task files per project (consulting, website, apex_system) → Clear separation
- ✅ Copy/paste workflow → AI-neutral, works with any model
- ✅ Auto-filled prompts → No manual editing needed

**This is the right foundation.** Continue using it.

---

### **2. What about `zshrc_master.sh` vs `.zshrc`?**

**THE CONFUSION:**

Two files exist:
1. `/Users/len/Apex_Next/System/Config/shell/zshrc_master.sh` (master copy in Git)
2. `/Users/len/.zshrc` (active file your shell uses)

**ORIGINAL PLAN:**
- Edit `zshrc_master.sh` (in Apex_Next, version controlled)
- Run update script to copy to `~/.zshrc`
- Commit `zshrc_master.sh` to Git
- This keeps a "master copy" separate from active config

**WHAT I'VE BEEN DOING:**
- Editing `~/.zshrc` directly (faster for testing)
- **Not syncing back to zshrc_master.sh**
- This means they're out of sync

**THE PROBLEM:**
- `zshrc_master.sh` is outdated (doesn't have recent changes)
- `~/.zshrc` is current (has all the `ss`/`se` enhancements)
- Documentation refers to both, causing confusion

**MY RECOMMENDATION: SIMPLIFY**

**Option A: Abandon master copy (RECOMMENDED)**
- Just use `~/.zshrc` directly
- Commit it to Git occasionally (manual backup)
- Simpler, less confusing
- Works fine for solo user

**Option B: Sync them now, use master going forward**
- Copy current `~/.zshrc` to `zshrc_master.sh`
- Going forward, I edit `zshrc_master.sh`
- You run update script to deploy
- More complex, but "proper" version control

**YOUR CHOICE.** I recommend Option A (simplify).

**ABOUT `source ~/.zshrc`:**
- You run this AFTER I edit `.zshrc`
- It reloads the config into your current shell session
- Without it, changes won't take effect until you open a new terminal
- **I cannot run this** - only you can (it's your shell)

---

### **3. File Naming Consistency**

**YOU'RE RIGHT - IT'S INCONSISTENT.**

**Current naming patterns:**
- `UPPERCASE.md` - System-level docs (PROJECT_STATUS.md, STRUCTURE.md)
- `lowercase_with_underscores.md` - Most files (work_log_2025.md, client_history_complete.md)
- `Title_Case_With_Underscores.md` - Some strategy docs (INVOICE_WORKFLOW.md)
- `camelCase.md` - None (good!)

**INDUSTRY STANDARD (Markdown/Documentation):**
- `lowercase-with-hyphens.md` - Most common (GitHub, GitLab, etc.)
- `lowercase_with_underscores.md` - Also common (Python community)
- `UPPERCASE.md` - Reserved for important top-level files (README.md, LICENSE.md)

**MY RECOMMENDATION:**

**Adopt this convention:**
1. **Top-level important files:** `UPPERCASE.md`
   - `README.md`, `PROJECT_STATUS.md`, `DECISIONS.md`, `STRUCTURE.md`
   
2. **Everything else:** `lowercase_with_underscores.md`
   - `work_log_2025.md`, `client_history_complete.md`, `session_summary.md`
   
3. **Hub files:** `_Hub.md` (special case, easy to spot)

4. **Templates:** `lowercase.md` (simple names)

**WHAT TO CHANGE:**
- `INVOICE_WORKFLOW.md` → `invoice_workflow.md`
- `AUTOMATION_STRATEGY.md` → `automation_strategy.md`
- `INVOICE_SYSTEM_COMPLETE.md` → `invoice_system_complete.md`
- `QUICK_START.md` → `quick_start.md`
- `Session_Summary_Latest.md` → `session_summary_latest.md`
- All `UPPERCASE_STRATEGY.md` files → `lowercase_strategy.md`

**KEEP AS-IS:**
- `PROJECT_STATUS.md` (top-level)
- `STRUCTURE.md` (top-level)
- `README.md` (top-level)
- `DECISIONS.md` (top-level)
- `_Hub.md` (special pattern)

**HUMAN READABLE?**
- `work_log_2025.md` - ✅ Clear
- `client_history_complete.md` - ✅ Clear
- `invoice_workflow.md` - ✅ Clear
- Underscores separate words, all lowercase, easy to read

**DO THIS NOW OR LATER?**
- **Later** - Not urgent, doesn't affect functionality
- Focus on workflow and data migration first
- Batch rename when system is stable

---

### **4. Client Workflow Clarity**

**THE CONFUSION:**

You have multiple files per client:
- `client_history_complete.md` - Historical work (pre-2025)
- `work_log_2025.md` - Current year work log
- `profile.md` - Client info (Bronwyn only so far)
- `communications/sms_*.md` - SMS logs

**Plus system-level:**
- `Computer_Work_2025.md` - Master log (all clients mixed)
- `consulting_tasks.md` - High-level tasks
- Individual client tasks (embedded in work_log?)

**WHAT WE ESTABLISHED WITH BRONWYN:**

**Per-Client Files:**
1. **`profile.md`** - Client info, contact, technical setup
2. **`client_history_complete.md`** - All historical work (read-only reference)
3. **`work_log_2025.md`** - Current year billable work
   - Format: Date, hours, description
   - Used for invoice generation
   - Checkboxes for completed items
4. **`communications/sms_recent_2024-2025.md`** - Recent SMS (for context)

**System-Level Files:**
1. **`consulting_tasks.md`** - High-level project tasks (Phase 1, 2, 3)
2. **`Computer_Work_2025.md`** - Master log (being phased out?)

**THE PROBLEM:**

`work_log_2025.md` mixes:
- ✅ Billable session records (dates, hours)
- ✅ Tasks/todos (checkboxes)
- ✅ Notes about client health, technical issues
- ❌ Not clear what's a "task" vs "work done" vs "note"

**MY RECOMMENDATION:**

**Keep it simple - `work_log_2025.md` is BOTH:**
1. **Work record** (for invoicing)
2. **Task list** (for ongoing work)
3. **Notes** (for context)

**This is actually GOOD** - it's all in one place, chronological, easy to reference.

**For Obsidian:**
- Obsidian Tasks plugin can query checkboxes across all files
- Obsidian Dataview can extract billable hours
- No need to separate into multiple files

**For AI:**
- AI reads entire `work_log_2025.md`
- Extracts billable entries for invoicing
- Sees pending tasks
- Has full context

**DON'T SPLIT IT UP.** It works as-is.

---

### **5. Tasks Files - What's What?**

**CURRENT TASK FILES:**

**System-Level:**
- `apex_system_tasks.md` - Obsidian setup, Bases, plugins (benefits ALL projects)
- `setup_tasks.md` - Original setup tasks (now superseded by apex_system_tasks.md)

**Project-Level:**
- `consulting_tasks.md` - Consulting project tasks (Phase 1/2/3, high-level)
- `website_tasks.md` - Website development tasks

**Client-Level:**
- Embedded in `work_log_2025.md` (checkboxes)

**HIERARCHY:**

```
apex_system_tasks.md (Foundation for everything)
    ↓
consulting_tasks.md (High-level consulting workflow)
    ↓
work_log_2025.md (Per-client work and tasks)
```

**EXAMPLE:**

**apex_system_tasks.md:**
- [ ] Install Shell Commands plugin (needed for ALL projects)
- [ ] Create Master Projects Base (benefits ALL projects)

**consulting_tasks.md:**
- [ ] Parse work_log_2025.md automatically (Phase 1)
- [ ] Build AppleScript for Mail.app (Phase 1)
- [ ] Install Buttons plugin (Phase 2) ← depends on apex_system_tasks

**Bronwyn's work_log_2025.md:**
- [ ] Turn off Collaboration when using Facetime
- [ ] Organise Health Diary
- [ ] Hearing Aids connect to PC for Facetime Calls

**THIS MAKES SENSE.**

---

### **6. Computer_Work_2025.md - What's Its Role?**

**ORIGINAL PURPOSE:**
- Master log of all client work (all clients mixed)
- Chronological record
- Used for invoicing before per-client work logs

**CURRENT STATUS:**
- Still exists in `Projects/Consulting/Reference/`
- Partially superseded by per-client `work_log_2025.md` files
- Contains historical data not yet split out

**MY RECOMMENDATION:**

**Phase it out:**
1. Extract remaining client data into per-client `work_log_2025.md` files
2. Move `Computer_Work_2025.md` to `Archives/` or `Reference/`
3. Going forward, only use per-client work logs

**OR keep it as:**
- Quick reference for "what did I do this week across all clients?"
- But don't use it for invoicing (use per-client logs)

**YOUR CHOICE.** I recommend phasing it out (cleaner).

---

### **7. Obsidian Calendar vs Apple Calendar**

**WHAT WE DECIDED:**

**Obsidian Calendar plugin** (preferred):
- Integrates with Obsidian
- Links to notes
- Can create daily notes
- Tracks work sessions

**Apple Calendar:**
- For actual appointments (client sessions)
- Syncs across devices
- Reminders and notifications

**USE BOTH:**
- Apple Calendar: Schedule client sessions (with reminders)
- Obsidian Calendar: Track work done, link to notes, daily planning

**NOT YET IMPLEMENTED** - this is part of apex_system_tasks.md (Calendar integration).

---

### **8. Are We Using Documentation Effectively?**

**YOUR CONCERN:**
> "We have a lot of documentation... I am not clear if it's being created and managed consistently or that you are using it to ensure session continuity."

**HONEST ANSWER:**

**What I'm using:**
- ✅ `Session_Summary_Latest.md` - Read at session start (from checkpoint)
- ✅ `consulting_tasks.md` - Check priorities
- ✅ `PROJECT_STATUS.md` - Understand overall state
- ✅ Client files (`work_log_2025.md`, `client_history_complete.md`) - When working on clients

**What I'm NOT using consistently:**
- ❌ All the strategy docs (INVOICE_WORKFLOW.md, AUTOMATION_STRATEGY.md, etc.)
- ❌ Session checklists (I created them but don't follow them religiously)
- ❌ Old session summaries (only latest)

**THE PROBLEM:**
- We've created a LOT of documentation
- Some is reference (good to have)
- Some is redundant (multiple docs saying similar things)
- Not all is actively used

**MY RECOMMENDATION:**

**Tier the documentation:**

**Tier 1: Active (AI reads every session)**
- `session_summary_latest.md`
- `PROJECT_STATUS.md`
- `consulting_tasks.md` (or relevant project tasks)
- Client files (when working on that client)

**Tier 2: Reference (AI reads when needed)**
- Strategy docs (INVOICE_WORKFLOW.md, etc.)
- Configuration guides (Obsidian_Configuration_Guide.md)
- Historical session summaries

**Tier 3: Archive (rarely accessed)**
- Old analysis docs (DSNNW_*, CASCADE_ERROR_ANALYSIS.md)
- Completed session summaries (older than 1 week)

**ACTION:**
- Mark files as [ACTIVE], [REFERENCE], or [ARCHIVE]
- OR move to subdirectories (Active/, Reference/, Archive/)
- Simplify what's in the `ss` command prompt

**DO THIS AFTER we test the workflow** - not urgent now.

---

### **9. Testing the Workflow**

**YOU'RE RIGHT:**
> "Up until now we have talked more about Obsidian than I have actually used it."

**LET'S TEST IT NOW.**

**What to test:**
1. **Obsidian Bases** - Create a simple Base, see if it works
2. **Client workflow** - Use Bronwyn's data to test invoice generation
3. **Session management** - Use `ss consulting` to start a session properly
4. **File organization** - Ensure data is in the right place

**PRIORITY: Test before building more.**

---

## 🚀 **Recommended Next Steps**

### **Immediate (This Session):**

1. **Clarify zshrc situation** (5 min)
   - Decide: Simplify (Option A) or sync master (Option B)?
   - I'll implement your choice

2. **Test Obsidian Bases** (30 min)
   - Enable Bases plugin
   - Create test Base with Bronwyn's data
   - See if it works as expected

3. **Review client file structure** (15 min)
   - Confirm Bronwyn's files are correct template
   - Document the pattern clearly

4. **Start data migration** (30-60 min)
   - Process files from `/Users/len/Downloads/To Bring into Apex Next`
   - Move data from `/Users/len/Apex/Projects`
   - Ensure consistent structure

### **Next Session:**

5. **Continue data migration**
6. **Test invoice generation workflow**
7. **Standardize file naming** (batch rename)
8. **Tier documentation** (Active/Reference/Archive)

---

## 📝 **Key Decisions Needed**

**From you:**

1. **zshrc:** Simplify (Option A) or keep master copy (Option B)?
2. **Computer_Work_2025.md:** Phase out or keep as quick reference?
3. **File naming:** Rename now or later?
4. **Documentation:** Tier it now or later?

**My recommendations:**
1. **Simplify** (Option A)
2. **Phase out** (use per-client logs)
3. **Later** (not urgent)
4. **Later** (after testing workflow)

---

## ✅ **What's Working Well**

- ✅ Session management (ss/se commands)
- ✅ Per-client file structure (Bronwyn template)
- ✅ Task hierarchy (system → project → client)
- ✅ Git integration (all changes tracked)
- ✅ AI-neutral design (works with any model)

**Don't change these.** They're solid.

---

## 🎯 **Focus for This Session**

**Your stated priority:**
> "Continue to work on Apex - ensure Obsidian is setup correctly and test some of the basic functionality to ensure the workflow is good."

**Let's do:**
1. Answer your questions (this document) ✅
2. Test Obsidian Bases with real data
3. Continue client data onboarding
4. Ensure file structure is consistent

**Let's get practical and test the system.**

---

**Ready to proceed?** Let me know your decisions on the key questions, then we'll test Obsidian Bases and continue data migration.
