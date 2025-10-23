---
doc_type: master-orchestration
created: 2025-10-23
status: active
priority: critical
topics: [apex-system, session-management, context-loading, master-index]
audience: ai
---

# APEX MASTER ORCHESTRATION

**Created:** 23 October 2025  
**Purpose:** Central starting point for all Apex work - always up to date  
**Audience:** AI assistants starting new sessions  
**Status:** Living document - updated as system evolves

---

## 🎯 What Is This Document?

**This is the MASTER INDEX for Apex Next.**

- **Entry point** for new AI sessions
- **Orchestration guide** for complex work
- **Current state** of the system
- **Navigation map** to all documentation
- **Loading protocol** for context

**Always load this first, then follow the links based on your task.**

---

## 📋 Quick Start: What To Load

### **Every Session (Mandatory):**
1. **This document** (APEX_MASTER_ORCHESTRATION.md)
2. **NEXT_ACTION.md** - What to do next
3. **Last 5 git commits** - Recent work context
4. **COMMIT_CONTEXT.md** (last 3 entries) - Detailed recent work

### **Then Based on Task:**
- **Apex Development** → Load Apex Context Bundle
- **Consulting Work** → Load Consulting Context Bundle
- **Intelligence System** → Load Intelligence Context Bundle
- **Documentation Audit** → Load Documentation Context Bundle

**See "Context Bundles" section below for details.**

---

## 🗺️ System Architecture Overview

### **What Is Apex Next?**
Apex Next is a personal knowledge and project management system built on:
- **Obsidian** (knowledge base, human interface)
- **Git** (version control, validation, history)
- **AI** (intelligent assistance, automation)
- **Scripts** (automation, validation, workflows)

### **Core Philosophy:**
- **CREATE → TEST → REFINE** (not plan endlessly)
- **System IS the documentation** (not separate)
- **Enforce with code, not memory** (scripts > AI memory)
- **Own your data** (no vendor lock-in)
- **Search before create** (prevent duplication)

### **File Structure:**
```
Apex_Next/
├── System/              # IS the system (scripts, validation, core)
├── Projects/            # ABOUT the system (documentation, research)
├── Users/               # User-specific (Len, Jana, etc.)
└── extracted_chats/     # Archived conversations (Windsurf, Continue)
```

---

## 📚 Critical Documents (Always Current)

### **1. Session Management**
- **NEXT_ACTION.md** - What to do next (updated every session)
  - Location: `/Users/len/Apex_Next/System/Tasks/Active/NEXT_ACTION.md`
  - Contains: Recent work, current priorities, next steps
  - **Load this EVERY session**

- **COMMIT_CONTEXT.md** - Recent work details (last 3 entries)
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/COMMIT_CONTEXT.md`
  - Contains: Detailed context for recent commits
  - **Load last 3 entries EVERY session**

### **2. AI Instructions**
- **AI_Instructions.md** - How to work with Len
  - Location: `/Users/len/Apex_Next/System/Context/AI_Instructions.md`
  - Contains: Working philosophy, file management, communication style
  - **Load for Apex development work**

- **Session_Protocol.md** - Session workflow
  - Location: `/Users/len/Apex_Next/System/Context/Session_Protocol.md`
  - Contains: How sessions work, what to do when
  - **Load for Apex development work**

### **3. User Context**
- **Len_Quick_Context.md** - Who Len is
  - Location: `/Users/len/Apex_Next/Users/Len/Len_Quick_Context.md`
  - Contains: Background, preferences, working style
  - **Load for all sessions**

- **voice_profile.md** - Len's communication style
  - Location: `/Users/len/Apex_Next/Users/Len/Voice/voice_profile.md`
  - Contains: How Len communicates, tone, style
  - **Load for consulting/writing work**

- **how_len_thinks.md** - Len's thinking patterns
  - Location: `/Users/len/Apex_Next/Users/Len/Voice/how_len_thinks.md`
  - Contains: Decision-making, problem-solving approach
  - **Load for consulting/writing work**

### **4. Research & Planning**
- **INTELLIGENCE_SYSTEM_RESEARCH_TOPICS.md** - Research agenda
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Research/INTELLIGENCE_SYSTEM_RESEARCH_TOPICS.md`
  - Contains: Token optimization, model selection, documentation architecture, MCP integration
  - **Load when working on Intelligence System**

- **CHAT_STORAGE_AND_MANAGEMENT.md** - Chat archival strategy
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Research/CHAT_STORAGE_AND_MANAGEMENT.md`
  - Contains: How Continue stores chats, extraction strategy, Chat Archive MCP design
  - **Load when working on chat extraction or MCP**

- **KNOWLEDGE_BASE_ARCHITECTURE.md** - Complete system vision
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Research/KNOWLEDGE_BASE_ARCHITECTURE.md`
  - Contains: All 7 puzzle pieces, search-first approach, crash recovery, complete architecture
  - **Load when working on Intelligence System or architecture**

### **5. Migration Context**
- **WINDSURF_TO_NEW_IDE_TRANSITION.md** - Why we're here
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/WINDSURF_TO_NEW_IDE_TRANSITION.md`
  - Contains: Migration from Windsurf, active work streams, system overview
  - **Load for first VS Code session or when context needed**

- **VS_CODE_SETUP_COMPLETE.md** - Setup milestone
  - Location: `/Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/VS_CODE_SETUP_COMPLETE.md`
  - Contains: What was accomplished in migration, extensions installed, ready state
  - **Reference for setup questions**

---

## 🎯 Context Bundles (Task-Specific Loading)

### **Bundle 1: Apex Development**
**When:** Working on Apex system itself (file organization, scripts, validation)

**Load:**
1. APEX_MASTER_ORCHESTRATION.md (this file)
2. NEXT_ACTION.md
3. AI_Instructions.md
4. Session_Protocol.md
5. Len_Quick_Context.md
6. Last 5 git commits
7. COMMIT_CONTEXT.md (last 3 entries)

**Optional (if needed):**
- Apex_Overview.md (system overview)
- DOCUMENTATION_STRATEGY.md (where files go)
- DECISIONS.md (past decisions)

---

### **Bundle 2: Consulting Work**
**When:** Working on client projects (Bronwyn, Tim, Elizabeth)

**Load:**
1. APEX_MASTER_ORCHESTRATION.md (this file)
2. NEXT_ACTION.md
3. AI_Instructions.md
4. Session_Protocol.md
5. Len_Quick_Context.md
6. voice_profile.md
7. how_len_thinks.md
8. Last 5 git commits
9. COMMIT_CONTEXT.md (last 3 entries)

**Plus Client-Specific:**
- For Bronwyn: `/Users/len/Apex_Next/Users/Len/Clients/Bronwyn/Dashboard.md`
- For Tim: (TBD)
- For Elizabeth: (TBD)

---

### **Bundle 3: Intelligence System**
**When:** Working on Intelligence System Phase 1 (validation, MCP, automation)

**Load:**
1. APEX_MASTER_ORCHESTRATION.md (this file)
2. NEXT_ACTION.md
3. INTELLIGENCE_SYSTEM_RESEARCH_TOPICS.md
4. KNOWLEDGE_BASE_ARCHITECTURE.md
5. CHAT_STORAGE_AND_MANAGEMENT.md
6. AI_Instructions.md
7. Last 5 git commits
8. COMMIT_CONTEXT.md (last 3 entries)

**Optional (if needed):**
- Pre-commit hook: `/Users/len/Apex_Next/.git/hooks/pre-commit`
- Validation script: `/Users/len/Apex_Next/System/Scripts/validate_apex.py`

---

### **Bundle 4: Documentation Audit**
**When:** Organizing, auditing, or restructuring documentation

**Load:**
1. APEX_MASTER_ORCHESTRATION.md (this file)
2. NEXT_ACTION.md
3. AI_Instructions.md
4. DOCUMENTATION_STRATEGY.md (if exists)
5. Last 5 git commits
6. COMMIT_CONTEXT.md (last 3 entries)

**Then:** Search for existing docs before creating new ones!

---

## 🔧 Key Scripts & Tools

### **Session Management:**
- `start_apex_session.sh` - Generate Apex session start prompt
  - Location: `/Users/len/Apex_Next/System/Scripts/prompts/start_apex_session.sh`
  - Usage: `./System/Scripts/prompts/start_apex_session.sh`

- `start_consulting_session.sh` - Generate consulting session start prompt
  - Location: `/Users/len/Apex_Next/System/Scripts/prompts/start_consulting_session.sh`
  - Usage: `./System/Scripts/prompts/start_consulting_session.sh`

- `end_session.sh` - Generate session end prompt
  - Location: `/Users/len/Apex_Next/System/Scripts/prompts/end_session.sh`
  - Usage: `./System/Scripts/prompts/end_session.sh`

### **Git & Validation:**
- `pre-commit` hook - 14 validation checks
  - Location: `/Users/len/Apex_Next/.git/hooks/pre-commit`
  - Runs automatically on commit
  - Checks: YAML, naming, locations, duplicates, etc.

- `validate_apex.py` - Python validation
  - Location: `/Users/len/Apex_Next/System/Scripts/validate_apex.py`
  - Usage: `python3 System/Scripts/validate_apex.py`

- `add_nuance.sh` - Add context to commits
  - Location: `/Users/len/Apex_Next/System/Scripts/git/add_nuance.sh`
  - Usage: `./System/Scripts/git/add_nuance.sh`

### **Consulting Automation:**
- `generate_invoice_bronwyn.sh` - Generate Bronwyn invoices
  - Location: `/Users/len/Apex_Next/System/Scripts/generate_invoice_bronwyn.sh`
  - Status: In development (debugging unbilled sessions)

- `button_workflow.sh` - Obsidian button automation
  - Location: `/Users/len/Apex_Next/System/Scripts/button_workflow.sh`
  - Status: Operational

---

## 📊 Current State (Updated: 2025-10-23)

### **Recent Accomplishments:**
- ✅ Migrated from Windsurf to VS Code + Continue
- ✅ Extracted all 18 Windsurf chats (~7MB)
- ✅ Set up direct Anthropic API connection
- ✅ Installed essential VS Code extensions
- ✅ Documented Intelligence System research agenda
- ✅ Designed Knowledge Base Architecture
- ✅ Documented chat storage strategy

### **Active Work Streams:**
1. **System File Audit** - Organize and clean up documentation
2. **Intelligence System Phase 1** - Build master index, Chat Archive MCP
3. **Consulting Work** - Debug Bronwyn invoice generation
4. **Documentation System** - Prevent fragmentation, enforce search-first
5. **Chat Archive Processing** - Extract Continue chats, integrate with Obsidian

### **Current Priorities:**
1. Build master documentation index
2. Set up Git MCP for search-first approach
3. Create chat extraction automation
4. Design session continuity protocol
5. Implement crash recovery system

---

## 🚨 Critical Principles (ALWAYS FOLLOW)

### **1. Search Before Create**
- Always check if something exists before creating new
- Use master index (when built)
- Search git history
- Search existing docs
- **Never duplicate!**

### **2. Minimal Context, Maximum Reference**
- Load only what's needed for current task
- Know that more exists
- Search when you need more
- Don't load everything blindly

### **3. Enforce with Code, Not Memory**
- Don't rely on AI memory
- Use git hooks for hard enforcement
- Use MCP for runtime validation
- Use scripts for automation

### **4. Document As You Go**
- Update NEXT_ACTION.md every session
- Add nuance to COMMIT_CONTEXT.md
- Keep this master orchestration current
- Evolve documentation, don't fragment

### **5. Own Your Data**
- Never vendor lock-in
- Local storage always
- Open formats (JSON, Markdown)
- Easy extraction and backup

---

## 🎯 How To Use This Document

### **Starting A New Session:**
1. **Load this document first** (APEX_MASTER_ORCHESTRATION.md)
2. **Load NEXT_ACTION.md** (what to do)
3. **Load last 5 git commits** (recent context)
4. **Load COMMIT_CONTEXT.md** (last 3 entries)
5. **Load task-specific bundle** (based on work type)
6. **Confirm understanding** and begin work

### **During A Session:**
- Reference this document for navigation
- Load additional context as needed
- Update NEXT_ACTION.md as work progresses
- Add nuance to COMMIT_CONTEXT.md for important work

### **Ending A Session:**
- Update NEXT_ACTION.md with current state
- Add entry to COMMIT_CONTEXT.md if significant work
- Update this document if structure changed
- Extract chat to Markdown (when automation built)

---

## 🔄 Session Continuity Protocol

### **If Session Crashes:**
1. **New session loads** this document
2. **Loads NEXT_ACTION.md** (current state)
3. **Loads last chat** (from Continue sessions or extracted)
4. **Loads related chats** (if project-specific)
5. **Continues exactly where left off**

### **For Deep Work Continuity:**
- Project context files (to be built)
- Link all related chats
- Document key decisions
- Track current state
- Enable seamless continuation

---

## 📝 Document Evolution

### **This Document Should:**
- ✅ Always be current
- ✅ Always be the entry point
- ✅ Link to all critical docs
- ✅ Define context bundles
- ✅ Guide AI behavior

### **Update This When:**
- New critical documents created
- File structure changes
- Context bundles evolve
- New work streams added
- Priorities shift

### **Version History:**
- **v1.0** (2025-10-23): Initial creation
  - Defined structure
  - Documented current state
  - Created context bundles
  - Established as master index

---

## 🚀 Next Steps (Intelligence System)

### **Phase 1: Foundation**
- [ ] Build master documentation index (structured)
- [ ] Create chat extraction automation
- [ ] Set up Git MCP
- [ ] Test search-first approach

### **Phase 2: Intelligence**
- [ ] Build Chat Archive MCP
- [ ] Implement search-first protocol
- [ ] Create project context files
- [ ] Test cross-session continuity

### **Phase 3: Enforcement**
- [ ] Enforce "search before create"
- [ ] Require related context loading
- [ ] Validate nuance capture
- [ ] Implement crash recovery

### **Phase 4: Optimization**
- [ ] Measure token usage
- [ ] Optimize context loading
- [ ] Refine search algorithms
- [ ] Improve continuity

---

## 📚 Related Documents

**Research & Planning:**
- INTELLIGENCE_SYSTEM_RESEARCH_TOPICS.md
- KNOWLEDGE_BASE_ARCHITECTURE.md
- CHAT_STORAGE_AND_MANAGEMENT.md

**Migration Context:**
- WINDSURF_TO_NEW_IDE_TRANSITION.md
- VS_CODE_SETUP_COMPLETE.md

**Session Management:**
- NEXT_ACTION.md (always current)
- COMMIT_CONTEXT.md (recent work)

**AI Instructions:**
- AI_Instructions.md
- Session_Protocol.md

**User Context:**
- Len_Quick_Context.md
- voice_profile.md
- how_len_thinks.md

---

**This is the master orchestration document for Apex Next.**

**Always start here. Always keep it current. Always follow the principles.**

**Updated:** 23 October 2025 06:55 - Initial creation

---
