# Apex Next - Directory Structure

**Last Updated:** 2025-10-02 15:33
**Status:** ✅ Finalized & Reorganized

---

## Overview

Apex Next uses a self-contained structure with clear separation between system files and project work.

```
/Users/len/Apex_Next/
├── README.md                # Main entry point
├── Quick_Context.md         # Essential context for AI
├── STRUCTURE.md             # This file
├── Session_Summary_Latest.md # Current session link
├── .gitignore               # Git configuration
│
├── Documentation/           # All guides and documentation
│   ├── Guides/             # How-to guides
│   ├── Strategy/           # Planning documents
│   └── Reference/          # Reference materials
│
├── System/                  # System documentation
├── Templates/               # Reusable templates
├── Prompts/                 # AI prompts
├── Config/                  # Configuration files
├── Tasks/                   # System development tasks
├── Sessions/                # Session history (by date)
└── Projects/                # YOUR WORK (Obsidian vault) ⭐
```

---

## Detailed Structure

### **Documentation/** (Guides & Reference)
```
Documentation/
├── Guides/
│   ├── Quick_Start_Guide.md          # Getting started
│   ├── TASK_MANAGEMENT_GUIDE.md      # Task management system
│   ├── SESSION_MANAGEMENT_EXPLAINED.md # Session workflow
│   ├── BASES_QUICK_START.md          # Obsidian Bases setup
│   └── QUICK_COMMANDS.md             # Shell command reference
│
├── Strategy/
│   ├── OBSIDIAN_BASES_STRATEGY.md    # Bases implementation plan
│   └── README_NEXT_STEPS.md          # Next steps and planning
│
└── Reference/
    ├── ANSWERS_2025-10-02.md         # Q&A from sessions
    └── ORGANIZATION_PROPOSAL.md      # This reorganization plan
```

**Purpose:** All guides, strategies, and reference materials
**You touch:** When learning or referencing how things work

---

### **System/** (System Documentation)
```
System/
├── Voice_Profile_System.md      # How AI learns your voice
├── Content_Export_System.md     # Multi-format export
├── Task_Dependency_System.md    # Task management
└── [Other system docs]
```

**Purpose:** Documentation about how Apex Next works
**You touch:** Rarely (only when improving system)

---

### **Templates/** (Reusable Templates)
```
Templates/
├── article_template.md          # Article structure
├── hub_template.md              # Project hub
├── task_template.md             # Task format
└── session_summary_template.md  # Session summaries
```

**Purpose:** Templates for creating new content
**You touch:** When creating new content (copy template)

---

### **Prompts/** (AI Prompts)
```
Prompts/
├── session_start.md             # Start session
├── session_end.md               # End session
├── context_refresh.md           # Refresh context
└── health_check.md              # Check AI health
```

**Purpose:** Prompts for AI session management
**You touch:** Copy/paste to Windsurf chat

---

### **Config/** (Configuration Files)
```
Config/
├── shell/
│   ├── zshrc_master.sh         # Master .zshrc
│   └── README.md               # Installation guide
├── timezone_context.md          # Time zone handling
└── [Other configs]
```

**Purpose:** Configuration files and settings
**You touch:** Rarely (only when changing settings)

---

### **Tasks/** (System Development Tasks)
```
Tasks/
├── setup_tasks.md              # Setup & installation tasks
└── [Other system tasks]
```

**Purpose:** Tasks for developing Apex Next itself
**You touch:** When improving the system

---

### **Sessions/** (Session History)
```
Sessions/
├── 2025-10-01/
│   ├── Session_Summary_2025-10-01.md  # Session summary
│   └── Session_Log_2025-10-01.md      # Detailed log
│
├── 2025-10-02/
│   └── Session_Summary_2025-10-02.md  # Session summary
│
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
│   ├── DSNNW/
│   │   ├── _Hub.md            # Project hub
│   │   ├── _Brain.md          # Game concept/lore
│   │   ├── _Current_Focus.md  # What you're working on
│   │   ├── Code/              # Python modules
│   │   ├── Assets/            # Audio, art, story
│   │   ├── Design/            # Design docs
│   │   ├── Tasks/             # Task lists
│   │   └── Sessions/          # Session summaries
│   │
│   └── FuturesPresentPast/
│       └── [Similar structure]
│
├── Writing/                    # Content creation
│   ├── SocialMedia/
│   │   ├── _Hub.md
│   │   ├── posts.md
│   │   ├── ideas.md
│   │   └── Tasks/
│   │
│   ├── Articles/
│   │   ├── _Hub.md
│   │   ├── drafts/
│   │   ├── published/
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

```bash
export APEX_NEXT="/Users/len/Apex_Next"
export PROJECTS="$APEX_NEXT/Projects"

# Navigation
alias apex="cd $APEX_NEXT"
alias projects="cd $PROJECTS"
alias dsnnw="cd $PROJECTS/Games/DSNNW"
alias social="cd $PROJECTS/Writing/SocialMedia"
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
