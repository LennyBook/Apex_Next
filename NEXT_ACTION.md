# Next Action

**Last Updated:** 15/10/2025 10:30  
**Current Focus:** Button-based workflow implementation

---

## What We Just Did
- Refined context management approach (minimal loading, not 9 files)
- Created COMMIT_CONTEXT.md (nuance layer for commits)
- Created NEXT_ACTION.md (this file - single handoff)
- Created ACTION_LOG.md (compact action tracking)
- Designed button-based workflow for Obsidian

## What To Do Next

### 1. Create Test Script (5 min)
**File:** `/Users/len/Apex_Next/Scripts/prompts/test_shell_commands.sh`
**Purpose:** Verify Shell Commands plugin works
**Content:** Simple script that outputs "Test successful!" with timestamp

### 2. User: Install Shell Commands Plugin (2 min)
**Steps:**
1. Obsidian → Settings → Community plugins
2. Browse → Search "Shell commands" (by Jarkko Linnanvirta)
3. Install and enable
4. Test with test script

### 3. Create Button Scripts (15 min)
**If plugin works, create:**
- `start_consulting_session.sh` - Loads 4 files + commits
- `milestone_commit.sh` - AI documents completed work
- `add_nuance.sh` - User adds context to COMMIT_CONTEXT.md
- `end_session.sh` - Wrap up and commit

### 4. Configure Shell Commands (10 min)
**In Obsidian Settings → Shell Commands:**
- Add each script as a command
- Set output behavior (clipboard + terminal)
- Test each command

### 5. Add Buttons to Consulting Dashboard (10 min)
**Edit:** `/Projects/Consulting/📊_Consulting_Dashboard.md`
**Add:** Button blocks for each script with descriptions

### 6. Test Workflow (10 min)
- Click button
- Verify prompt appears in terminal
- Verify clipboard has prompt
- Paste to Windsurf
- Confirm it works as expected

### 7. Update Documentation (5 min)
- Update Context_Management_System.md with today's decisions
- Commit with detailed message
- Update this file with next action

---

## Context You Need

**For creating scripts:**
- Read: COMMIT_CONTEXT.md (understand what we decided)
- Read: Len_Quick_Context.md (user preferences)
- Understand: Scripts must be standalone (no .zshrc dependency)

**For testing:**
- Shell Commands plugin must be installed first
- Test simple script before creating complex ones
- Verify clipboard copy works (pbcopy command)

---

## Success Criteria

**Workflow works when:**
- ✅ User clicks button in Obsidian
- ✅ Script runs and outputs prompt
- ✅ Prompt appears in terminal (for verification)
- ✅ Prompt copied to clipboard automatically
- ✅ User pastes to Windsurf
- ✅ AI receives correct prompt

**If Shell Commands plugin doesn't work:**
- Pivot to Buttons plugin (simpler, just runs commands)
- Or manual script execution from terminal
- Document why in COMMIT_CONTEXT.md (Failures section)

---

## Open Questions

- [ ] Does Shell Commands plugin work with current Obsidian version?
- [ ] Should buttons also show the prompt text inline (for reference)?
- [ ] Do we need separate scripts for different projects, or parameterized scripts?

---

**This file is the handoff. Read this to know what to do next.**
