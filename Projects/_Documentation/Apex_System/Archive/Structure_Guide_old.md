---
doc_type: apex_system
topics: ['structure', 'guide', 'organization']
audience: developer
status: complete
---

# Apex Next - Directory Structure

**Last Updated:** 2025-10-04 17:50
**Status:** ✅ Current & Verified

---

## Overview

Apex Next uses a self-contained structure with clear separation between system files and project work.

```
/Users/len/Apex_Next/
├── README.md                    # Main entry point
├── Quick_Context.md             # Essential context for AI
├── STRUCTURE.md                 # This file
├── SETUP_STATUS.md              # Setup automation status
├── Session_Summary_Latest.md    # Current session link
├── .gitignore                   # Git configuration
│
├── System/                      # System files
│   ├── Documentation/
│   │   └── Reference/           # DSNNW analysis, reference docs
│   ├── Config/
│   │   ├── shell/               # zshrc_master.sh + backups
│   │   └── timezone_context.md
│   ├── Prompts/                 # session_start, session_end, etc.
│   ├── Scripts/                 # Utility scripts
│   ├── Tasks/                   # System development tasks
│   ├── Templates/               # Reusable templates
│   ├── Session_History/         # Session history (by date)
│   ├── Voice_Profile_System.md
│   └── Content_Export_System.md
│
└── Projects/                    # YOUR WORK (Obsidian vault) ⭐
    ├── _Dashboard.md
    ├── _Voice/
    ├── _Content_Registry/
    ├── _Templates/
    ├── Games/
    │   ├── Deep_Sea_NN_Wars/
    │   └── Futures_Present_Past/
    ├── Writing/
    │   ├── Social_Media/
    │   ├── Articles/
    │   └── Books/
    ├── Clients/
    ├── Home/
    └── .obsidian/               # Obsidian configuration
```

---

## Detailed Structure

### **System/Documentation/** (Reference Materials)
```
System/Documentation/
└── Reference/
    ├── DSNNW_Complete_Capture.md
    ├── DSNNW_Gameplay_Mechanics.md
    ├── DSNNW_Narrative_Elements.md
    ├── DSNNW_Technical_Structure.md
    ├── DSNNW_Tasks_Consolidated.md
    ├── DSNNW_Section_Masters_Complete.md
    ├── DSNNW_STRUCTURE_ANALYSIS.md
    ├── APEX_NEXT_STRUCTURE_EXPLAINED.md
    ├── TOKEN_USAGE_MYSTERY.md
    └── [Other reference docs]
```

**Purpose:** Reference materials and project analysis
**You touch:** When referencing project details

---

### **System/** (System Files)
```
System/
├── Voice_Profile_System.md      # How AI learns your voice
├── Content_Export_System.md     # Multi-format export
├── Documentation/               # Reference materials
├── Config/                      # Configuration files
├── Prompts/                     # AI prompts
├── Scripts/                     # Utility scripts
├── Tasks/                       # System tasks
├── Templates/                   # Reusable templates
└── Session_History/             # Session history by date
```

**Purpose:** All system-related files and documentation
**You touch:** Rarely (only when improving system)

---

### **System/Templates/** (Reusable Templates)
```
System/Templates/
├── article_template.md          # Article structure
├── hub_template.md              # Project hub
├── task_template.md             # Task format
└── session_summary_template.md  # Session summaries
```

**Purpose:** Templates for creating new content
**You touch:** When creating new content (copy template)

---

### **System/Prompts/** (AI Prompts)
```
System/Prompts/
├── session_start.md             # Start session
├── session_end.md               # End session
├── context_refresh.md           # Refresh context
└── health_check.md              # Check AI health
```

**Purpose:** Prompts for AI session management
**You touch:** Use shell commands (ss, se, cr, hc)

---

### **System/Config/** (Configuration Files)
```
System/Config/
├── shell/
│   ├── zshrc_master.sh         # Master .zshrc
│   └── [Backup versions]
├── timezone_context.md          # Time zone handling
└── [Other configs]
```

**Purpose:** Configuration files and settings
**You touch:** Rarely (only when changing settings)

---

### **System/Tasks/** (System Development Tasks)
```
System/Tasks/
├── setup_tasks.md              # Setup & installation tasks
└── [Other system tasks]
```

**Purpose:** Tasks for developing Apex Next itself
**You touch:** When improving the system

---

### **System/Session_History/** (Session History)
```
System/Session_History/
├── 2025-10-02/
│   └── [Session files]
├── 2025-10-03/
│   └── [Session files]
├── 2025-10-04/
│   ├── Session_Summary_2025-10-04.md
│   ├── Session_Update_2025-10-04_Final.md
│   └── FINAL_WRAP_UP.md
└── [Future sessions organized by date]
```

**Purpose:** Historical record of work sessions (organized by date)
**You touch:** AI creates these automatically
**Note:** `Session_Summary_Latest.md` in root always points to most recent

---

### **Projects/** (YOUR WORK) ⭐

```
Projects/
├── _Dashboard.md               # Main project dashboard
├── _Voice/                     # Voice profile data
│   ├── voice_profile.md
│   ├── style_guide.md
│   └── sample_writing/
│
├── _Content_Registry/          # Content tracking
│   ├── articles_registry.md
│   ├── social_registry.md
│   └── topics_map.md
│
├── Games/                      # Game development projects
│   ├── Deep_Sea_NN_Wars/      # Main game project
│   │   ├── _Hub.md            # Project hub
│   │   ├── Design/            # Game design docs
│   │   ├── Narrative/         # Story, dialogue, scrolls
│   │   ├── Code/              # Python modules
│   │   ├── Assets/            # Audio, art, data files
│   │   ├── Tools/             # Dev scripts
│   │   ├── Tasks/             # Task lists
│   │   ├── Documentation/     # Meta docs
│   │   └── Archive/           # Old versions
│   │
│   └── Futures_Present_Past/  # Second game project
│       └── [Similar structure]
│
├── Writing/                    # Content creation
│   ├── Social_Media/          # X/Twitter posts
│   │   ├── _Hub.md
│   │   ├── posts.md
│   │   ├── ideas.md
│   │   └── Tasks/
│   │
│   ├── Articles/
│   │   ├── _Hub.md
│   │   ├── Drafts/            # Work in progress
│   │   ├── Published/         # Published articles
│   │   └── Tasks/
│   │
│   └── Books/
│       ├── _Hub.md
│       ├── YogaBook/
│       └── Tasks/
│
├── Clients/                    # Client work
│   ├── _Clients_Hub.md
│   ├── ClientA/
│   │   ├── _Hub.md
│   │   ├── work_log.md
│   │   ├── invoices/
│   │   └── notes/
│   └── ClientB/
│       └── [Similar structure]
│
├── Home/                       # Personal/household
│   ├── _Hub.md
│   └── renovation.md
│
└── .obsidian/                  # Obsidian configuration
    ├── plugins/
    └── [Obsidian settings]
```

**Purpose:** All your actual work
**You touch:** Daily (this is where you work)
**Obsidian vault:** Points to this folder

---

## Key Principles

### **1. Self-Contained**
- Everything in one folder (Apex_Next)
- Easy to backup (copy one folder)
- Easy to migrate (move one folder)
- Easy to sync (if needed)

### **2. Clear Separation**
- System files (top level)
- Project work (Projects/)
- No mixing

### **3. Type Grouping**
- Projects grouped by type (Games, Writing, Clients)
- Similar workflows together
- Easy to navigate
- Matches mental model

### **4. Hub-Based Navigation**
- Each project has _Hub.md
- Central navigation point
- Links to all project files
- Current focus visible

### **5. Portable**
- Standard file formats (.md, .json, .py)
- No proprietary formats
- Works on any system
- Platform-agnostic

---

## Obsidian Integration

**Obsidian vault location:**
```
/Users/len/Apex_Next/Projects/
```

**What Obsidian sees:**
- All your projects
- _Dashboard.md (main hub)
- All project hubs
- All content files

**What Obsidian doesn't see:**
- System/ (outside vault)
- Templates/ (outside vault)
- Config/ (outside vault)

**This is intentional:**
- Obsidian focuses on your work
- System files don't clutter vault
- Clean separation

---

## Windsurf Integration

**Windsurf workspace location:**
```
/Users/len/Apex_Next/
```

**What Windsurf sees:**
- Everything (system + projects)
- Can edit system files
- Can edit project files
- Full context

**This is intentional:**
- AI can help with system improvements
- AI can help with project work
- Full access when needed

---

## Git Integration

**Git repository location:**
```
/Users/len/Apex_Next/
```

**What Git tracks:**
- System files (documentation, templates)
- Project files (your work)
- Configuration files

**What Git ignores:**
```
.DS_Store
*.swp
*.bak
.obsidian/workspace
[Sensitive files if needed]
```

**Strategy:**
- Local Git only (no remote)
- Version control for everything
- Easy rollback if needed
- History of changes

---

## Migration Path

### **From Old Apex:**

```
Old: /Users/len/Apex/Projects/Writing/
New: /Users/len/Apex_Next/Projects/Writing/

Old: /Users/len/Apex/Projects/Video_Games/Deep_Sea_NN_Wars/
New: /Users/len/Apex_Next/Projects/Games/DSNNW/
```

**Process:**
1. Export project from old Apex
2. Transform to new format
3. Move to Apex_Next/Projects/
4. Test workflow
5. Refine as needed

**Timeline:**
- One project per week
- Test thoroughly
- Don't rush
- Refine structure as you go

---

## Shell Aliases

**Updated for this structure:**

export APEX_NEXT="/Users/len/Apex_Next"
export PROJECTS="$APEX_NEXT/Projects"

# Navigation
alias apex="cd $APEX_NEXT && ls -la"
alias projects="cd $PROJECTS && ls -la"
alias dsnnw="cd $PROJECTS/Games/Deep_Sea_NN_Wars"
alias fpp="cd $PROJECTS/Games/Futures_Present_Past"
alias social="cd $PROJECTS/Writing/Social_Media"
alias articles="cd $PROJECTS/Writing/Articles"
alias clients="cd $PROJECTS/Clients"

# Windsurf
alias wsapex="cd $APEX_NEXT && windsurf ."
alias wsprojects="cd $PROJECTS && windsurf ."
```

---

## Benefits of This Structure

### **For You:**
- ✅ Everything in one place
- ✅ Clear organization
- ✅ Easy to navigate
- ✅ Matches how you think
- ✅ Room to grow

### **For AI:**
- ✅ Clear context (system vs projects)
- ✅ Can find files easily
- ✅ Understands relationships
- ✅ Can help with both system and projects

### **For Tools:**
- ✅ Obsidian: Clean vault (just projects)
- ✅ Windsurf: Full access (system + projects)
- ✅ Git: Version control everything
- ✅ Backup: One folder to backup

---

## Next Steps

1. ✅ Structure finalized
2. 🔨 Create folder structure
3. 📋 Set up Obsidian vault
4. 📋 Initialize Git
5. 📋 Begin migration (one project at a time)

---

**This structure is designed to grow with you while staying organized.**
