---
doc_type: apex_system
topics: ['tasks', 'management', 'analysis']
audience: developer
status: complete
---

# Task Management System Analysis - 14/10/2025

**Date:** 14/10/2025 07:12 CEST  
**Purpose:** Clarify task management structure and identify any inconsistencies or redundancies

---

## 🎯 Current Task File Structure

### **System-Level Tasks** (`/System/Tasks/`)

1. **apex_system_tasks.md**
   - Created: 2025-10-11
   - Purpose: System-level tasks that benefit ALL projects
   - Scope: Obsidian Bases, plugins, Master Projects Base, Master Tasks Base
   - Status: Foundation building

2. **consulting_tasks.md**
   - Created: 2025-10-11
   - Purpose: Consulting project tasks (invoice system, email automation, calendar)
   - Scope: Client management, invoice generation, automation
   - Status: Phase 1 in progress

3. **website_tasks.md**
   - Created: 2025-10-11
   - Purpose: Website development tasks
   - Scope: Design changes, content strategy, technical tasks
   - Status: Active

4. **setup_tasks.md**
   - Purpose: Initial system setup tasks
   - Status: Unknown (needs review)

5. **writing_workflow_tasks.md**
   - Purpose: Writing workflow tasks
   - Status: Unknown (needs review)

### **Project-Level Tasks** (`/Projects/`)

1. **Deep_Sea_NN_Wars/Tasks.md**
   - Game project tasks
   
2. **Writing/Articles/Tasks.md**
   - Article writing tasks

3. **Writing/Books/Tasks.md**
   - Book writing tasks

4. **Writing/Social_Media/Tasks.md**
   - Social media tasks

---

## 🔍 Git Commit Analysis (Oct 9-14)

### **Major Work Streams:**

**1. Invoice System Development (Oct 9-10)**
- Invoice generation scripts created (generate_invoice_v2.py)
- HTML invoice formatting
- Strategic documentation (INVOICE_SYSTEM_COMPLETE.md, etc.)
- Test invoice for Tim Boyce
- **Commits:** 1dc6728, 9399430, 7052c01, fdcab86, 8a0cffe

**2. Client Data Organization (Oct 9)**
- 6 clients onboarded
- SMS exports (3,534 messages)
- Consulting structure reorganized
- Client histories merged
- **Commits:** 99864a8, 802e1a1, 01c1b82, 136e56a, 466eb9f

**3. Session Management System (Oct 11)**
- Enhanced .zshrc with task file integration
- Created session checklists
- Obsidian relationships documentation
- **Commits:** 5f3e4a1, 2d2e96d, 4337fe4, 8726d71

**4. Apex System Tasks Created (Oct 11)**
- apex_system_tasks.md created
- Obsidian Bases planning
- Cross-project workflows
- **Commits:** 20dc7e3, b70d04e

**5. System Clarification (Oct 12)**
- Architecture questions answered
- File naming conventions discussed
- Invoice organization (per-client folders)
- 144 pre-September tasks marked complete
- Obsidian Bases implementation plan
- **Commits:** dd37082, 28cfc01, 48b09bc, 575cee8, 3f33003, 065f573, 890e386, 51d0c31

**6. Bronwyn Workflow Development (Oct 12-13)**
- Tasks file restructured (reverse chronological)
- Full year scheduling added
- Time tracking format for invoices
- Dashboard refinements
- File naming consistency
- **Commits:** 801d93b through 7100cee (20+ commits)

---

## 📊 Task Management Intent Analysis

### **Original Apex Idea:**
Each project has its own Tasks.md file in the project folder.

### **Current Implementation:**
**Hybrid approach with two levels:**

**Level 1: System Tasks** (`/System/Tasks/`)
- Cross-cutting concerns that affect multiple projects
- Examples: Obsidian Bases setup, plugins, session management
- Benefits ALL projects simultaneously

**Level 2: Project Tasks** (`/Projects/[Project]/Tasks.md`)
- Project-specific tasks
- Examples: DSNNW game features, article topics, social media posts

### **The Crossover Issue:**
**Consulting project has BOTH:**
- `/System/Tasks/consulting_tasks.md` (created Oct 11)
- No `/Projects/Consulting/Tasks.md` file

**This creates ambiguity:**
- Is consulting a "system" or a "project"?
- Should it follow the same pattern as Games/Writing?

---

## 🚨 Identified Issues

### **1. Inconsistent Task File Locations**

**System/Tasks/ contains:**
- apex_system_tasks.md ✅ (system-level, benefits all)
- consulting_tasks.md ❓ (project-specific, should be in Projects?)
- website_tasks.md ❓ (project-specific, should be in Projects?)
- writing_workflow_tasks.md ❓ (project-specific, should be in Projects?)
- setup_tasks.md ❓ (one-time setup, archive after complete?)

**Projects/ contains:**
- Deep_Sea_NN_Wars/Tasks.md ✅
- Writing/Articles/Tasks.md ✅
- Writing/Books/Tasks.md ✅
- Writing/Social_Media/Tasks.md ✅
- **Missing:** Consulting/Tasks.md ❌

### **2. Potential Duplication**

**Writing tasks split across:**
- `/System/Tasks/writing_workflow_tasks.md`
- `/Projects/Writing/Articles/Tasks.md`
- `/Projects/Writing/Books/Tasks.md`
- `/Projects/Writing/Social_Media/Tasks.md`

**Is this intentional?**
- Workflow tasks vs. content tasks?
- Or should they be consolidated?

### **3. Unclear Hierarchy**

**Current structure suggests:**
```
System Tasks (cross-project)
  ├── apex_system_tasks.md
  ├── consulting_tasks.md (?)
  ├── website_tasks.md (?)
  └── writing_workflow_tasks.md (?)

Project Tasks (project-specific)
  ├── Games/DSNNW/Tasks.md
  ├── Writing/Articles/Tasks.md
  ├── Writing/Books/Tasks.md
  └── Writing/Social_Media/Tasks.md
```

**Should it be:**
```
System Tasks (cross-project only)
  └── apex_system_tasks.md

Project Tasks (all projects)
  ├── Consulting/Tasks.md
  ├── Website/Tasks.md
  ├── Games/DSNNW/Tasks.md
  ├── Writing/Articles/Tasks.md
  ├── Writing/Books/Tasks.md
  └── Writing/Social_Media/Tasks.md
```

---

## 🔄 Crossover Between Consulting and Apex System

### **Natural Dependencies:**

**Consulting needs Apex System:**
- Obsidian Bases → Invoice tracking
- Shell Commands → "Generate Invoice" button
- Buttons → One-click actions
- Dataview → Financial queries

**Apex System benefits from Consulting:**
- Real-world testing of Bases
- Practical use case for automation
- Drives plugin requirements

### **Current Approach:**
**consulting_tasks.md tracks:**
- Phase 1: Invoice System (scripts, templates)
- Phase 2: Email Automation (depends on Buttons + Shell Commands)
- Phase 3: Calendar Integration

**apex_system_tasks.md tracks:**
- Obsidian Bases setup
- Plugin installation (Shell Commands, Buttons)
- Master Projects/Tasks Bases

**The crossover is documented:**
- consulting_tasks.md notes dependency on apex_system_tasks.md
- apex_system_tasks.md notes consulting as use case

---

## 💡 Recommendations

### **Option A: Maintain Current Hybrid (Minimal Change)**

**Keep:**
- `/System/Tasks/apex_system_tasks.md` (system-level only)
- `/System/Tasks/consulting_tasks.md` (project-level, but OK here)
- `/System/Tasks/website_tasks.md` (project-level, but OK here)

**Rationale:**
- Consulting and Website are YOUR work (not client projects)
- Different from Games/Writing (creative projects)
- System/Tasks/ = "Len's Work"
- Projects/ = "Creative Projects"

**Action:**
- Document this distinction clearly
- No file moves needed

### **Option B: Strict Separation (More Consistent)**

**Move to Projects:**
- `/System/Tasks/consulting_tasks.md` → `/Projects/Consulting/Tasks.md`
- `/System/Tasks/website_tasks.md` → `/Projects/Website/Tasks.md`
- `/System/Tasks/writing_workflow_tasks.md` → `/Projects/Writing/Tasks.md` (consolidate with sub-tasks)

**Keep in System:**
- `/System/Tasks/apex_system_tasks.md` (only true system tasks)

**Archive:**
- `/System/Tasks/setup_tasks.md` → `/System/Archive/` (if complete)

**Rationale:**
- Clear separation: System vs. Projects
- Consistent with original Apex idea
- Each project has ONE Tasks.md file
- Easier to understand hierarchy

**Action:**
- Move 3 files
- Update .zshrc references
- Update session start/end scripts
- Test workflow

### **Option C: Consolidate Writing Tasks**

**Merge:**
- `/System/Tasks/writing_workflow_tasks.md` content into:
  - `/Projects/Writing/Articles/Tasks.md`
  - `/Projects/Writing/Books/Tasks.md`
  - `/Projects/Writing/Social_Media/Tasks.md`

**Or create:**
- `/Projects/Writing/Tasks.md` (master writing tasks)
- Keep sub-project tasks in subfolders

**Rationale:**
- Eliminate duplication
- Single source of truth per project
- Clearer task ownership

---

## 🎯 Questions for Decision

1. **Is the System/Tasks/ vs. Projects/ distinction intentional?**
   - System = Your work (Consulting, Website)
   - Projects = Creative work (Games, Writing)

2. **Should consulting_tasks.md move to Projects/Consulting/?**
   - Pro: Consistent with other projects
   - Con: Consulting is "work" not "creative project"

3. **What's the purpose of writing_workflow_tasks.md?**
   - Workflow setup vs. content creation?
   - Should it be consolidated?

4. **Is setup_tasks.md still needed?**
   - Archive if complete?
   - Or keep for reference?

5. **How should crossover be managed?**
   - Current approach (documented dependencies) working?
   - Or need tighter integration?

---

## 📋 Systematic Approach Going Forward

### **To Avoid Rework:**

**1. Document Task File Purpose**
- Each task file should have clear frontmatter:
  ```yaml
  ---
  project: [Project Name]
  type: [system|project|workflow]
  purpose: [Brief description]
  dependencies: [List of other task files]
  ---
  ```

**2. Clear Hierarchy**
- Decide on ONE structure and stick to it
- Document in TASK_MANAGEMENT_GUIDE.md

**3. Regular Reviews**
- Monthly check: Are task files in right place?
- Archive completed setup tasks
- Consolidate duplicates

**4. Crossover Management**
- Use frontmatter dependencies
- Link between related tasks
- Update both files when dependencies change

**5. Session Start Protocol**
- Load relevant task files based on focus
- Check dependencies before starting work
- Update both system and project tasks as needed

---

## 📊 Current Status Summary

### **What's Working:**
✅ Git commits provide clear history  
✅ Major work streams well documented  
✅ Crossover dependencies noted  
✅ Session management system in place

### **What Needs Clarification:**
❓ Task file location logic (System vs. Projects)  
❓ Writing tasks duplication  
❓ Consulting as "system" or "project"  
❓ Purpose of setup_tasks.md

### **What Needs Action:**
🔨 Decide on task file structure (Option A, B, or C)  
🔨 Document decision in TASK_MANAGEMENT_GUIDE.md  
🔨 Move files if needed (Option B or C)  
🔨 Update .zshrc if files move  
🔨 Add frontmatter to all task files

---

## 🎯 Recommended Next Steps

**Immediate (This Session):**
1. Review this analysis
2. Decide on Option A, B, or C
3. Document decision

**Soon After:**
4. Implement chosen option (move files if needed)
5. Create TASK_MANAGEMENT_GUIDE.md
6. Add frontmatter to all task files
7. Update .zshrc references
8. Test workflow

**Ongoing:**
9. Monthly task file review
10. Archive completed tasks
11. Check for duplication

---

**Status:** Analysis complete, awaiting decision on structure  
**Next:** User decides on Option A, B, or C  
**Impact:** Minimal if Option A, moderate if Option B or C
