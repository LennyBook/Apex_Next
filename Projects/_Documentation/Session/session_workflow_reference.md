---
doc_type: session
topics: [workflow, session-management, context-loading, handoff]
audience: both
status: complete
---

# Session Workflow - Complete Reference

**Created:** 16/10/2025  
**Purpose:** Define exactly what happens at session start, during work, and at session end  
**Status:** Master reference document

---

## Overview

This document defines the **complete workflow** for AI sessions, including:
- What to load at session start
- When and how to refresh context
- How to add nuance to commits
- How to end sessions properly
- Where all files are located

---

## File Locations (Current State)

### Session Management Files

**Location:** `/Users/len/Apex_Next/Projects/_Documentation/Session/`

- `COMMIT_CONTEXT.md` - Nuance layer for git commits (what/why/how)
- `NEXT_ACTION.md` - Handoff file (what to do next session)
- `DOCUMENTATION_STRATEGY.md` - Where docs go, what metadata to add
- `WINDSURF_RECOVERY_GUIDE.md` - How to recover from crashes
- `SESSION_WORKFLOW_COMPLETE.md` - This file (complete workflow)
- `APEX_DOCUMENTATION_MASTER.md` - Documentation migration tracking

### User Context Files

**Location:** `/Users/len/Apex_Next/Users/Len/`

- `Len_Quick_Context.md` - User preferences, work style
- `Voice/voice_profile.md` - Communication style
- `Voice/how_len_thinks.md` - Problem-solving approach

### Scripts

**Location:** `/Users/len/Apex_Next/System/Scripts/prompts/`

- `start_consulting_session.sh` - Session start prompt
- `milestone_commit.sh` - Document completed work
- `add_nuance.sh` - Add details to COMMIT_CONTEXT
- `end_session.sh` - Session end prompt
- `refresh_context.sh` - Context refresh (TO BE CREATED)

---

## Session Start (What to Load)

### Trigger

**User clicks button in Obsidian:** 🚀 Start Session  
(Located in: `Projects/Consulting/📊_Consulting_Dashboard.md`)

**Or runs manually:** `bash /Users/len/Apex_Next/System/Scripts/prompts/start_consulting_session.sh`

**Workflow:**
1. Click button in Obsidian
2. Script runs and copies prompt to clipboard
3. User pastes prompt into Windsurf chat
4. AI loads context and confirms understanding

### What AI Loads (In Order)

**1. User Context (4 files - FULL CONTENT):**
```
/Users/len/Apex_Next/Users/Len/Len_Quick_Context.md
/Users/len/Apex_Next/Users/Len/Voice/voice_profile.md
/Users/len/Apex_Next/Users/Len/Voice/how_len_thinks.md
/Users/len/Apex_Next/Projects/_Documentation/Session/NEXT_ACTION.md
```

**2. Recent Git History:**
```bash
cd /Users/len/Apex_Next
git log -5 --oneline
```

**3. Context Nuance (LAST 3 ENTRIES ONLY):**
```
/Users/len/Apex_Next/Projects/_Documentation/Session/COMMIT_CONTEXT.md
```
Read only the last 3 dated entries (e.g., "## 2025-10-15 20:37 - ...")

**4. Current Git Status:**
```bash
git status --short
```

### What AI Does NOT Load at Start

❌ DOCUMENTATION_STRATEGY.md (load on-demand or at refresh)
❌ All documentation (too much, load when needed)
❌ Project-specific docs (load when working in project)
❌ Full COMMIT_CONTEXT history (just last 3 entries)

### AI Confirms Understanding

AI states:
- What was last completed (from COMMIT_CONTEXT)
- What to do next (from NEXT_ACTION)
- Current status (from git status)
- Ready to work

---

## During Work (Context Refresh)

### When to Refresh

**Trigger refresh every:**
- ~30 messages (context drift likely)
- ~1 hour of work (long session)
- When switching projects (different context needed)
- When AI seems confused (lost context)
- **User manually triggers** (anytime)

### Trigger

**User clicks button in Obsidian:** 🔁 Refresh Context  
(Located in: `Projects/Consulting/📊_Consulting_Dashboard.md`)

**Workflow:**
1. Click button in Obsidian
2. Script copies prompt to clipboard
3. User pastes into Windsurf chat
4. AI reloads context and confirms understanding

### What AI Reloads

**1. Current Strategy (FULL CONTENT):**
```
/Users/len/Apex_Next/Projects/_Documentation/Session/DOCUMENTATION_STRATEGY.md
```
Why: Reminds AI where to create docs, what metadata to add

**2. Current Task (FULL CONTENT):**
```
/Users/len/Apex_Next/Projects/_Documentation/Session/NEXT_ACTION.md
```
Why: Reminds AI what we're working on

**3. Recent Work (LAST 3 COMMITS):**
```bash
git log -3 --oneline
```
Why: Context on what just happened

**4. Project-Specific Docs (IF WORKING IN PROJECT):**
Example for Consulting:
```
/Users/len/Apex_Next/Projects/Consulting/Tasks_File_Structure_Guide.md
```
Why: Project-specific conventions

### What AI Does NOT Reload

❌ User context files (already loaded at start)
❌ Full COMMIT_CONTEXT (just commits)
❌ All documentation (just strategy)
❌ Old git history (just last 3)

### AI Confirms Understanding

AI states:
- Where to create docs (decision matrix)
- What metadata to add (doc_type + topics)
- Current task (what we're working on)
- Project-specific rules (if applicable)
- Ready to continue

---

## Milestone (Document Work)

### When to Use

**Trigger milestone when:**
- Completed significant work (feature, fix, refactor)
- About to switch tasks (document before switching)
- Every 30-60 minutes (frequent documentation)
- Before ending session (document everything)

### Trigger

**User clicks button in Obsidian:** 📍 Milestone  
(Located in: `Projects/Consulting/📊_Consulting_Dashboard.md`)

**Workflow:**
1. Click button in Obsidian
2. Script copies prompt to clipboard (includes git status and recent commits)
3. User pastes into Windsurf chat
4. AI analyzes work and documents it

### What AI Does

**1. Analyze Recent Work:**
```bash
git status --short  # What changed
git log -3 --oneline  # Recent commits
git diff  # Actual changes (if needed)
```

**2. Update COMMIT_CONTEXT.md:**

Add new entry with:
- **What We Built** - Features, fixes, improvements
- **Why This Approach** - Problem → Solution
- **Key Decisions** - Choices made and rationale
- **What Worked** - Successful approaches
- **What Didn't Work** - Failed attempts (important!)
- **Nuance for Next Session** - Details that matter
- **Technical Details** - Code patterns, file locations
- **Next Session Needs** - What to do next

**3. Create Detailed Commit:**

Commit message format:
```
Brief summary (50 chars)

Detailed description:
- What changed
- Why it changed
- Impact/consequences

Technical details:
- Files modified
- Patterns used
- Dependencies

Next steps:
- What remains
- What to test
```

**4. Update NEXT_ACTION.md:**

Clear handoff:
- What we completed
- What to do next
- Files to check
- Context needed

**5. Ask User for Nuance:**

"Review my documentation and add any nuance I'm missing."

User provides:
- Technical details AI missed
- User preferences that influenced decisions
- Why certain approaches were rejected
- Important context for next session

AI adds nuance to appropriate section in COMMIT_CONTEXT.md

---

## Add Nuance (Enhance Documentation)

### When to Use

**Trigger add nuance when:**
- After milestone (AI asks for it)
- Retroactively (documenting past work)
- When you remember important details
- When correcting AI's understanding

### Trigger

**User clicks button in Obsidian:** 🔄 Add Nuance  
(Located in: `Projects/Consulting/📊_Consulting_Dashboard.md`)

**Workflow:**
1. Click button in Obsidian
2. Script copies prompt to clipboard
3. User pastes into Windsurf chat
4. User provides nuance details
5. AI adds to most recent COMMIT_CONTEXT entry

### What This Does

**Purpose:** Add details to COMMIT_CONTEXT.md that don't fit in git commits

**What to add:**
- **Technical details** - "We tested 3 column splits: 45/55, 42/58, 35/65"
- **User preferences** - "User rejected 20px font as 'way too small'"
- **Failed approaches** - "Tried sticky headers, too complex for Obsidian"
- **Important context** - "Bronwyn's email is longest, if it fits all others will"
- **Corrections** - "Actually it was X, not Y"
- **Next session needs** - "Must debug why only 1 session found"

**Where it goes:**
AI adds to most recent entry in COMMIT_CONTEXT.md under appropriate section:
- Technical Details
- Nuance for Next Session
- What Didn't Work
- Key Decisions

**Why this matters:**
- Git commits are brief (50 char summary)
- COMMIT_CONTEXT has room for nuance
- Next session needs this context
- Recovery from crashes needs this

---

## Session End (Wrap Up)

### When to Use

**Trigger session end when:**
- Finishing work for the day
- About to close chat
- Completed major milestone
- Need clean handoff

### Trigger

**User clicks button in Obsidian:** ✅ End Session  
(Located in: `Projects/Consulting/📊_Consulting_Dashboard.md`)

**Workflow:**
1. Click button in Obsidian
2. Script copies prompt to clipboard (includes git status)
3. User pastes into Windsurf chat
4. AI wraps up session

### What AI Does

**1. Final Commit (if uncommitted changes):**
```bash
git status  # Check for changes
git add -A  # Stage everything
git commit  # Commit with message
```

**2. Update NEXT_ACTION.md:**

Clear handoff:
```markdown
# Next Action

**Last Updated:** [DATE]
**Current Focus:** [WHAT WE'RE WORKING ON]

## What We Completed Today
- [List of completed items]

## What To Do Next Session
### 1. [Priority task]
**Problem:** [What needs solving]
**Steps:** [How to solve it]

### 2. [Next task]
...

## Context You Need
- [Files to check]
- [Things to remember]
- [Known issues]

## Files to Check
- [Specific file paths]
```

**3. Confirm Completion:**

AI states:
- What was completed
- What's next
- Where to resume
- Any blockers/issues

---

## The Files Explained

### COMMIT_CONTEXT.md

**Purpose:** Nuance layer for git commits

**Structure:**
```markdown
## YYYY-MM-DD HH:MM - Brief Title

### What We Built
- Feature/fix/improvement list

### Why This Approach
- Problem statement
- Solution chosen
- Alternatives considered

### Key Decisions
- Decision made
- Rationale
- Trade-offs

### What Worked
- Successful approaches
- Good patterns

### What Didn't Work
- Failed attempts
- Why they failed
- Lessons learned

### Nuance for Next Session
- Important details
- User preferences
- Gotchas to remember

### Technical Details
- Code patterns
- File locations
- Dependencies

### Next Session Needs
- What to do next
- What to test
- What to debug
```

**When updated:**
- During `/milestone` (AI adds entry)
- During `/add-nuance` (user adds details)
- At session end (final entry)

**How it's used:**
- Session start: Read last 3 entries
- Recovery: Read relevant entries
- Context refresh: NOT reloaded (use git log instead)

### NEXT_ACTION.md

**Purpose:** Handoff file for next session

**Structure:**
```markdown
# Next Action

**Last Updated:** [DATE]
**Current Focus:** [PROJECT/TASK]

## What We Just Did
- [Recent work]

## What To Do Next
### 1. [Priority Task]
**Problem:** [What needs solving]
**Steps:** [How to approach]
**Files:** [What to check]

### 2. [Next Task]
...

## Context You Need
- [Important context]
- [Known issues]
- [Things to remember]

## Success Criteria
- [How to know it's done]
```

**When updated:**
- During `/milestone` (AI updates)
- At session end (AI updates)
- Anytime priorities change

**How it's used:**
- Session start: Read full file
- Context refresh: Read full file
- Determines what to work on

### DOCUMENTATION_STRATEGY.md

**Purpose:** Where docs go, what metadata to add

**Key sections:**
- Documentation types (apex_system, apex_user, project, etc.)
- Location decision matrix (where to create docs)
- Naming conventions (how to name files)
- Metadata requirements (YAML frontmatter)
- AI guidelines (what to do when creating docs)

**When loaded:**
- Context refresh (when AI needs reminder)
- When creating documentation (on-demand)
- NOT at session start (too much, load when needed)

**How it's used:**
- AI checks before creating docs
- Determines location and metadata
- Ensures consistency

---

## Current State (What's Not Done Yet)

### ❌ Not Yet Created

1. **refresh_context.sh script**
   - Location: `/Users/len/Apex_Next/System/Scripts/prompts/refresh_context.sh`
   - Purpose: Trigger context refresh
   - Status: Needs to be created

2. **Pre-commit hook**
   - Location: `/Users/len/Apex_Next/.git/hooks/pre-commit`
   - Purpose: Enforce YAML frontmatter
   - Status: Needs to be created

3. **Documentation metadata**
   - Files: ~80 documentation files
   - Purpose: Add YAML frontmatter
   - Status: Needs to be batch updated

### ✅ Already Done

1. **Documentation migration**
   - Moved 60+ files to `Projects/_Documentation/`
   - Organized by type (Apex_System, Apex_User, Tools, Session)
   - Git history preserved

2. **Script path updates**
   - Updated all scripts to reference new locations
   - Tested and committed

3. **Strategy documentation**
   - DOCUMENTATION_STRATEGY.md created
   - Decision matrix defined
   - Metadata requirements specified

---

## The Complete Workflow (Summary)

### Session Start
1. User runs `start_consulting_session.sh`
2. AI loads: User context (4 files) + Git log (5 commits) + COMMIT_CONTEXT (last 3 entries)
3. AI confirms understanding
4. Work begins

### During Work
1. Every ~30 messages or ~1 hour: User triggers `/refresh`
2. AI reloads: DOCUMENTATION_STRATEGY + NEXT_ACTION + Git log (3 commits)
3. AI confirms understanding
4. Work continues

### Milestone
1. User triggers `/milestone`
2. AI analyzes work (git status, git log, git diff)
3. AI updates COMMIT_CONTEXT.md (new entry)
4. AI creates detailed commit
5. AI updates NEXT_ACTION.md
6. AI asks user for nuance
7. User provides details
8. AI adds nuance to COMMIT_CONTEXT.md

### Add Nuance (Anytime)
1. User triggers `/add-nuance`
2. User provides details
3. AI adds to most recent COMMIT_CONTEXT entry

### Session End
1. User triggers `/end`
2. AI commits any uncommitted changes
3. AI updates NEXT_ACTION.md (final state)
4. AI confirms completion
5. Session closes

---

## What Happens Next

### Before Returning to Invoice Work

**Must complete:**
1. ✅ Understand complete workflow (this document)
2. ⏳ Create refresh_context.sh script
3. ⏳ Create pre-commit hook
4. ⏳ Add metadata to ~80 documentation files
5. ⏳ Test the complete workflow

### Then Return to Client Work

**Resume:**
1. Debug invoice generation (why only 1 session found)
2. Onboard more clients to Obsidian
3. Setup Bases (including documentation base)
4. Test full workflow with real client work

---

## Questions to Clarify

1. **Is this workflow correct?** Any steps missing or wrong?
2. **Are file locations correct?** Everything where it should be?
3. **Is the nuance process clear?** When/how to add details to COMMIT_CONTEXT?
4. **Is the refresh process clear?** What to reload and when?
5. **Ready to create the missing pieces?** (refresh script, pre-commit hook, metadata)

---

**This document is the master reference. Update it as workflow evolves.**
