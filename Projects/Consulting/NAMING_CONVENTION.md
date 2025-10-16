---
doc_type: project
project: consulting
audience: both
purpose: reference
status: active
---

# Consulting Folder - Naming Convention

**Created:** 16/10/2025  
**Purpose:** Define clear naming convention and file organization for Consulting project  
**Status:** Active standard

---

## 🎯 Problem Solved

### Before
- **Inconsistent naming:** ALL CAPS, Title Case, lowercase, mixed
- **Unclear purpose:** "Complete" files (completed work or complete guides?)
- **No audience distinction:** User guides vs AI strategy docs mixed together
- **Completed work not archived:** Old task logs cluttering root

### After
- **Consistent naming:** All lowercase with underscores
- **Clear purpose:** Suffix indicates type (_guide, _reference, _strategy, etc.)
- **Audience distinction:** User guides vs AI/Developer docs clearly separated
- **Completed work archived:** Old task logs in Archive/ with dates

---

## 📋 Naming Convention

### Format
```
topic_type.md
```

**Rules:**
- All lowercase
- Underscores for spaces
- Descriptive topic
- Suffix indicates purpose

### File Types

#### Dashboards (User)
**Format:** `📊_topic_dashboard.md`
- Emoji prefix for visual identification
- Lowercase with underscores
- "dashboard" suffix

**Examples:**
- `📊_consulting_dashboard.md` - Main command center
- `📊_invoice_analytics_dashboard.md` - Invoice tracking

#### Guides (User)
**Format:** `topic_guide.md`
- For user reference
- How to use the system
- Step-by-step instructions

**Examples:**
- `quick_start_guide.md` - Getting started
- `task_file_guide.md` - How task files work
- `reminders_guide.md` - Handling reminders
- `invoice_workflow_guide.md` - Complete invoice process

#### References (User)
**Format:** `topic_reference.md`
- Quick lookup
- Cheat sheets
- Command lists

**Examples:**
- `invoice_quick_reference.md` - Quick invoice commands

#### Strategy (AI/Developer)
**Format:** `topic_strategy.md`
- Planning documents
- System design
- Future improvements

**Examples:**
- `automation_strategy.md` - Automation planning
- `workflow_strategy.md` - Workflow improvements

#### Templates (AI/User)
**Format:** `topic_template.md`
- File templates
- Boilerplate content
- Starting points

**Examples:**
- `client_template.md` - New client file template

#### Data Files
**Format:** `topic_tracker.md` or `topic_history.md`
- Living data files
- Tracking information
- Historical records

**Examples:**
- `invoice_tracker.md` - Track invoice status
- `earnings_history.md` - Earnings data

#### Completed Work (Archive)
**Format:** `topic_complete_YYYY-MM-DD.md`
- Dated completion logs
- Implementation records
- Task summaries

**Examples:**
- `Archive/client_onboarding_complete_2025-10-09.md`
- `Archive/invoice_system_complete_2025-10-09.md`
- `Archive/sms_reorganization_complete_2025-10-09.md`

---

## 👥 Audience Distinction

### For User (Len)
**Purpose:** How to use the system

**Files:**
- `📊_consulting_dashboard.md` - Main dashboard
- `📊_invoice_analytics_dashboard.md` - Invoice dashboard
- `quick_start_guide.md` - Getting started
- `task_file_guide.md` - Task file structure
- `reminders_guide.md` - Reminder system
- `invoice_workflow_guide.md` - Invoice process
- `invoice_quick_reference.md` - Quick commands
- `Invoices/bases_setup_guide.md` - Bases setup

**Characteristics:**
- Explains how to do things
- Step-by-step instructions
- User-friendly language
- Practical examples

### For AI/Developer
**Purpose:** How the system works

**Files:**
- `automation_strategy.md` - Automation planning
- `workflow_strategy.md` - Workflow design
- `scripts/invoice_generation_readme.md` - Script documentation
- `Templates/client_template.md` - File templates

**Characteristics:**
- Technical implementation details
- System architecture
- Planning and strategy
- Code documentation

### For Both
**Purpose:** Reference data and tracking

**Files:**
- `Invoices/invoice_tracker.md` - Invoice tracking
- `Reference/earnings_history.md` - Earnings data
- `Reference/Computer_Work_2025.md` - Work log
- `Reference/general_approach.md` - Consulting philosophy

**Characteristics:**
- Data files
- Historical records
- Reference information
- Shared context

---

## 📁 Folder Structure

```
Consulting/
├── 📊_consulting_dashboard.md (User - Main dashboard)
├── 📊_invoice_analytics_dashboard.md (User - Invoice dashboard)
│
├── Guides (User)
│   ├── quick_start_guide.md
│   ├── task_file_guide.md
│   ├── reminders_guide.md
│   ├── invoice_workflow_guide.md
│   └── invoice_quick_reference.md
│
├── Strategy (AI/Developer)
│   ├── automation_strategy.md
│   └── workflow_strategy.md
│
├── Archive/ (Completed work logs)
│   ├── client_onboarding_complete_2025-10-09.md
│   ├── invoice_system_complete_2025-10-09.md
│   ├── sms_reorganization_complete_2025-10-09.md
│   └── invoice_workflow_old.md
│
├── Clients/ (Individual client folders)
│   ├── Bronwyn_Fitzpatrick/
│   ├── Tim_Boyce/
│   └── ...
│
├── Invoices/ (Invoice system)
│   ├── bases_setup_guide.md (User)
│   ├── README.md
│   └── invoice_tracker.md (Data)
│
├── Scripts/ (Automation scripts)
│   └── invoice_generation_readme.md (Developer)
│
├── Templates/ (File templates)
│   └── client_template.md (AI/User)
│
├── Reference/ (Reference data)
│   ├── Computer_Work_2025.md (Data)
│   ├── earnings_history.md (Data)
│   └── general_approach.md (Reference)
│
└── Archives/ (Inactive clients)
    └── Rachel_Hole/
```

---

## ✅ Implementation Checklist

### Completed
- [x] Archive completed work logs (3 files)
- [x] Rename dashboards (2 files)
- [x] Rename guides (5 files)
- [x] Rename strategy docs (2 files)
- [x] Rename templates (1 file)
- [x] Rename scripts (1 file)
- [x] Create Archive/ folder
- [x] Move old files to Archive/
- [x] Establish naming convention
- [x] Document audience distinction

### Remaining
- [ ] Add metadata to all Consulting files
- [ ] Update links in files that reference old names
- [ ] Create README.md for each subfolder
- [ ] Apply same convention to Clients/ subfolders
- [ ] Update dashboard to reflect new names

---

## 🎯 When to Archive

**Archive when:**
- ✅ Task/project completed (dated completion log)
- ✅ Implementation finished (dated implementation record)
- ✅ File superseded by newer version (old version)
- ✅ No longer actively used (historical reference)

**Don't archive:**
- ❌ Living documents (continuously updated)
- ❌ Active guides (currently in use)
- ❌ Data files (ongoing tracking)
- ❌ Current strategies (active planning)

---

## 📝 Examples

### Before → After

**Dashboards:**
- `📊_Consulting_Dashboard.md` → `📊_consulting_dashboard.md`
- `📊_Invoice_Analytics_Dashboard.md` → `📊_invoice_analytics_dashboard.md`

**Guides:**
- `Quick_Start.md` → `quick_start_guide.md`
- `Tasks_File_Structure_Guide.md` → `task_file_guide.md`
- `Reminders_And_Dates_Guide.md` → `reminders_guide.md`
- `INVOICE_WORKFLOW_SYSTEM.md` → `invoice_workflow_guide.md`
- `INVOICE_QUICK_REFERENCE.md` → `invoice_quick_reference.md`

**Strategy:**
- `Automation_Strategy.md` → `automation_strategy.md`
- `Workflow_Strategy.md` → `workflow_strategy.md`

**Templates:**
- `Client_File_Template.md` → `client_template.md`

**Scripts:**
- `INVOICE_GENERATION_README.md` → `invoice_generation_readme.md`

**Archived:**
- `Client_Onboarding_Complete.md` → `Archive/client_onboarding_complete_2025-10-09.md`
- `Invoice_System_Complete.md` → `Archive/invoice_system_complete_2025-10-09.md`
- `SMS_Reorganization_Summary.md` → `Archive/sms_reorganization_complete_2025-10-09.md`

---

## 🔄 Applying to Other Projects

This convention should be applied to:
- ✅ Consulting (DONE)
- ⏳ Games projects
- ⏳ Writing project
- ⏳ Home project

**Same rules:**
- Lowercase with underscores
- Suffix indicates purpose
- User vs AI distinction
- Archive completed work

---

**This is a living document. Update as conventions evolve.**
