---
doc_type: apex_system
topics: ['context', 'ai', 'session-management']
audience: developer
status: complete
---

# Context Management System - Apex_Next

**Date:** 14/10/2025 09:18 CEST  
**Purpose:** Define how AI context is loaded and managed across different session types  
**Philosophy:** Layered loading, minimal context, focused work

---

## 🎯 Core Problem

**Current Reality (This Session):**
AI needs to understand:
- Apex system architecture
- Obsidian Bases strategy
- Session management system
- Consulting project structure
- Invoice generation system
- Email automation plans
- Individual client workflows
- Data migration status
- Task management hierarchy

**Result:** Context overload, risk of hallucination, difficult to maintain focus

**Solution:** Layered context loading based on session type and focus

---

## 📋 Learning from Old Apex

### **What Worked in Old Apex:**

**1. Session Initializer (Apex_Session_Initializer.json)**
- Step-by-step protocol for AI
- Project selection mechanism
- Required files list per project
- Clear confirmation steps
- File access protocol (read-only default)

**2. Structured Documentation**
- System / Planning / Reference separation
- Guides / Tutorials / Reference materials
- Architecture Decision Records
- Historical context preservation

**3. Project-Specific Context**
- Each project had its own session files
- Tasks, history, and context per project
- System tasks separate from project tasks

### **What to Evolve:**

**1. JSON → Markdown**
- More readable, editable in Obsidian
- Better for AI (natural language vs. structured data)
- Easier to maintain and version control

**2. File Access Protocol**
- Old Apex: Read-only default, request permission
- Apex_Next: AI has file access in IDE, use git for safety
- Focus on "what to load" not "how to access"

**3. Context Window Management**
- Old Apex: Monitor context, summarize periodically
- Apex_Next: Layered loading, load only what's needed

---

## 🏗️ Apex_Next Context Architecture

### **Three-Level Loading System**

```
Level 1: SYSTEM CONTEXT (Always Load)
├── What is Apex?
├── How does it work?
├── User preferences
└── Session management rules

Level 2: PROJECT CONTEXT (Load for Project Work)
├── What is this project?
├── Current status
├── Key files
└── Dependencies

Level 3: MODULE CONTEXT (Load for Specific Work)
├── Specific component/client/feature
├── Detailed tasks
└── Implementation details
```

---

## 📁 File Structure for Context Management

### **New Structure:**

```
/Users/len/Apex_Next/
│
├── System/
│   ├── Context/                          # NEW: System-level context
│   │   ├── Apex_Overview.md              # What is Apex? (Level 1)
│   │   ├── AI_Instructions.md            # How to work with Apex (Level 1)
│   │   └── Session_Protocol.md           # Session start/end rules (Level 1)
│   │
│   ├── Documentation/
│   │   ├── Guides/                       # How-to guides
│   │   ├── Reference/                    # Technical reference
│   │   └── Strategy/                     # Planning documents
│   │
│   └── Tasks/
│       └── apex_master.md                # System-level tasks
│
├── Users/
│   └── Len/
│       ├── Voice/
│       │   ├── voice_profile.md          # Level 1
│       │   └── how_len_thinks.md         # Level 1
│       ├── Quick_Context.md              # Level 1
│       ├── Preferences.md                # Level 1
│       └── Session_History/
│           └── Development/              # Apex development sessions
│
├── Projects/
│   ├── Consulting/
│   │   ├── Context/                      # NEW: Project context
│   │   │   └── Consulting_Overview.md    # What is Consulting? (Level 2)
│   │   ├── Tasks.md                      # Level 2
│   │   ├── Dashboard.md                  # Level 2
│   │   ├── Session_History/              # Consulting work sessions
│   │   └── Clients/
│   │       └── Bronwyn_Fitzpatrick/
│   │           └── Bronwyn_Tasks_2025.md # Level 3
│   │
│   └── Games/
│       └── Deep_Sea_NN_Wars/
│           ├── Context/                  # NEW: Project context
│           │   └── DSNNW_Overview.md     # What is DSNNW? (Level 2)
│           ├── Tasks.md                  # Level 2
│           └── Modules/
│               └── Combat_System/
│                   └── combat_tasks.md   # Level 3
│
├── Quick_Context.md                      # Level 1 (stays at root)
├── PROJECT_STATUS.md                     # Level 1 (stays at root)
└── DECISIONS.md                          # Level 1 (stays at root)
```

---

## 📋 Level 1: System Context (Always Load)

### **Purpose:**
Provide AI with essential understanding of Apex and user preferences

### **Files to Load:**

**1. System/Context/Apex_Overview.md**
```markdown
# What is Apex?

Apex_Next is a personal productivity system that:
- Manages projects (Consulting, Games, Writing, Website)
- Uses Obsidian for visualization and navigation
- Leverages AI (Claude/Cascade) for assistance
- Maintains separation between system, user, and projects
- Emphasizes modularity and portability

## Core Principles
- Separation of concerns
- Modularity (projects can be added/removed)
- Portability (system can run on different computers)
- Best practices over rigid structure
- Pragmatic, not perfect

## Key Components
- Obsidian: Visualization, Bases, navigation
- Python scripts: Automation (invoice generation, etc.)
- Git: Version control
- Markdown: Primary format for human-readable files
```

**2. System/Context/AI_Instructions.md**
```markdown
# How to Work with Apex

## Session Types

### Development Session (Building Apex)
- Focus: System architecture, infrastructure, setup
- Load: Level 1 + System tasks
- Example: Setting up Obsidian Bases, restructuring files

### Project Session (Using Apex)
- Focus: Actual project work
- Load: Level 1 + Level 2 (project) + Level 3 (module if needed)
- Example: Working with Bronwyn, designing DSNNW combat

## File Management
- Read files as needed (you have access in IDE)
- Make changes directly (git provides safety)
- Commit frequently with clear messages
- No permission protocol needed (trust + git)

## Context Management
- Load only what's needed for current focus
- Ask user if unclear which level to load
- Summarize progress periodically
- Create session summaries at end

## Task Management
- Update task files during session
- Mark completed tasks
- Add new tasks as discovered
- Note blockers and dependencies
```

**3. System/Context/Session_Protocol.md**
```markdown
# Session Start/End Protocol

## Session Start

### User runs: `ss [focus]`
Example: `ss consulting`, `ss apex`, `ss dsnnw`

### AI loads:
1. Level 1 files (always)
2. Level 2 files (if project focus)
3. Level 3 files (if module focus)

### AI confirms:
- Name: Len
- Language: British English
- Date format: DD/MM/YYYY
- Current time & date
- Icons: ✅ 🔨 📋 ⚠️ 💡 🎯 🔄
- Current focus
- Last session summary
- Today's goal

## Session End

### AI completes:
1. Update task files (mark completed, add new)
2. Create context for next session
3. Create session summary
4. Update PROJECT_STATUS.md
5. Commit to git with clear message
6. Confirm completion checklist
```

**4. Users/Len/Voice/voice_profile.md**
```markdown
# Len's Voice Profile
[Existing content]
```

**5. Users/Len/Voice/how_len_thinks.md**
```markdown
# How Len Thinks
[Existing content]
```

**6. Users/Len/Quick_Context.md**
```markdown
# Quick Context
[Existing content - essential info]
```

**7. Quick_Context.md (root)**
```markdown
# Apex_Next Quick Context
[System-wide quick reference]
```

**8. PROJECT_STATUS.md**
```markdown
# Project Status
[Overall progress across all projects]
```

**9. DECISIONS.md**
```markdown
# Key Decisions
[Important architectural decisions]
```

**10. Session_Summary_Latest.md**
```markdown
# Latest Session Summary
[What happened last session]
```

---

## 📋 Level 2: Project Context (Load for Project Work)

### **Purpose:**
Provide AI with understanding of specific project

### **Files to Load:**

**Example: Consulting Project**

**1. Projects/Consulting/Context/Consulting_Overview.md**
```markdown
# Consulting Project Overview

## What is This?
Consulting is Len's paid client work. This project manages:
- 5 active clients (Bronwyn, Tim, Elizabeth, Jennifer, Alison)
- 1 archived client (Rachel)
- Invoice generation and tracking
- Email communications
- Session scheduling

## Structure
- System: Tools to manage clients (scripts, templates, Dashboard)
- Data: Individual client folders (tasks, communications, invoices)

## Current Status
- Phase 1: Invoice generation (90% complete)
- Phase 2: Email automation (blocked on Obsidian plugins)
- Phase 3: Calendar integration (planned)

## Dependencies
- Requires: Obsidian Bases (for client tracking)
- Requires: Shell Commands + Buttons (for automation)
- See: System/Tasks/apex_master.md

## Key Files
- Tasks.md - Consulting system tasks
- Dashboard.md - Central command center
- scripts/generate_invoice.py - Invoice generation
- Clients/[Client]/ - Individual client folders

## Session History
- Location: Projects/Consulting/Session_History/
- Type: Project work sessions (using Apex)
```

**2. Projects/Consulting/Tasks.md**
```markdown
# Consulting System Tasks
[Current tasks for building/improving consulting system]
```

**3. Projects/Consulting/Dashboard.md**
```markdown
# Consulting Dashboard
[Overview of clients, sessions, invoices]
```

---

## 📋 Level 3: Module Context (Load for Specific Work)

### **Purpose:**
Provide AI with detailed context for specific component/client/feature

### **Files to Load:**

**Example: Working with Bronwyn**

**1. Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Tasks_2025.md**
```markdown
# Bronwyn's Tasks for 2025
[Detailed tasks, sessions, ongoing work]
```

**2. Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Profile.md**
```markdown
# Bronwyn's Profile
[Contact info, rate, preferences]
```

**Example: Working on DSNNW Combat System**

**1. Projects/Games/Deep_Sea_NN_Wars/Modules/Combat_System/combat_tasks.md**
```markdown
# Combat System Tasks
[Detailed tasks for combat system implementation]
```

**2. Projects/Games/Deep_Sea_NN_Wars/Modules/Combat_System/combat_design.md**
```markdown
# Combat System Design
[Design specifications, mechanics, algorithms]
```

---

## 🔧 Implementation: Updated .zshrc

### **Session Start Commands:**

```bash
# Level 1: System context only (Apex development)
ss apex
# Loads: Level 1 files + System/Tasks/apex_master.md

# Level 2: Project context (Consulting work)
ss consulting
# Loads: Level 1 + Consulting/Context/Consulting_Overview.md + Consulting/Tasks.md + Dashboard.md

# Level 3: Module context (Specific client)
ss consulting client-bronwyn
# Loads: Level 1 + Level 2 + Bronwyn_Tasks_2025.md + Bronwyn_Profile.md

# Level 3: Module context (Specific game module)
ss dsnnw combat
# Loads: Level 1 + Level 2 (DSNNW) + combat_tasks.md + combat_design.md
```

### **Updated ss() function:**

```bash
ss() {
    local current_time=$(date +"%H:%M")
    local current_date=$(date +"%d/%m/%Y")
    local focus="${1:-general}"
    local module="${2:-}"
    
    echo ""
    echo "=== 📋 COPY THIS BLOCK ==="
    echo ""
    cat << EOF
/start

Current time: ${current_time} Slovakia time
Current date: ${current_date}
Focus: ${focus}
Module: ${module}

Read these files (LEVEL 1 - System Context):
1. /Users/len/Apex_Next/System/Context/Apex_Overview.md
2. /Users/len/Apex_Next/System/Context/AI_Instructions.md
3. /Users/len/Apex_Next/System/Context/Session_Protocol.md
4. /Users/len/Apex_Next/Users/Len/Voice/voice_profile.md
5. /Users/len/Apex_Next/Users/Len/Voice/how_len_thinks.md
6. /Users/len/Apex_Next/Users/Len/Quick_Context.md
7. /Users/len/Apex_Next/Quick_Context.md
8. /Users/len/Apex_Next/PROJECT_STATUS.md
9. /Users/len/Apex_Next/DECISIONS.md
10. /Users/len/Apex_Next/Session_Summary_Latest.md
EOF

    # Level 2: Project context
    case $focus in
        apex|apex-dev|system)
            echo "11. /Users/len/Apex_Next/System/Tasks/apex_master.md"
            ;;
        consulting)
            echo ""
            echo "Read these files (LEVEL 2 - Project Context):"
            echo "11. /Users/len/Apex_Next/Projects/Consulting/Context/Consulting_Overview.md"
            echo "12. /Users/len/Apex_Next/Projects/Consulting/Tasks.md"
            echo "13. /Users/len/Apex_Next/Projects/Consulting/📊 Dashboard.md"
            
            # Level 3: Module context (specific client)
            if [ -n "$module" ]; then
                local client_name="${module#client-}"
                client_name="${client_name^}"
                echo ""
                echo "Read these files (LEVEL 3 - Module Context):"
                echo "14. /Users/len/Apex_Next/Projects/Consulting/Clients/${client_name}_Fitzpatrick/📝 ${client_name}_Tasks_2025.md"
                echo "15. /Users/len/Apex_Next/Projects/Consulting/Clients/${client_name}_Fitzpatrick/👤 ${client_name}_Profile.md"
            fi
            ;;
        dsnnw|game-dsnnw)
            echo ""
            echo "Read these files (LEVEL 2 - Project Context):"
            echo "11. /Users/len/Apex_Next/Projects/Games/Deep_Sea_NN_Wars/Context/DSNNW_Overview.md"
            echo "12. /Users/len/Apex_Next/Projects/Games/Deep_Sea_NN_Wars/Tasks.md"
            
            # Level 3: Module context (specific game module)
            if [ -n "$module" ]; then
                echo ""
                echo "Read these files (LEVEL 3 - Module Context):"
                echo "13. /Users/len/Apex_Next/Projects/Games/Deep_Sea_NN_Wars/Modules/${module^}_System/${module}_tasks.md"
            fi
            ;;
    esac
    
    cat << EOF

Please confirm (context health check):
- My name: [Len]
- Language: [British English]
- Date format: [DD/MM/YYYY]
- Current time & date: [${current_time} Slovakia time, ${current_date}]
- Icons to use: [✅ 🔨 📋 ⚠️ 💡 🎯 🔄]
- Current focus: [${focus}]
- Module (if any): [${module}]
- Context level loaded: [Level 1 + Level 2 + Level 3 if module]
- What we accomplished last session: [brief summary]
- What we're working on today: [current task]

If any of the above is incorrect or missing, STOP and reload context files.

Ready to continue.
EOF
    echo ""
    echo "=== END COPY BLOCK ==="
    echo ""
}
```

---

## 📊 Context Files to Create

### **Immediate (System Context):**

1. **System/Context/Apex_Overview.md**
   - What is Apex?
   - Core principles
   - Key components
   - Structure overview

2. **System/Context/AI_Instructions.md**
   - How to work with Apex
   - Session types
   - File management
   - Context management
   - Task management

3. **System/Context/Session_Protocol.md**
   - Session start protocol
   - Session end protocol
   - Confirmation checklist

### **Soon After (Project Context):**

4. **Projects/Consulting/Context/Consulting_Overview.md**
   - What is Consulting?
   - Structure
   - Current status
   - Dependencies
   - Key files

5. **Projects/Games/Deep_Sea_NN_Wars/Context/DSNNW_Overview.md**
   - What is DSNNW?
   - Game concept
   - Current status
   - Key files

6. **Projects/Writing/Context/Writing_Overview.md**
   - What is Writing project?
   - Sub-projects (Articles, Books, Social Media)
   - Current status

---

## 🎯 Benefits of This System

### **For AI:**
✅ Clear understanding of what to load  
✅ Minimal context (only what's needed)  
✅ Focused work (not overwhelmed)  
✅ Consistent protocol across sessions  
✅ Easy to understand role and scope

### **For Len:**
✅ Quick session start (one command)  
✅ Appropriate context loaded automatically  
✅ Can work at different levels (system/project/module)  
✅ Clear separation of concerns  
✅ Easy to add new projects/modules

### **For System:**
✅ Modular (projects can be added/removed)  
✅ Portable (context files travel with projects)  
✅ Scalable (works for 1 project or 100)  
✅ Maintainable (clear structure)  
✅ Evolvable (can refine over time)

---

## 🔄 Migration from Old Apex

### **What to Migrate:**

**From Old Apex Documentation:**
- System guides → System/Documentation/Guides/
- Architecture decisions → System/Documentation/Reference/
- Planning documents → System/Documentation/Strategy/
- Historical context → Users/Len/Session_History/Archive/

**From Old Apex Session:**
- Session initializer concept → System/Context/ files
- Project selection mechanism → .zshrc ss() function
- File access protocol → Simplified (git provides safety)
- Task tracking → Maintained and improved

### **What to Evolve:**

**JSON → Markdown:**
- More readable, editable in Obsidian
- Better for AI (natural language)
- Easier to maintain

**Read-only protocol → Trust + Git:**
- AI has file access in IDE
- Git provides safety net
- Focus on "what to load" not "how to access"

**Monolithic context → Layered loading:**
- Load only what's needed
- Reduce context overload
- Enable longer sessions

---

## ✅ Implementation Plan

### **Phase 1: Create System Context (This Session)**
1. Create System/Context/ directory
2. Create Apex_Overview.md
3. Create AI_Instructions.md
4. Create Session_Protocol.md
5. Test with next session start

### **Phase 2: Create Project Context (Next Session)**
6. Create Projects/Consulting/Context/
7. Create Consulting_Overview.md
8. Test with consulting session

### **Phase 3: Update .zshrc (After Testing)**
9. Update ss() function with layered loading
10. Test all focus modes
11. Document usage

### **Phase 4: Migrate Old Apex Docs (Ongoing)**
12. Review old Apex Documentation/
13. Migrate useful content
14. Organize in new structure
15. Archive old Apex

---

**Status:** Design complete, ready to implement  
**Next:** Create System/Context/ files and test  
**Impact:** Dramatically improves context management and session focus
