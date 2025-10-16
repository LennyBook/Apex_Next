---
doc_type: session
topics: [standards, file-types, organization]
audience: both
status: active
created: 2025-10-16
---

# File Type Standard - Complete System

**Created:** 16/10/2025  
**Purpose:** Define EXACTLY what each file type is for and where it goes  
**Problem:** Too many plans, logs, half-completed files - no clear system

---

## 🚨 The Problem

**You're absolutely right:**
- Too many "plan" files that aren't being executed
- "Complete" files that contain incomplete tasks
- Logs mixed with documentation
- No clear distinction between active work and reference
- Empty folders created "for future use"
- LLM tendency to create new files instead of using existing ones

**Result:** Documentation sprawl, confusion, can't track what's active

---

## ✅ The Solution: 6 File Types ONLY

### 1. GUIDES (User Documentation)
**Purpose:** How to USE the system  
**Audience:** User (Len)  
**Location:** Project root or `_Documentation/Apex_User/`  
**Naming:** `topic_guide.md`  
**Lifecycle:** Living document - update continuously

**Examples:**
- `quick_start_guide.md` - How to get started
- `task_file_guide.md` - How task files work
- `invoice_workflow_guide.md` - How to create invoices

**Contains:**
- Step-by-step instructions
- User-friendly explanations
- Practical examples
- How-to information

**Does NOT contain:**
- Implementation details
- Code documentation
- Planning/strategy
- Task lists

---

### 2. REFERENCES (Quick Lookup)
**Purpose:** Quick facts, commands, lookups  
**Audience:** User (Len) or AI  
**Location:** Project root or `_Documentation/Apex_System/`  
**Naming:** `topic_reference.md`  
**Lifecycle:** Living document - update as needed

**Examples:**
- `invoice_quick_reference.md` - Quick invoice commands
- `COMMON_ERRORS.md` - Error solutions
- `NAMING_CONVENTIONS.md` - Naming rules

**Contains:**
- Quick facts
- Command lists
- Cheat sheets
- Error solutions
- Standards/conventions

**Does NOT contain:**
- Long explanations
- Implementation plans
- Task lists
- Historical logs

---

### 3. DASHBOARDS (Command Centers)
**Purpose:** Central hub for project/area  
**Audience:** User (Len)  
**Location:** Project root  
**Naming:** `📊_topic_dashboard.md`  
**Lifecycle:** Living document - update continuously

**Examples:**
- `📊_consulting_dashboard.md` - Main consulting hub
- `📊_invoice_analytics_dashboard.md` - Invoice tracking

**Contains:**
- Quick access links
- Workflow buttons
- Status overview
- Navigation to key files
- Embedded Bases views

**Does NOT contain:**
- Detailed documentation
- Implementation plans
- Historical logs
- Task lists (link to them instead)

---

### 4. WORK LOGS (Active Implementation Tracking)
**Purpose:** Track ONGOING implementation work  
**Audience:** AI + User  
**Location:** `_Work_Logs/` in project root  
**Naming:** `topic_work_log.md`  
**Lifecycle:** Active until complete, then archive with date

**Examples:**
- `invoice_system_work_log.md` - Track invoice implementation
- `bases_setup_work_log.md` - Track Bases setup

**Contains:**
- Current status (% complete)
- What's done / what's next
- Blockers
- Test results
- Implementation notes
- **ONLY for active work**

**Does NOT contain:**
- Completed work (archive it)
- General documentation
- User guides
- Planning (that's strategy)

**When complete:**
- Archive as `Archive/topic_work_log_complete_YYYY-MM-DD.md`
- Create guide/reference if needed

---

### 5. STRATEGY (Planning & Design)
**Purpose:** Plan future work, design systems  
**Audience:** AI + Developer  
**Location:** `_Strategy/` in project root  
**Naming:** `topic_strategy.md`  
**Lifecycle:** Active while planning, archive when implemented

**Examples:**
- `automation_strategy.md` - Plan automation features
- `workflow_strategy.md` - Design workflow improvements

**Contains:**
- Future plans
- Design decisions
- Options analysis
- Implementation approach
- **NOT active work tracking**

**Does NOT contain:**
- Current implementation status (that's work log)
- User documentation (that's guide)
- Completed work (archive it)

**When implemented:**
- Archive as `Archive/topic_strategy_implemented_YYYY-MM-DD.md`
- Create work log for implementation
- Create guide when complete

---

### 6. DATA FILES (Tracking & Records)
**Purpose:** Track data, maintain records  
**Audience:** Both  
**Location:** Project root or `Reference/`  
**Naming:** `topic_tracker.md` or `topic_history.md`  
**Lifecycle:** Living document - continuous updates

**Examples:**
- `invoice_tracker.md` - Track invoice status
- `earnings_history.md` - Historical earnings
- `client_history.md` - Client work history

**Contains:**
- Tables of data
- Historical records
- Status tracking
- Factual information

**Does NOT contain:**
- Documentation
- Instructions
- Planning
- Implementation details

---

## 📁 Folder Structure

```
Project/
├── 📊_project_dashboard.md (Dashboard)
│
├── Guides/ (User Documentation)
│   ├── quick_start_guide.md
│   ├── topic_guide.md
│   └── ...
│
├── _Work_Logs/ (Active Implementation)
│   ├── feature_work_log.md (active)
│   ├── system_work_log.md (active)
│   └── Archive/
│       └── old_work_log_complete_2025-10-09.md
│
├── _Strategy/ (Planning & Design)
│   ├── automation_strategy.md (active)
│   ├── feature_strategy.md (active)
│   └── Archive/
│       └── old_strategy_implemented_2025-10-09.md
│
├── Reference/ (Quick Lookups & Data)
│   ├── topic_reference.md
│   ├── data_tracker.md
│   └── history.md
│
└── [Other project-specific folders]
```

---

## 🎯 Decision Tree: What File Type?

### "I need to explain how to use something"
→ **GUIDE** (`topic_guide.md` in Guides/)

### "I need quick lookup/commands"
→ **REFERENCE** (`topic_reference.md` in Reference/)

### "I need a central hub for this area"
→ **DASHBOARD** (`📊_topic_dashboard.md` in root)

### "I'm actively implementing something"
→ **WORK LOG** (`topic_work_log.md` in _Work_Logs/)

### "I'm planning future work"
→ **STRATEGY** (`topic_strategy.md` in _Strategy/)

### "I'm tracking data/status"
→ **DATA FILE** (`topic_tracker.md` in Reference/)

---

## ❌ What NOT to Create

### DON'T create:
- ❌ "Next steps" files (use work log or strategy)
- ❌ "Complete" files with incomplete tasks (archive when complete)
- ❌ "Implementation" files (use work log)
- ❌ "Plan" files (use strategy)
- ❌ Empty folders "for future use" (create when needed)
- ❌ "Log" files in documentation (use _Work_Logs/)
- ❌ "Mystery" or "Investigation" files (use work log or archive)

### Instead:
- ✅ Update existing work log
- ✅ Add to existing strategy
- ✅ Create guide when complete
- ✅ Archive when done

---

## 🔄 File Lifecycle

### GUIDES & REFERENCES
- Created once
- Updated continuously
- Never archived (living documents)
- Git history provides versioning

### DASHBOARDS
- Created once per project/area
- Updated continuously
- Never archived
- Central hub for everything

### WORK LOGS
1. Create when starting implementation
2. Update as work progresses
3. Archive when complete (with date)
4. Create guide/reference if needed

### STRATEGY
1. Create when planning new feature
2. Update as design evolves
3. Archive when implemented (with date)
4. Create work log for implementation

### DATA FILES
- Created once
- Updated continuously
- Never archived (historical record)
- Append new data, don't delete old

---

## 📋 Applying to Existing Files

### Invoice_System.md
**Current:** Mixed - has goals, tasks, logs  
**Should be:** WORK LOG  
**Action:** Move to `_Work_Logs/invoice_system_work_log.md`  
**Why:** Tracking active implementation

### README_NEXT_STEPS.md
**Current:** Old planning from Oct 1  
**Should be:** ARCHIVED  
**Action:** Archive as `Archive/apex_setup_complete_2025-10-01.md`  
**Why:** Work is done, this is historical

### Test_Results_Log.md
**Current:** Log file in documentation  
**Should be:** WORK LOG  
**Action:** Move to `_Work_Logs/testing_log.md`  
**Why:** Tracking ongoing testing work

### TOKEN_USAGE_MYSTERY.md
**Current:** Investigation file, status archived  
**Should be:** ARCHIVED  
**Action:** Already archived, move to Archive/ folder  
**Why:** Old investigation, not active

### _Content_Registry/
**Current:** Empty folder  
**Should be:** DELETED  
**Action:** Remove empty folder  
**Why:** Create when needed, not "for future"

### _Documentation/Migration/
**Current:** Empty folder  
**Should be:** DELETED  
**Action:** Remove empty folder  
**Why:** Create when needed, not "for future"

---

## ✅ Implementation Plan

### Phase 1: Clean Up _Documentation/Apex_System/

**Move to _Work_Logs/:**
- Invoice_System.md → invoice_system_work_log.md

**Archive:**
- README_NEXT_STEPS.md → Archive/apex_setup_complete_2025-10-01.md
- Test_Results_Log.md → Archive/test_results_log_2025-10-14.md (or move to _Work_Logs if still active)
- TOKEN_USAGE_MYSTERY.md → Archive/ (already marked archived)

**Keep as Reference:**
- COMMON_ERRORS.md (reference)
- NAMING_CONVENTIONS.md (reference)
- AI_COLLABORATION_GUIDE.md (reference)
- APEX_STRUCTURE_GUIDE.md (reference)
- CONTEXT_MANAGEMENT_SYSTEM.md (reference)

**Keep as Strategy:**
- OBSIDIAN_BASES_STRATEGY.md (active strategy)

### Phase 2: Delete Empty Folders

```bash
rm -rf /Users/len/Apex_Next/Projects/_Content_Registry
rm -rf /Users/len/Apex_Next/Projects/_Documentation/Migration
```

### Phase 3: Create Standard Folders

**In each project:**
```bash
mkdir -p _Work_Logs/Archive
mkdir -p _Strategy/Archive
mkdir -p Guides
mkdir -p Reference
```

### Phase 4: Apply to All Projects

- ✅ Consulting (DONE - used as template)
- ⏳ Games projects
- ⏳ Writing project
- ⏳ Home project
- ⏳ _Documentation

---

## 🎯 Rules for AI

### Before Creating a File:

1. **Check if guide exists** → Update it
2. **Check if reference exists** → Update it
3. **Check if work log exists** → Update it
4. **Check if strategy exists** → Update it

### Only Create New File If:

- ✅ No existing file covers this topic
- ✅ Clear which type it is (guide/reference/dashboard/work log/strategy/data)
- ✅ Will be actively maintained
- ✅ Not just "for future use"

### When Work Completes:

1. Archive work log (with date)
2. Archive strategy (with date)
3. Create guide if needed
4. Update dashboard
5. **Don't leave half-done files**

---

## 📊 Success Criteria

**System is working when:**
- ✅ Every file has clear purpose
- ✅ No "plan" files that aren't being executed
- ✅ No "complete" files with incomplete tasks
- ✅ No empty folders
- ✅ No logs in documentation
- ✅ Easy to find active work
- ✅ Easy to find user guides
- ✅ Completed work archived

---

## 🔄 Maintenance

### Weekly Review:
- Archive completed work logs
- Archive implemented strategies
- Delete empty folders
- Update dashboards

### Monthly Review:
- Review all work logs (still active?)
- Review all strategies (still planning?)
- Check for orphaned files
- Verify folder structure

---

**This is THE standard. No exceptions. No "for future use" folders. No half-done files.**
