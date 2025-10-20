# Session Context: Documentation Audit & Consolidation

**Purpose:** Dedicated session to organize all Apex documentation  
**Priority:** HIGH - Foundation for Intelligence System  
**Estimated Time:** 6-9 hours (full session)  
**Prerequisites:** Read this file + Documentation_Audit_Session_Plan.md

---

## Why This Session Is Critical

**The Problem:**
- Documentation has grown organically over past month
- Multiple documents with overlapping goals
- No master index showing what exists
- AI creates duplicates without knowing alternatives exist
- Tasks scattered across multiple files
- Can't build Intelligence System without this foundation

**Quote from Len:**
> "We have lots of individual documents describing parts and with overlap where one document tries to dictate the be all and end-all without knowing the big picture."

---

## Session Objectives

### Primary Goals
1. Create DOCUMENTATION_MAP.md (master index of all docs)
2. Categorize all documentation by type and purpose
3. Consolidate scattered tasks into unified system
4. Eliminate duplication and conflicts
5. Implement pre-commit hook enforcement (Check 14)

### Success Criteria
- ✅ Complete inventory of all documentation
- ✅ Master map showing what exists and why
- ✅ Clear document types with templates
- ✅ Consolidated task system (Active/Planned/Completed)
- ✅ No duplication or overlap
- ✅ Enforceable protocol via pre-commit hook
- ✅ Clear separation: Apex dev vs Consulting vs Shared

---

## The Five-Part Agenda

### Part 1: Audit (1-2 hours)
**Goal:** Inventory everything

**Tasks:**
1. List ALL documentation files
2. Read each one (or enough to understand purpose)
3. Categorize by type and purpose
4. Identify overlaps and conflicts
5. Note partial completions
6. Document current session management approaches

**Output:** Complete inventory with categorization

---

### Part 2: Map Creation (1 hour)
**Goal:** Create master index

**Tasks:**
1. Create `DOCUMENTATION_MAP.md`
2. Categorize all documents by type
3. Note relationships between docs
4. Mark status of each (complete/in-progress/obsolete)
5. Identify gaps in documentation

**Output:** `DOCUMENTATION_MAP.md` - single source of truth

---

### Part 3: Consolidation (2-3 hours)
**Goal:** Eliminate duplication and confusion

**Tasks:**
1. Merge overlapping documents
2. Split mixed-purpose documents
3. Archive obsolete documents
4. Update cross-references
5. Create missing links
6. Clarify document purposes

**Output:** Clean, organized documentation structure

---

### Part 4: Task Consolidation (1-2 hours)
**Goal:** Single task management system

**Tasks:**
1. Extract all tasks from all documents
2. Categorize by area (Apex/Consulting/Intelligence System)
3. Note dependencies between tasks
4. Create unified task structure (Active/Planned/Completed)
5. Archive completed tasks with context

**Output:** Clear task system with no duplication

---

### Part 5: Protocol Creation (1 hour)
**Goal:** Prevent future fragmentation

**Tasks:**
1. Document the workflow (consult map before creating)
2. Define document types clearly with templates
3. Add Check 14 to pre-commit hook
4. Test the system
5. Update `AI_Instructions.md` with new protocol

**Output:** Enforceable documentation protocol

---

## Document Types to Define

### 1. Vision
- What we want to achieve (long-term goals)
- Example: Intelligence_System_Development.md

### 2. Architecture
- How it works (system design)
- Example: Script_vs_AI_Architecture.md

### 3. Instructions (AI-Facing)
- How to do it (procedures for AI)
- Example: AI_Instructions.md, Session_Protocol.md

### 4. Guides (User-Facing)
- How to use it (tutorials for users)
- Example: Git_Buttons_Setup.md

### 5. Status
- Where we are (current state)
- Example: PROJECT_STATUS.md

### 6. Tasks
- What needs doing (actionable items)
- Example: NEXT_ACTION.md

### 7. Decisions
- What we chose and why (rationale)
- Example: DECISIONS.md

### 8. Lessons
- What we learned (patterns, failures)
- Example: Lessons_Learned.md, LIMITATIONS_AND_NOTES.md

---

## Files to Review

### System Documentation
- System/Documentation/*.md (all files)
- System/Context/*.md (AI instructions)
- System/Tasks/*.md (task files)
- System/LIMITATIONS_AND_NOTES.md
- System/CRITICAL_AUDIT_FINDINGS.md
- System/CONSOLIDATED_ACTION_PLAN.md
- System/APEX_SYSTEM_AUDIT.md
- System/AUTOMATED_TASKS_COMPLETE.md

### Root Level
- PROJECT_STATUS.md
- DECISIONS.md
- Quick_Context.md
- Session_Summary_Latest.md
- ACTION_LOG.md
- README.md

### User Documentation
- Users/Len/Len_Quick_Context.md
- Users/Len/Len_Preferences.md
- Users/Len/Voice/*.md

### Session Management
- System/Scripts/prompts/start_*.sh
- System/Scripts/prompts/end_session.sh
- System/Scripts/prompts/prepare_next_session_*.sh

---

## Pre-Commit Hook Enhancement

**Current state:** Comprehensive pre-commit hook with 13 checks

**Need to add:** Check 14 - Documentation Map Enforcement

**Location:** Add after CHECK 13, before FINAL RESULT in `.git/hooks/pre-commit`

**Code to add:**
```bash
# ============================================
# CHECK 14: Documentation Map Enforcement
# ============================================
echo "📚 Checking documentation map..."

# Check if new documentation file is being added
NEW_DOCS=$(git diff --cached --name-only --diff-filter=A | grep "^System/Documentation/.*\.md$")

if [ -n "$NEW_DOCS" ]; then
    echo ""
    echo "⚠️  New documentation file(s) detected:"
    for doc in $NEW_DOCS; do
        echo "   - $doc"
    done
    
    # Check if DOCUMENTATION_MAP.md is also being updated
    MAP_UPDATED=$(git diff --cached --name-only | grep "DOCUMENTATION_MAP.md")
    
    if [ -z "$MAP_UPDATED" ]; then
        echo ""
        echo "❌ ERROR: New documentation added without updating DOCUMENTATION_MAP.md"
        echo ""
        echo "Protocol:"
        echo "1. Read System/Documentation/DOCUMENTATION_MAP.md"
        echo "2. Check if similar document exists"
        echo "3. If creating new doc, update the map"
        echo "4. Commit both together"
        echo ""
        echo "This ensures we don't duplicate work or create conflicting docs."
        echo ""
        echo "Commit rejected."
        ERRORS=1
    else
        echo "   ✅ DOCUMENTATION_MAP.md updated - proceeding"
    fi
fi

echo ""
```

---

## Session Management Context

**Two session types identified:**

### 1. Consulting Sessions
**Script:** `start_consulting_session.sh`
- Focus: Client work
- Loads: AI_Instructions, Session_Protocol, Len context, voice
- Git log (last 5 commits)
- COMMIT_CONTEXT.md (last 3 entries)
- On-demand: Apex_Overview, DECISIONS

### 2. Apex Development Sessions
**Script:** `start_apex_session.sh`
- Focus: System setup and organization
- Mode: "Yes, but" (technical pushback)
- Loads: AI_Instructions, Session_Protocol, Len context
- Git log (last 5 commits)
- COMMIT_CONTEXT.md (last 3 entries)
- On-demand: Apex_Overview, DECISIONS, DOCUMENTATION_STRATEGY

**The Challenge:**
> "Because apex is being designed and used at the same time that its next to impossible to only work on a single project like consulting without both discussing and working on Apex itself because the functionality must work not only for consulting but more broadly for other projects - and other users."

**This needs documentation showing:**
- Which docs are Apex-specific (system development)
- Which docs are Consulting-specific (client work)
- Which docs are shared (both need them)
- How they relate and depend on each other

---

## Expected Outcomes

### After This Session

**We will have:**
1. ✅ Complete inventory of all documentation
2. ✅ Master map showing what exists and why
3. ✅ Clear document types with templates
4. ✅ Consolidated task system
5. ✅ No duplication or overlap
6. ✅ Enforceable protocol (pre-commit hook)
7. ✅ Clear separation: Apex dev vs Consulting vs Shared

**AI will:**
1. ✅ Always consult map before creating docs
2. ✅ Know what solutions already exist
3. ✅ Compare multiple approaches when they exist
4. ✅ Update map when creating new docs (enforced)
5. ✅ Never duplicate existing work

**You will:**
1. ✅ Have clear view of all documentation
2. ✅ Know where to find information
3. ✅ See relationships between documents
4. ✅ Track progress clearly
5. ✅ Avoid working at cross-purposes

---

## How to Start This Session

### 1. Use Apex Development Session Script
```bash
./System/Scripts/prompts/start_apex_session.sh
```

### 2. Paste This Into Chat
```
I'm starting the Documentation Audit & Consolidation session.

Please read:
1. System/Context/Session_Context_Documentation_Audit.md (this file)
2. System/Documentation/Documentation_Audit_Session_Plan.md (detailed plan)

Then confirm you understand the objectives and are ready to begin Part 1: Audit.
```

### 3. Follow the Five-Part Agenda
- Part 1: Audit (1-2 hours)
- Part 2: Map Creation (1 hour)
- Part 3: Consolidation (2-3 hours)
- Part 4: Task Consolidation (1-2 hours)
- Part 5: Protocol Creation (1 hour)

---

## Key Insights to Preserve

### From Session 2025-10-20

**Testing Strategy:**
- Revert and retest, don't fix incrementally
- Rewrite from scratch when stuck
- Verify before destructive operations

**Intelligence System:**
- Three layers: System + User + Project
- User "skinning" = cognitive interface adaptation
- Context bundles solve "Groundhog Day" problem
- Platform-agnostic, better than Claude Skills

**Documentation Problem:**
- Multiple solutions exist but AI doesn't know
- Tasks scattered everywhere
- No master index
- Can't build Intelligence System without this

---

## Related Documents

**Read before starting:**
- `System/Documentation/Documentation_Audit_Session_Plan.md` - Detailed plan
- `System/Documentation/Intelligence_System_Analysis.md` - Why this matters
- `System/Documentation/Lessons_Learned.md` - Patterns to apply

**Reference during session:**
- `System/LIMITATIONS_AND_NOTES.md` - Known issues
- `System/Context/AI_Instructions.md` - How to work
- `Users/Len/Len_Preferences.md` - Work style

---

## Success Metrics

**Session complete when:**
1. All documentation inventoried and categorized
2. DOCUMENTATION_MAP.md created and comprehensive
3. Overlapping docs merged or clearly differentiated
4. Tasks consolidated into single system
5. Pre-commit hook Check 14 implemented and tested
6. AI_Instructions.md updated with new protocol
7. Templates created for each document type
8. Apex vs Consulting vs Shared clearly marked

**Then we can:**
- Build context bundles with confidence
- Load correct context for each session type
- Avoid duplication and conflicts
- Track progress clearly
- Enable the Intelligence System properly

---

## Important Notes

**This is NOT a coding session** - It's documentation organization

**Focus on:**
- Reading and understanding existing docs
- Categorizing and organizing
- Creating clear structure
- Eliminating confusion

**Don't:**
- Start new features
- Write new code
- Mix with other work
- Rush through it

**Take time to:**
- Read thoroughly
- Think about relationships
- Make good decisions
- Build solid foundation

---

**This is the foundation the Intelligence System needs to work properly.**

**Dedicate full session to this. No distractions. Build it right.** 🎯
