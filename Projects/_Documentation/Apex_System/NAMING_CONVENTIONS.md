---
doc_type: apex_system
topics: ['naming', 'conventions', 'standards']
audience: developer
status: complete
---

# Naming Conventions

**Created:** 04-Oct-2025 13:36 CEST  
**Updated:** 16-Oct-2025 16:10 CEST  
**Purpose:** Establish consistent naming standards for folders, files, and aliases  
**Status:** Active - Standard for all files

---

## 🎯 Core Principles

### 1. Filename = WHAT IT IS
**The filename must describe what the file IS, not what it does**

**Examples:**
- ✅ `invoice_system_implementation.md` - Implementation work
- ✅ `bases_setup_plan.md` - Planning document  
- ✅ `client_onboarding_guide.md` - How-to guide
- ✅ `earnings_tracker.md` - Data tracking
- ❌ `invoice_generation.md` - Ambiguous (guide? plan? script?)

### 2. Location = STATE
**The folder location describes the state of the work**

- `_Active/` - Work in progress (has tasks)
- `_Complete/` - Finished work (dated, archived)
- `Reference/` - Timeless information (no tasks)

### 3. System/ vs Projects/
**Location also indicates if it's part of the system or about the system**

- `System/` - Files that ARE the system (scripts, config, executable)
- `Projects/` - Files ABOUT the system (documentation, work, guides)

---

## 🎯 Current Issues

### **Inconsistent Project Names:**
- ❌ `DSNNW` vs. `Deep_Sea_NN_Wars` (abbreviation vs. full name)
- ❌ `FuturesPresentPast` vs. `Futures_Present_Past` (no underscores vs. underscores)

### **Inconsistent Subfolder Names:**
- ❌ `Sessions` (capital S)
- ❌ `Tasks` (capital T)
- ❌ `drafts` (lowercase)
- ❌ `published` (lowercase)

### **Mixed Conventions:**
- System folders: `Session_History`, `Content_Registry` (underscores)
- Project folders: `FuturesPresentPast` (no underscores)
- Writing subfolders: `drafts`, `published` (lowercase)

---

## 📋 Proposed Naming Conventions

### **1. Project Names (Top Level)**

**Rule:** Use full descriptive names with underscores for multi-word projects

**Format:** `Category/Project_Name/`

**Examples:**
- ✅ `Games/Deep_Sea_NN_Wars/` (not DSNNW)
- ✅ `Games/Futures_Present_Past/` (not FuturesPresentPast)
- ✅ `Writing/Social_Media/` (not SocialMedia)
- ✅ `Clients/Client_Name/`

**Why:**
- Readable in file browsers
- Consistent with System/ folder naming
- Works well with scripts
- Clear for AI and humans

### **2. Standard Subfolders (All Projects)**

**Rule:** Capitalize first letter, use underscores for multi-word

**Standard Structure:**
```
Project_Name/
├── _Hub.md                    # Central navigation
├── Tasks/                     # Task management
├── Sessions/                  # Session history
├── Documentation/             # Project docs
├── Assets/                    # Project files
└── [Project-specific folders]
```

**For Games:**
```
Games/Project_Name/
├── _Hub.md
├── Tasks/
├── Sessions/
├── Documentation/
├── Design/                    # Game design docs
├── Narrative/                 # Story content
├── Code/                      # Source code
├── Assets/                    # Game assets
└── Archive/                   # Old versions
```

**For Writing:**
```
Writing/Category/
├── _Hub.md
├── Tasks/
├── Sessions/
├── Documentation/
├── Drafts/                    # Work in progress
├── Published/                 # Completed work
└── Archive/                   # Old versions
```

**For Clients:**
```
Clients/Client_Name/
├── _Hub.md
├── Tasks/
├── Sessions/
├── Documentation/
├── Files/                     # Client files
├── Invoices/                  # Billing
├── Communications/            # Emails, notes
└── Archive/                   # Completed work
```

### **3. File Names**

**Rule:** Use underscores, capitalize appropriately

**Hub Files:**
- ✅ `_Hub.md` (always)
- ✅ `_Current_Focus.md`
- ✅ `_Tasks.md`

**Documentation:**
- ✅ `Game_Design_Document.md`
- ✅ `Technical_Specification.md`
- ✅ `Meeting_Notes_2025-10-04.md`

**Code:**
- ✅ `game_logic.py` (Python convention - lowercase with underscores)
- ✅ `GameState.js` (JavaScript convention - PascalCase for classes)

**Content:**
- ✅ `Article_Title_Here.md`
- ✅ `Draft_Article_Name.md`

### **4. Aliases (Shell Commands)**

**Rule:** Use short, memorable abbreviations

**Format:** Lowercase, no underscores

**Examples:**
- ✅ `dsnnw` → `Games/Deep_Sea_NN_Wars/`
- ✅ `fpp` → `Games/Futures_Present_Past/`
- ✅ `social` → `Writing/Social_Media/`
- ✅ `articles` → `Writing/Articles/`
- ✅ `books` → `Writing/Books/`

**Subfolder Aliases:**
- ✅ `dsnnw-design` → `Games/Deep_Sea_NN_Wars/Design/`
- ✅ `dsnnw-code` → `Games/Deep_Sea_NN_Wars/Code/`
- ✅ `dsnnw-tasks` → `Games/Deep_Sea_NN_Wars/Tasks/`

---

## 🔄 Migration Plan

### **Phase 1: Rename Projects (If Approved)**

**Games:**
- `DSNNW/` → `Deep_Sea_NN_Wars/` (or keep DSNNW if you prefer)
- `FuturesPresentPast/` → `Futures_Present_Past/`

**Writing:**
- `SocialMedia/` → `Social_Media/`

### **Phase 2: Rename Subfolders**

**Writing subfolders:**
- `drafts/` → `Drafts/`
- `published/` → `Published/`

### **Phase 3: Update Aliases**

**Keep short aliases, update paths:**
- `dsnnw` → points to new path
- `fpp` → points to new path
- `social` → points to new path

### **Phase 4: Add Subfolder Aliases**

**New aliases for common subfolders:**
```bash
# DSNNW subfolders
alias dsnnw-design="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Design && lsl"
alias dsnnw-code="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Code && lsl"
alias dsnnw-tasks="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Tasks && lsl"
alias dsnnw-docs="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Documentation && lsl"

# FPP subfolders
alias fpp-design="cd $PROJECTS/Games/Futures_Present_Past/Design && lsl"
alias fpp-code="cd $PROJECTS/Games/Futures_Present_Past/Code && lsl"
alias fpp-tasks="cd $PROJECTS/Games/Futures_Present_Past/Tasks && lsl"

# Writing subfolders
alias articles-drafts="cd $PROJECTS/Writing/Articles/Drafts && lsl"
alias articles-pub="cd $PROJECTS/Writing/Articles/Published && lsl"
alias social-drafts="cd $PROJECTS/Writing/Social_Media/Drafts && lsl"
```

---

## 🎯 Recommendation

### **Option A: Full Consistency (Recommended)**

**Rename everything to match System/ conventions:**
- Use underscores for multi-word names
- Capitalize first letter of each word
- Consistent across all projects

**Pros:**
- ✅ Completely consistent
- ✅ Easy to remember rules
- ✅ Works well with scripts
- ✅ Professional appearance

**Cons:**
- ❌ Need to rename existing folders
- ❌ Update Obsidian links
- ❌ One-time migration effort

### **Option B: Keep Abbreviations, Standardize Subfolders**

**Keep project names as-is, fix subfolders:**
- Keep `DSNNW/` (short and memorable)
- Keep `FuturesPresentPast/` (already created)
- Standardize subfolders: `Drafts/`, `Published/`, etc.

**Pros:**
- ✅ Less migration work
- ✅ Short names are convenient
- ✅ Aliases already use abbreviations

**Cons:**
- ❌ Still inconsistent
- ❌ Harder to remember rules
- ❌ May confuse AI/scripts

### **Option C: Hybrid (Practical)**

**Use full names for new projects, keep existing:**
- Keep `DSNNW/` (already established)
- Rename `FuturesPresentPast/` → `Futures_Present_Past/` (easy fix)
- Rename `SocialMedia/` → `Social_Media/` (easy fix)
- Standardize all subfolders
- All new projects use full names with underscores

**Pros:**
- ✅ Minimal disruption to DSNNW
- ✅ Fix easy inconsistencies
- ✅ Clear standard for future
- ✅ Practical compromise

**Cons:**
- ❌ DSNNW remains inconsistent (but acceptable)

---

## 💡 My Recommendation: Option C (Hybrid)

**Reasoning:**
1. DSNNW is well-established, lots of references
2. FuturesPresentPast and SocialMedia are easy to fix
3. Establishes clear standard for future projects
4. Minimal disruption, maximum benefit

**Immediate Actions:**
1. ✅ Rename `FuturesPresentPast/` → `Futures_Present_Past/`
2. ✅ Rename `SocialMedia/` → `Social_Media/`
3. ✅ Rename `drafts/` → `Drafts/` (all writing folders)
4. ✅ Rename `published/` → `Published/` (all writing folders)
5. ✅ Add subfolder aliases to zshrc
6. ✅ Document standard for future projects

---

## 📋 Questions for You

### **1. Project Names:**
- Keep `DSNNW/` or rename to `Deep_Sea_NN_Wars/`?
- Rename `FuturesPresentPast/` → `Futures_Present_Past/`?
- Rename `SocialMedia/` → `Social_Media/`?

### **2. Subfolder Standard:**
- Capitalize all subfolders? (`Drafts/`, `Published/`, `Tasks/`, `Sessions/`)
- Or keep some lowercase?

### **3. Aliases:**
- Add subfolder aliases? (e.g., `dsnnw-design`, `articles-drafts`)
- How many levels deep?

### **4. Future Projects:**
- Always use full names with underscores?
- Or allow abbreviations for short projects?

---

## 🚀 Next Steps (After Your Decision)

1. **Approve naming convention**
2. **Create migration script** (if renaming)
3. **Update aliases** in zshrc
4. **Update Obsidian links** (if needed)
5. **Test everything**
6. **Document final standard**

---

**Status:** Awaiting your decision on naming convention  
**Recommendation:** Option C (Hybrid) - Practical and minimal disruption
