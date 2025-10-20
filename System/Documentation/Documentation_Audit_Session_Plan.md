# Documentation Audit & Consolidation - Session Plan

**Created:** 2025-10-20  
**Purpose:** Plan for dedicated session to organize all documentation  
**Priority:** HIGH - Foundation for Intelligence System  
**Estimated Time:** 6-9 hours (full session)

---

## Background

### The Problem

**Documentation Fragmentation:**
- Multiple documents with overlapping goals
- No master index showing what exists
- Documents created in isolation without awareness of alternatives
- Mix of user-facing, AI-facing, instructional, prescriptive content
- Tasks scattered across multiple files
- Partial completion everywhere, no clear "source of truth"

**The LLM Challenge:**
- Each session starts fresh (no memory)
- AI solves problems in isolation
- Might create Solution B when Solution A already exists
- Can't compare approaches without knowing both exist
- Recreates what already exists

**Result:** Cross-purposes, duplication, confusion, inefficiency

### Why This Matters

**Quote from session:**
> "Multiple solutions can actually be helpful - but only when the LLM is aware of both approaches and can independently assess the merits of each."

**The Intelligence System depends on this:**
- Can't bundle context if we don't know what exists
- Can't load relevant docs if we can't find them
- Can't avoid duplication if we don't track it
- Can't learn from past solutions if we don't document them

---

## The Solution

### 1. Create Master Documentation Map

**File:** `System/Documentation/DOCUMENTATION_MAP.md`

**Purpose:**
- Single source of truth for "what documentation exists"
- Categorized by purpose, audience, status
- Shows relationships between documents
- Indicates completion status
- **AI must consult BEFORE creating new docs**

**Enforcement:** Pre-commit hook (like Sentinel)
- Can't commit new doc without updating map
- No reliance on AI memory
- Automatic enforcement

### 2. Define Clear Document Types

**Categories:**
- **Vision** - What we want to achieve (long-term goals)
- **Architecture** - How it works (system design)
- **Instructions** - How to do it (AI-facing procedures)
- **Guides** - How to use it (user-facing tutorials)
- **Status** - Where we are (current state)
- **Tasks** - What needs doing (actionable items)
- **Decisions** - What we chose and why (rationale)
- **Lessons** - What we learned (patterns, failures)

### 3. Consolidate Tasks

**Current problem:**
- Tasks in CONSOLIDATED_ACTION_PLAN.md
- Tasks in CRITICAL_AUDIT_FINDINGS.md
- Tasks in session summaries
- Tasks in project-specific docs
- Some checked, some not, no clear ownership

**Proposed structure:**
```
System/Tasks/
├── Active/          (currently working on)
├── Planned/         (decided but not started)
└── Completed/       (done, archived)
```

### 4. Document Multiple Solutions

**When multiple approaches exist:**
```markdown
# Decision: [Problem Name]

## Problem
[Description]

## Approach A: [Name]
- How it works
- Status: [FAILED/SUCCESS/IN PROGRESS]
- Why it failed/succeeded
- Documented in: [file]

## Approach B: [Name]
- How it works
- Status: [FAILED/SUCCESS/IN PROGRESS]
- Why it failed/succeeded
- Documented in: [file]

## Decision
Use Approach [X]
Rationale: [Why]
Date: [YYYY-MM-DD]
```

---

## Session Agenda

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
3. Create pre-commit hook to enforce map updates
4. Test the system
5. Update `AI_Instructions.md` with new protocol

**Output:** Enforceable documentation protocol

---

## Key Insights to Document

### Session Management Approaches

**Current state (from scripts):**

**1. Consulting Sessions** (`start_consulting_session.sh`)
- Minimal context loading
- Focus: Client work
- Loads: AI_Instructions, Session_Protocol, Len context, voice
- Git log (last 5 commits) for recent context
- COMMIT_CONTEXT.md (last 3 entries)
- On-demand: Apex_Overview, DECISIONS

**2. Apex Development Sessions** (`start_apex_session.sh`)
- Minimal context loading
- Focus: System setup and organization
- Mode: "Yes, but" (technical pushback)
- Loads: AI_Instructions, Session_Protocol, Len context
- Git log (last 5 commits)
- COMMIT_CONTEXT.md (last 3 entries)
- On-demand: Apex_Overview, DECISIONS, DOCUMENTATION_STRATEGY

**Key difference:**
- Consulting: Lighter context (voice profile included)
- Apex Dev: Technical mode, documentation strategy

**The challenge:**
> "What has been hard for me to understand is the fact that because apex is being designed and used at the same time that its next to impossible to only work on a single project like consulting without both discussing and working on Apex itself because the functionality must work not only for consulting but more broadly for other projects - and other users."

**This needs to be documented in the map:**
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

## Pre-Commit Hook Implementation

**Current state:** Comprehensive pre-commit hook already exists at `.git/hooks/pre-commit`

**Existing checks (13 total):**
1. YAML frontmatter on documentation
2. Task files have YAML frontmatter
3. Naming conventions
4. File locations
5. Session handoff files
6. Duplicate filenames
7. Empty files
8. Script permissions
9. Broken internal links
10. Large files
11. Commit statistics
12. Python comprehensive validator
13. Sentinel (naming conventions, dashboard separators)

**Need to ADD Check 14: Documentation Map Enforcement**

**Add this section to existing pre-commit hook (after CHECK 13, before FINAL RESULT):**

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

**Benefits:**
- Integrates with existing validation system
- Forces consultation of map
- No reliance on AI memory
- Automatic enforcement
- Clear error messages
- Prevents duplication at commit time
- Consistent with existing check format

---

## Files to Review During Audit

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

## Success Criteria

**Session is complete when:**
1. ✅ All documentation inventoried and categorized
2. ✅ DOCUMENTATION_MAP.md created and comprehensive
3. ✅ Overlapping docs merged or clearly differentiated
4. ✅ Tasks consolidated into single system
5. ✅ Pre-commit hook implemented and tested
6. ✅ AI_Instructions.md updated with new protocol
7. ✅ Templates created for each document type
8. ✅ Apex vs Consulting vs Shared clearly marked

**We can then:**
- Build context bundles with confidence
- Load correct context for each session type
- Avoid duplication and conflicts
- Track progress clearly
- Enable the Intelligence System properly

---

## Notes for Next Session

**This session (2025-10-20) covered:**
- Bronwyn Dashboard work (Move Tasks fixed!)
- Git strategy and buttons
- Lessons Learned document created
- Intelligence System analysis
- Identified documentation fragmentation problem

**Next session should:**
- Start fresh with this plan
- Dedicate full time to documentation audit
- Not mix with other work
- Focus on creating foundation for Intelligence System

**Key insight to preserve:**
> "Because apex is being designed and used at the same time that its next to impossible to only work on a single project like consulting without both discussing and working on Apex itself"

This is why we need clear documentation showing:
- What's Apex infrastructure
- What's Consulting workflow
- What's shared between them
- How they depend on each other

---

## Preparation for Next Session

**Before starting:**
1. Read this plan
2. Review current session management scripts
3. Understand the two session types (Apex dev vs Consulting)
4. Be ready for long session (6-9 hours)
5. Have clear mind and focus

**Session start command:**
```bash
./System/Scripts/prompts/start_apex_session.sh
```

Then paste this plan and begin the audit.

---

**This is the foundation the Intelligence System needs to work properly.**

**Let's build it right.** 🎯
