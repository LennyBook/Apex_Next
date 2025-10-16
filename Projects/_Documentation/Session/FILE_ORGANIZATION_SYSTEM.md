---
doc_type: session
topics: [organization, file-system, standards]
audience: both
status: active
created: 2025-10-16
---

# File Organization System - By State & Purpose

**Created:** 16/10/2025  
**Purpose:** Organize files by STATE (active/complete) and PURPOSE (what they do)  
**Problem:** Mixing in-progress, completed, reference, and tasks creates confusion

---

## 🏗️ System vs Projects

### Where Files Live

**System/** - Active system components
- Scripts that run the system
- Configuration files
- Shell commands
- Automation that's USED by the system
- **NOT documentation about the system**

**Projects/** - Your work + documentation
- Project work (Consulting, Games, Writing, etc.)
- Documentation about the system
- Guides, references, plans
- Active work, completed work
- **Everything that's not a running system component**

### Examples

**Lives in System/:**
- ✅ `Scripts/generate_invoice.py` - Script that generates invoices
- ✅ `Scripts/update_zshrc.sh` - Script that updates shell config
- ✅ `Config/shell/zshrc_master.sh` - Active shell configuration
- ✅ `Scripts/prompts/start_session.sh` - Session start script

**Lives in Projects/:**
- ✅ `Consulting/_Active/invoice_system_implementation.md` - Building the system
- ✅ `Consulting/Reference/invoice_workflow_guide.md` - How to use the system
- ✅ `_Documentation/Apex_System/invoice_system_documentation.md` - System docs
- ✅ `Consulting/_Complete/invoice_system_implementation_2025-10-16.md` - Completed work

**Key distinction:**
- **System/** = Files that ARE the system (executable, config)
- **Projects/** = Files ABOUT the system (documentation, work, guides)

---

## 🎯 Core Principle

**Files are organized by TWO dimensions:**

1. **STATE** - Is it active, complete, or reference?
2. **PURPOSE** - What is it for?

**NOT by descriptive type** (plan, task, implementation, audit, etc.)

---

## 📊 The 3 States

### 1. ACTIVE (In Progress)
**What:** Work currently happening  
**Where:** `_Active/`  
**When to use:** Something you're actively working on  
**When to move:** When work is complete or abandoned

**Contains:**
- Tasks being worked on
- Features being built
- Problems being investigated
- Systems being designed

**Examples:**
- `_Active/invoice_generation.md` - Building invoice system
- `_Active/bases_setup.md` - Setting up Bases
- `_Active/client_onboarding.md` - Onboarding new client

---

### 2. COMPLETE (Done)
**What:** Work that's finished  
**Where:** `_Complete/`  
**When to use:** Work is done, for historical record  
**When to move:** Never (it's the archive)

**Contains:**
- Completed tasks
- Finished implementations
- Resolved investigations
- Completed migrations

**Examples:**
- `_Complete/sms_export_2025-10-09.md` - SMS export completed
- `_Complete/client_onboarding_2025-10-09.md` - Onboarding finished
- `_Complete/invoice_system_2025-10-16.md` - System built

**Naming:** Always include completion date `YYYY-MM-DD`

---

### 3. REFERENCE (Timeless)
**What:** Information to look up, not tasks  
**Where:** Project root or `Reference/`  
**When to use:** Guides, lookups, standards, data  
**When to move:** Never (living documents)

**Contains:**
- How-to guides
- Quick references
- Standards & conventions
- Data tracking
- System documentation

**Examples:**
- `invoice_workflow.md` - How to create invoices
- `task_file_structure.md` - How task files work
- `naming_conventions.md` - Naming standards
- `earnings_history.md` - Historical data

**NOT tasks or in-progress work**

---

## 📁 Folder Structure

```
Project/
├── 📊_project_dashboard.md (REFERENCE - central hub)
├── README.md (REFERENCE - overview)
│
├── _Active/ (IN PROGRESS WORK)
│   ├── feature_name.md
│   ├── system_name.md
│   └── investigation_name.md
│
├── _Complete/ (FINISHED WORK)
│   ├── feature_complete_2025-10-09.md
│   ├── system_complete_2025-10-16.md
│   └── task_complete_2025-10-12.md
│
├── Reference/ (TIMELESS INFORMATION)
│   ├── how_to_guide.md
│   ├── quick_reference.md
│   ├── data_tracker.md
│   └── system_documentation.md
│
└── [Other project folders]
    ├── Clients/
    ├── Invoices/
    └── ...
```

---

## 🎯 What Goes Where?

### _Active/ (In Progress)

**Put here if:**
- ✅ You're currently working on it
- ✅ It has incomplete tasks
- ✅ Status is "in progress"
- ✅ It will be "done" at some point

**Examples:**
- Building a feature
- Implementing a system
- Investigating a problem
- Designing a workflow
- Onboarding a client
- Setting up a tool

**File contains:**
- Current status (% complete)
- What's done / what's next
- Blockers
- Tasks (checked/unchecked)
- Implementation notes

**When complete:**
- Move to `_Complete/` with date
- Create Reference doc if needed

---

### _Complete/ (Finished)

**Put here if:**
- ✅ Work is finished
- ✅ All tasks are done
- ✅ For historical record only
- ✅ Won't be updated again

**Examples:**
- Completed feature implementation
- Finished client onboarding
- Resolved investigation
- Completed migration
- Finished setup

**File contains:**
- What was accomplished
- When it was completed
- Final status
- Lessons learned
- Links to created Reference docs

**Naming:**
- Always include date: `topic_complete_YYYY-MM-DD.md`
- Or: `topic_YYYY-MM-DD.md`

---

### Reference/ (Timeless)

**Put here if:**
- ✅ It's information to look up
- ✅ It's a guide or how-to
- ✅ It's a standard or convention
- ✅ It's data tracking
- ✅ It's NOT a task

**Examples:**
- How-to guides
- Workflow documentation
- Quick references
- Standards & conventions
- System architecture
- Data tracking
- Historical records

**File contains:**
- Instructions
- Explanations
- Standards
- Data
- Facts
- **NO tasks or in-progress work**

**Updated:**
- Continuously (living documents)
- Git history provides versioning

---

## 🔄 File Lifecycle

### Starting New Work

1. Create file in `_Active/`
2. Name it: `topic_name.md`
3. Track progress, tasks, status
4. Update as work progresses

### Completing Work

1. Mark all tasks complete
2. Add completion date to file
3. Move to `_Complete/topic_complete_YYYY-MM-DD.md`
4. Create Reference doc if needed (how-to, guide, etc.)
5. Update dashboard

### Creating Reference Material

1. Create file in `Reference/` or project root
2. Name it: `topic_guide.md` or `topic_reference.md`
3. Write timeless information (no tasks)
4. Update continuously
5. Never archive (living document)

---

## ❌ What NOT to Mix

### DON'T put in _Active/:
- ❌ Completed work (move to _Complete/)
- ❌ Reference guides (put in Reference/)
- ❌ Standards (put in Reference/)
- ❌ Data tracking (put in Reference/)

### DON'T put in _Complete/:
- ❌ Active work (put in _Active/)
- ❌ Reference material (put in Reference/)
- ❌ Ongoing data (put in Reference/)

### DON'T put in Reference/:
- ❌ In-progress work (put in _Active/)
- ❌ Tasks (put in _Active/)
- ❌ Completed work logs (put in _Complete/)

---

## 📋 Examples

### Invoice System

**While building:**
```
_Active/invoice_generation.md
- Status: 60% complete
- Tasks:
  - [x] Create HTML template
  - [x] Parse work log data
  - [ ] Generate PDF
  - [ ] Test with real data
```

**When complete:**
```
_Complete/invoice_generation_complete_2025-10-16.md
- Completed: 16/10/2025
- What was built: Invoice generation system
- Created reference: invoice_workflow.md
```

**Reference material:**
```
Reference/invoice_workflow.md
- How to create an invoice
- Step-by-step guide
- No tasks, just instructions
```

---

### Client Onboarding

**While onboarding:**
```
_Active/bronwyn_onboarding.md
- Status: In progress
- Tasks:
  - [x] Export SMS history
  - [x] Create client folder
  - [ ] Setup task dashboard
  - [ ] Import Dropbox history
```

**When complete:**
```
_Complete/bronwyn_onboarding_complete_2025-10-09.md
- Completed: 09/10/2025
- What was done: Full client setup
- Files created: Bronwyn_Fitzpatrick/
```

**Reference material:**
```
Reference/client_onboarding_guide.md
- How to onboard a new client
- Step-by-step process
- Template to use
```

---

### Bases Setup

**While setting up:**
```
_Active/bases_documentation.md
- Status: 20% complete
- Tasks:
  - [x] Add metadata to all docs
  - [ ] Create Documentation Base
  - [ ] Create Projects Base
  - [ ] Create Tasks Base
```

**When complete:**
```
_Complete/bases_setup_complete_2025-10-20.md
- Completed: 20/10/2025
- What was setup: All Bases created
- Created reference: bases_usage_guide.md
```

**Reference material:**
```
Reference/bases_usage_guide.md
- How to use Bases
- Query examples
- View configurations
```

---

## 🎯 Decision Tree

### "I'm working on something with tasks"
→ **_Active/** (`topic_name.md`)

### "I finished something"
→ **_Complete/** (`topic_complete_YYYY-MM-DD.md`)

### "I need to document how to do something"
→ **Reference/** (`topic_guide.md`)

### "I need a quick lookup"
→ **Reference/** (`topic_reference.md`)

### "I'm tracking data"
→ **Reference/** (`topic_tracker.md`)

### "I'm documenting a standard"
→ **Reference/** (`topic_standard.md`)

---

## 📊 Consulting Example

```
Consulting/
├── 📊_consulting_dashboard.md (REFERENCE)
├── README.md (REFERENCE)
│
├── _Active/ (IN PROGRESS)
│   ├── invoice_generation.md (60% complete)
│   └── bases_setup.md (20% complete)
│
├── _Complete/ (FINISHED)
│   ├── client_onboarding_complete_2025-10-09.md
│   ├── sms_export_complete_2025-10-09.md
│   └── invoice_system_complete_2025-10-16.md
│
├── Reference/ (TIMELESS)
│   ├── invoice_workflow.md (how-to guide)
│   ├── task_file_structure.md (documentation)
│   ├── naming_conventions.md (standard)
│   ├── earnings_history.md (data)
│   └── general_approach.md (philosophy)
│
├── Clients/ (client folders)
├── Invoices/ (invoice system)
├── Scripts/ (automation)
└── Templates/ (file templates)
```

---

## ✅ Benefits

### Clear Separation
- **Active** = Work in progress (has tasks)
- **Complete** = Work finished (historical)
- **Reference** = Information (no tasks)

### Easy to Find
- Need to work on something? → Check `_Active/`
- Need to know how to do something? → Check `Reference/`
- Need to see what was done? → Check `_Complete/`

### No Confusion
- Reference material has NO tasks
- Active work has tasks and status
- Complete work is dated and archived

### No Mixing
- In-progress work separate from reference
- Completed work separate from active
- Guides separate from tasks

---

## 🔄 Migration Plan

### Step 1: Create Folders
```bash
mkdir -p _Active
mkdir -p _Complete
mkdir -p Reference
```

### Step 2: Move Active Work
Move files with incomplete tasks to `_Active/`:
- invoice_system_work_log.md → `_Active/invoice_generation.md`
- bases_setup_work_log.md → `_Active/bases_setup.md`

### Step 3: Move Completed Work
Move finished work to `_Complete/` with dates:
- client_onboarding_complete.md → `_Complete/client_onboarding_complete_2025-10-09.md`

### Step 4: Move Reference Material
Move guides/docs to `Reference/`:
- invoice_workflow_guide.md → `Reference/invoice_workflow.md`
- task_file_guide.md → `Reference/task_file_structure.md`

### Step 5: Clean Up
- Delete old folder structures (Guides/, _Work_Logs/, _Strategy/)
- Update dashboard links
- Update README

---

## 🎯 Rules for AI

### Before Creating a File:

**Ask: Is this active work with tasks?**
- YES → Create in `_Active/`
- NO → Continue...

**Ask: Is this completed work?**
- YES → Create in `_Complete/` with date
- NO → Continue...

**Ask: Is this reference information?**
- YES → Create in `Reference/`
- NO → Reconsider what you're creating

### When Work Completes:

1. Move from `_Active/` to `_Complete/`
2. Add completion date to filename
3. Create Reference doc if needed
4. Update dashboard
5. **Don't leave in _Active/**

### When Creating Reference:

1. Create in `Reference/`
2. NO tasks or status
3. Timeless information only
4. Update continuously
5. **Never archive**

---

## 📝 File Naming Principles

### Core Rule: Filename = WHAT IT IS, Location = STATE

**Filename tells you:**
- What type of document (plan, implementation, guide, reference, tracker)
- What topic it covers

**Location tells you:**
- Is it active work? (_Active/)
- Is it finished? (_Complete/)
- Is it reference material? (Reference/)

### Examples

**BAD (ambiguous):**
- `invoice_generation.md` - Is this a guide? A plan? A script?
- `bases_setup.md` - Is this instructions or work in progress?
- `client_onboarding.md` - Is this a guide or tasks?

**GOOD (clear):**
- `invoice_system_implementation.md` - Implementation work (in _Active/ if ongoing)
- `bases_setup_plan.md` - Planning document (in _Active/ if planning)
- `client_onboarding_guide.md` - How-to guide (in Reference/)
- `client_onboarding_tasks.md` - Task list (in _Active/ if ongoing)

### Naming Patterns

### _Active/
```
WHAT IT IS (plan, implementation, investigation, etc.)
invoice_system_implementation.md
bases_setup_plan.md
client_onboarding_tasks.md
bug_investigation.md
```

### _Complete/
```
WHAT IT WAS + DATE
invoice_system_implementation_2025-10-16.md
bases_setup_plan_2025-10-20.md
client_onboarding_tasks_2025-10-09.md
bug_investigation_2025-10-15.md
```

### Reference/
```
WHAT IT IS (guide, reference, standard, tracker, etc.)
invoice_workflow_guide.md (how-to)
invoice_quick_reference.md (quick lookup)
naming_conventions_standard.md (conventions)
earnings_tracker.md (data)
invoice_system_documentation.md (system docs)
```

---

## ✅ Success Criteria

**System is working when:**
- ✅ All active work in `_Active/` (with tasks)
- ✅ All completed work in `_Complete/` (with dates)
- ✅ All reference material in `Reference/` (no tasks)
- ✅ Easy to find what you're working on
- ✅ Easy to find how to do something
- ✅ Easy to see what was completed
- ✅ No mixing of states and purposes

---

**This is the FINAL system. State-based, not description-based.**
