# 🏗️ Apex Overview

**Purpose:** Essential understanding of what Apex is and how it works  
**Audience:** AI at session start (Level 1 context)  
**Updated:** 14/10/2025

---

## 🎯 What is Apex?

Apex_Next is Len's personal productivity system that manages all projects and work.

**Core Function:**
- Manages projects (Consulting, Games, Writing, Website, Home, Finance)
- Uses Obsidian for visualization, navigation, and Bases
- Leverages AI (Claude/Cascade in Windsurf IDE) for assistance
- Maintains separation between system, user, and projects
- Emphasizes modularity, portability, and best practices

---

## 🏗️ Architecture Principles

### **1. Separation of Concerns**
```
System/     → Apex core (portable, reusable)
Users/      → User-specific data (voice, preferences, history)
Projects/   → Len's work (modular, can be added/removed)
```

### **2. Modularity**
- Projects can be added or removed without breaking Apex
- No cross-project dependencies (projects rely on Apex, not each other)
- Each project is self-contained

### **3. Portability**
- Apex system can be copied to another computer
- New user (e.g., wife Jana) can have her own Users/Jana/ folder
- System features work regardless of which projects exist

### **4. Pragmatism Over Perfection**
- Use best practices where practical
- Industry standards where they make sense
- Custom solutions when needed
- Nothing is perfect, everything is iterative

---

## 🔧 Key Components

### **Obsidian**
- Primary interface for navigation and visualization
- Bases plugin for aggregating data (clients, invoices, tasks)
- Dataview for queries and analytics
- Links and backlinks for connectivity
- Dashboard per project for quick access

### **Python Scripts**
- Automation (invoice generation, data extraction)
- Located in project folders (e.g., Projects/Consulting/scripts/)
- Follow Python conventions (snake_case.py)

### **Git**
- Version control for all changes
- Frequent commits with clear messages
- Safety net (can revert if needed)
- Tracks evolution of system

### **Markdown**
- Primary format for human-readable files
- YAML frontmatter for metadata (best of both worlds)
- Works seamlessly in Obsidian
- Easy to read, edit, and version control

### **AI (Claude/Cascade)**
- Assists with development and daily work
- Has file access in Windsurf IDE
- Updates files immediately (not just planning)
- Creates session summaries for context preservation

---

## 📁 Directory Structure

```
/Users/len/Apex_Next/
│
├── System/              # Apex core (portable)
│   ├── Context/         # AI context files (what is Apex, how to work)
│   ├── Documentation/   # Guides, reference, strategy
│   ├── Tasks/           # System-level tasks
│   ├── Templates/       # Reusable templates
│   └── Prompts/         # AI prompts
│
├── Users/               # User-specific data
│   └── Len/
│       ├── Voice/       # Voice profile, thinking patterns
│       ├── Session_History/Development/  # Apex development sessions
│       ├── Len_Quick_Context.md
│       └── Len_Preferences.md
│
├── Projects/            # Len's work (modular)
│   ├── Consulting/      # Paid client work
│   │   ├── Context/     # Project overview
│   │   ├── Tasks.md     # Consulting system tasks
│   │   ├── Consulting_Dashboard.md
│   │   ├── scripts/     # Invoice generation, automation
│   │   ├── templates/   # Email templates
│   │   └── Clients/     # Individual client folders
│   │
│   ├── Games/
│   │   └── Deep_Sea_NN_Wars/
│   │       ├── Context/
│   │       ├── Tasks.md
│   │       └── Modules/
│   │
│   ├── Writing/
│   │   ├── Context/
│   │   ├── Tasks.md
│   │   ├── Articles/
│   │   ├── Books/
│   │   └── Social_Media/
│   │
│   └── Website/
│       ├── Context/
│       └── Tasks.md
│
├── Quick_Context.md     # System-wide quick reference
├── PROJECT_STATUS.md    # Overall progress
├── DECISIONS.md         # Key architectural decisions
└── Session_Summary_Latest.md  # Latest session summary
```

---

## 🔄 How Apex Works

### **For Len (Daily Use):**
1. Open Obsidian
2. Navigate via Dashboards and links
3. Work on projects (tasks, writing, client work)
4. AI assists when needed
5. Everything tracked in markdown files

### **For AI (Session Work):**
1. Load context files (3-level loading)
2. Understand what Apex is (this file)
3. Follow AI instructions (AI_Instructions.md)
4. Work on specific focus (system/project/module)
5. Update files immediately
6. Create session summary at end

### **For System (Evolution):**
1. Git tracks all changes
2. Session summaries preserve context
3. Documentation captures decisions
4. Structure supports growth
5. Modularity enables experimentation

---

## 🎯 Current Status

### **System Foundation:** 95% complete
- ✅ Directory structure established
- ✅ Session management system working
- ✅ Context management system designed
- ✅ Documentation comprehensive
- ⏳ Obsidian Bases setup pending
- ⏳ Automation plugins pending

### **Consulting Project:** 30% complete
- ✅ Bronwyn workflow complete (invoice-ready)
- ✅ Dashboard refined
- ✅ Invoice generation working
- ⏳ Other clients pending
- ⏳ Email automation pending
- ⏳ Calendar integration pending

### **Other Projects:** Planning stage
- Games (DSNNW, FPP) - design phase
- Writing - structure established
- Website - planning
- Home & Finance - pending

---

## 🔗 Related Files

**For deeper understanding:**
- [[AI_Instructions]] - How AI should work with Apex
- [[Session_Protocol]] - Session start/end procedures
- [[APEX_STRUCTURE_GUIDE]] - Complete architecture
- [[CONTEXT_MANAGEMENT_SYSTEM]] - How context loading works
- [[DECISIONS]] - Key architectural decisions

**For user context:**
- [[Users/Len/Voice/voice_profile]] - Len's communication preferences
- [[Users/Len/Voice/how_len_thinks]] - Len's thinking patterns
- [[Users/Len/Len_Quick_Context]] - Essential info about Len

**For project work:**
- [[Projects/Consulting/Context/Consulting_Overview]] - Consulting project
- [[Projects/Games/Deep_Sea_NN_Wars/Context/DSNNW_Overview]] - DSNNW game
- [[PROJECT_STATUS]] - Overall progress across all projects

---

## 💡 Key Insights

### **What Makes Apex Different:**
- **Not a rigid framework** - adapts to needs
- **Not just for Len** - designed for portability
- **Not perfect** - iterative and evolving
- **Not AI-dependent** - works without AI (AI enhances)

### **What Makes Apex Work:**
- **Separation of concerns** - system/user/projects clear
- **Modularity** - projects independent
- **Documentation** - context preserved
- **Git** - changes tracked
- **Obsidian** - visualization and navigation
- **AI** - acceleration and assistance

### **What Apex Enables:**
- **Focused work** - appropriate context loaded
- **Long-term memory** - session summaries persist
- **Systematic approach** - not ad-hoc
- **Scalability** - works for 1 project or 100
- **Portability** - can run on different computers

---

**This file provides AI with essential understanding of Apex at session start.**
