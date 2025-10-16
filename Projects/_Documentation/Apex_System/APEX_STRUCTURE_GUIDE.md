---
doc_type: apex_system
topics: ['structure', 'architecture', 'organization']
audience: developer
status: complete
---

# Apex_Next Structure Guide

**Date:** 14/10/2025 07:49 CEST  
**Purpose:** Define clear, consistent structure for Apex system and all projects  
**Philosophy:** Separation of concerns, modularity, portability

---

## 🎯 Core Principles

### **1. Apex = System, Projects = Data**
- **Apex provides:** Tools, workflows, automation, structure
- **Projects contain:** Your work, data, files specific to that domain
- **Projects are modular:** Can be added/removed without breaking Apex
- **No cross-project dependencies:** Projects rely on Apex, not each other

### **2. Consulting is Special**
- **Consulting ≠ typical project** (it's paid work with multiple clients)
- **Each client = separate entity** with individual tasks, files, history
- **Consulting system = Apex feature** (like Bases, automation)
- **Client data = Project data** (lives in Projects/Consulting/Clients/)

### **3. Portability Goal**
- Apex system can be copied to another computer
- New user's projects can be added
- System features work regardless of which projects exist

---

## 📁 Apex_Next Directory Structure

```
/Users/len/Apex_Next/
│
├── System/                          # APEX SYSTEM (portable, reusable)
│   ├── Tasks/
│   │   └── apex_system_tasks.md     # ONLY system-level tasks
│   ├── Prompts/                     # AI prompts, session checklists
│   ├── Documentation/               # System guides, architecture
│   ├── Session_History/             # Session summaries, context
│   └── Templates/                   # Reusable templates
│
├── Projects/                        # YOUR PROJECTS (modular, removable)
│   ├── _Voice/                      # Voice profile (used by all projects)
│   │   ├── voice_profile.md
│   │   └── how_len_thinks.md
│   │
│   ├── Consulting/                  # CONSULTING PROJECT
│   │   ├── Tasks.md                 # Consulting system tasks
│   │   ├── 📊 Dashboard.md          # Central command center
│   │   ├── scripts/                 # Invoice generation, automation
│   │   ├── templates/               # Email templates, invoice templates
│   │   ├── documentation/           # Consulting system docs
│   │   └── Clients/                 # CLIENT DATA (separate entities)
│   │       ├── Bronwyn_Fitzpatrick/
│   │       │   ├── 📝 Bronwyn_Tasks_2025.md      # Current year tasks
│   │       │   ├── 📝 Bronwyn_Tasks_2024.md      # Previous year (archive)
│   │       │   ├── 👤 Bronwyn_Profile.md         # Contact info, rate, etc.
│   │       │   ├── 📧 Bronwyn_Communications.md  # SMS/Email history
│   │       │   ├── 💰 Invoices/                  # All invoices
│   │       │   └── 📚 Reference/                 # Client-specific files
│   │       ├── Tim_Boyce/
│   │       ├── Elizabeth_Calnan/
│   │       ├── Jennifer_Hole/
│   │       ├── Alison_Hickey/
│   │       └── Archives/                         # Inactive clients
│   │           └── Rachel_Hole/
│   │
│   ├── Games/
│   │   └── Deep_Sea_NN_Wars/
│   │       ├── Tasks.md             # All DSNNW tasks combined
│   │       ├── Design/
│   │       ├── Code/
│   │       └── Documentation/
│   │
│   ├── Writing/
│   │   ├── Tasks.md                 # Master writing tasks
│   │   ├── Articles/
│   │   │   └── Tasks.md             # Article-specific tasks
│   │   ├── Books/
│   │   │   └── Tasks.md             # Book-specific tasks
│   │   └── Social_Media/
│   │       └── Tasks.md             # Social media tasks
│   │
│   └── Website/
│       └── Tasks.md                 # Website development tasks
│
├── Quick_Context.md                 # Essential info (loose file, needed)
├── PROJECT_STATUS.md                # Overall progress (loose file, needed)
├── DECISIONS.md                     # Key decisions (loose file, needed)
└── Session_Summary_Latest.md        # Latest session (loose file, needed)
```

---

## 📋 Task File Structure

### **System-Level Tasks**
**Location:** `/System/Tasks/apex_system_tasks.md`

**Purpose:** Tasks that benefit ALL projects
- Obsidian Bases setup
- Plugin installation (Shell Commands, Buttons)
- Master Projects Base
- Master Tasks Base
- Session management improvements
- Documentation system

**Scope:** Cross-cutting concerns, system features

---

### **Project-Level Tasks**

#### **Standard Projects** (Games, Writing, Website)
**Location:** `/Projects/[Project]/Tasks.md`

**Purpose:** All tasks for that project combined
- DSNNW: All game features, design, code
- Writing: All writing tasks (or split by sub-project)
- Website: All website development tasks

**Scope:** Everything related to that project

---

#### **Consulting Project** (Special Case)
**Location:** `/Projects/Consulting/Tasks.md`

**Purpose:** Consulting SYSTEM tasks
- Invoice generation improvements
- Email automation setup
- Calendar integration
- Dashboard enhancements
- Workflow refinements

**Scope:** Building the consulting system (Apex feature)

**NOT included:** Individual client tasks (those live in client files)

---

#### **Client Tasks** (Separate from Consulting)
**Location:** `/Projects/Consulting/Clients/[Client]/📝 [Client]_Tasks_2025.md`

**Purpose:** Individual client tasks for current year
- Session preparation
- Follow-up items
- Ongoing tasks
- Completed work

**Scope:** One client, one year

**Archive:** Previous years in same folder (e.g., `Bronwyn_Tasks_2024.md`)

---

## 🔄 How Consulting Works

### **Two Levels:**

**1. Consulting System (Apex Feature)**
- Lives in: `/Projects/Consulting/`
- Tasks in: `/Projects/Consulting/Tasks.md`
- Includes: Scripts, templates, documentation, Dashboard
- Purpose: Build tools to manage clients
- Examples:
  - Improve invoice generation
  - Add email automation
  - Setup Bases for client tracking
  - Create Dashboard views

**2. Client Data (Project Data)**
- Lives in: `/Projects/Consulting/Clients/[Client]/`
- Tasks in: `/Projects/Consulting/Clients/[Client]/📝 [Client]_Tasks_2025.md`
- Includes: Tasks, profile, communications, invoices, reference files
- Purpose: Manage individual client work
- Examples:
  - Bronwyn's weekly session tasks
  - Tim's OS upgrade tasks
  - Elizabeth's quarterly follow-up

### **Separation:**
- **Consulting system** = How you work with clients (reusable, portable)
- **Client data** = Specific client information (individual, separate)

---

## 📧 Communications Management

### **Per-Client Communications File**
**Location:** `/Projects/Consulting/Clients/[Client]/📧 [Client]_Communications.md`

**Purpose:** Centralized SMS/Email history

**Structure:**
```markdown
# Bronwyn Fitzpatrick - Communications

## 2025

### October
#### 14/10/2025 - SMS
**From Len:**
> Confirming our session tomorrow at 3pm Sydney time

**From Bronwyn:**
> Perfect, see you then!

#### 10/10/2025 - Email
**Subject:** Invoice for October sessions
**From Len:**
[Email content or link to email]

### September
...
```

**Data Sources:**
- iMessage folders → Extract and embed
- Email archives → Link or embed
- Manual entries → Add as needed

---

## 📂 Data Migration Strategy

### **Priority 1: Active Client Data**
**Source:** Various locations (Dropbox Paper, iMessage, old Apex)
**Destination:** `/Projects/Consulting/Clients/[Client]/`

**Files to create/populate:**
- ✅ `📝 [Client]_Tasks_2025.md` (Bronwyn done, others pending)
- ✅ `👤 [Client]_Profile.md` (Bronwyn done, others pending)
- ⏳ `📧 [Client]_Communications.md` (all clients pending)
- ✅ `💰 Invoices/` (structure created, populate as needed)
- ⏳ `📚 Reference/` (Bronwyn has 38 files to migrate)

**Status:** Track in `PROCESSING_STATUS.md`

---

### **Priority 2: Consulting System Files**
**Source:** Dropbox Paper, old Apex
**Destination:** `/Projects/Consulting/`

**Files to migrate:**
- Email templates (invoice, quarterly, OS upgrade, adhoc)
- Consulting documentation
- Historical data analysis
- Workflow guides

**Status:** Partially complete (invoice system done)

---

### **Priority 3: Other Projects**
**Source:** `/Users/len/Apex/Projects/*`
**Destination:** `/Users/len/Apex_Next/Projects/`

**Projects to assess:**
- Games (DSNNW, FPP)
- Writing (Articles, Books, Social Media)
- Website
- Home & Household
- Finance Management

**Process:**
1. Review old Apex project folder
2. Identify files to migrate
3. Convert formats (.json, .txt → .md where appropriate)
4. Move to Apex_Next
5. Update PROCESSING_STATUS.md

---

### **Priority 4: Loose Files**
**Current loose files in Apex_Next root:**
- ✅ `Quick_Context.md` (needed, stays)
- ✅ `PROJECT_STATUS.md` (needed, stays)
- ✅ `DECISIONS.md` (needed, stays)
- ✅ `Session_Summary_Latest.md` (needed, stays)

**Principle:** Minimize loose files, but some are necessary for quick access

**Acceptable loose files:**
- High-frequency reference files
- Session management files
- System-wide status files

**Move to proper homes:**
- Project-specific files → `/Projects/[Project]/`
- System documentation → `/System/Documentation/`
- Templates → `/System/Templates/` or `/Projects/[Project]/templates/`

---

## 🎯 Task File Frontmatter Standard

### **All task files should include:**

```yaml
---
type: [system|project|client]
project: [Project Name]
purpose: [Brief description]
dependencies: [List of other files/systems]
last_updated: YYYY-MM-DD
status: [active|planning|on-hold|archived]
---
```

### **Examples:**

**apex_system_tasks.md:**
```yaml
---
type: system
project: Apex_Next System
purpose: System-level tasks that benefit all projects
dependencies: []
last_updated: 2025-10-14
status: active
---
```

**Consulting/Tasks.md:**
```yaml
---
type: project
project: Consulting
purpose: Build and improve consulting system (invoice, email, calendar)
dependencies: [apex_system_tasks.md]
last_updated: 2025-10-14
status: active
---
```

**Clients/Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025.md:**
```yaml
---
type: client
project: Consulting
client: Bronwyn Fitzpatrick
purpose: Bronwyn's tasks for 2025
dependencies: [Consulting/Tasks.md]
last_updated: 2025-10-14
status: active
---
```

---

## 🔍 Session Start Protocol

### **When starting a session:**

**1. Identify focus:**
- `ss apex` → Load apex_system_tasks.md
- `ss consulting` → Load Consulting/Tasks.md + relevant client files
- `ss client-bronwyn` → Load Bronwyn's tasks + Consulting/Tasks.md
- `ss dsnnw` → Load DSNNW/Tasks.md

**2. Load dependencies:**
- Check frontmatter for dependencies
- Load all referenced task files
- Load system files (Quick_Context, PROJECT_STATUS, etc.)

**3. Verify context:**
- Confirm which tasks are in progress
- Check blockers
- Review last session summary

---

## 📊 Migration Tracking

### **Master Migration File**
**Location:** `/Users/len/Downloads/To Bring into Apex Next/PROCESSING_STATUS.md`

**Purpose:** Track all data migration

**Structure:**
```markdown
# Data Migration Status

## Completed
- [x] Bronwyn Fitzpatrick client data
- [x] Invoice generation system
- [x] Session management system

## In Progress
- [ ] Other client communications files
- [ ] Bronwyn reference files (38 files)
- [ ] Email templates

## Pending
- [ ] Old Apex project data assessment
- [ ] Financial data migration
- [ ] Historical invoice extraction (2,013 PDFs)
```

---

## ✅ Action Items from This Analysis

### **Immediate (This Session):**

1. **Move consulting_tasks.md**
   - From: `/System/Tasks/consulting_tasks.md`
   - To: `/Projects/Consulting/Tasks.md`
   - Update: .zshrc references

2. **Move website_tasks.md**
   - From: `/System/Tasks/website_tasks.md`
   - To: `/Projects/Website/Tasks.md`
   - Update: .zshrc references

3. **Consolidate writing tasks**
   - Review: `/System/Tasks/writing_workflow_tasks.md`
   - Merge into: `/Projects/Writing/Tasks.md`
   - Or keep separate if workflow vs. content distinction is needed

4. **Archive setup_tasks.md**
   - Review: Is it complete?
   - Move to: `/System/Archive/` if done
   - Or keep if still active

5. **Add frontmatter to all task files**
   - Type, project, purpose, dependencies
   - Enables clear understanding of file role

### **Soon After:**

6. **Create Communications files for all clients**
   - Extract SMS from iMessage folders
   - Create `📧 [Client]_Communications.md` for each client
   - Link/embed in client folders

7. **Migrate Bronwyn reference files**
   - 38 files to organize by category
   - Move to `/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/📚 Reference/`

8. **Create email templates**
   - Invoice, quarterly, OS upgrade, adhoc
   - Location: `/Projects/Consulting/templates/`

9. **Assess old Apex project data**
   - Review `/Users/len/Apex/Projects/*`
   - Identify files to migrate
   - Convert formats as needed
   - Update PROCESSING_STATUS.md

10. **Create TASK_MANAGEMENT_GUIDE.md**
    - Document this structure
    - Include examples
    - Reference for future sessions

---

## 🎯 Summary

### **Clear Distinctions:**

**Apex System:**
- Location: `/System/`
- Tasks: `apex_system_tasks.md`
- Purpose: Tools, workflows, features that benefit all projects
- Portable: Can be copied to another computer

**Projects:**
- Location: `/Projects/[Project]/`
- Tasks: `[Project]/Tasks.md`
- Purpose: Your work in that domain
- Modular: Can be added/removed without breaking Apex

**Consulting (Special):**
- System: `/Projects/Consulting/` (tools to manage clients)
- Data: `/Projects/Consulting/Clients/[Client]/` (individual client work)
- Tasks: Two levels (system tasks + client tasks)

**Clients (Within Consulting):**
- Location: `/Projects/Consulting/Clients/[Client]/`
- Tasks: `📝 [Client]_Tasks_2025.md` (one file per year)
- Separate: Each client is independent entity

---

**This structure provides:**
✅ Clear separation of concerns  
✅ Modularity (projects can be added/removed)  
✅ Portability (Apex can run on different computers)  
✅ Scalability (easy to add new clients/projects)  
✅ Consistency (standard patterns across all projects)  
✅ Clarity (frontmatter explains file purpose)

---

**Next:** Implement the immediate action items to align current structure with this guide.
