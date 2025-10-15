# Next Action

**Last Updated:** 15/10/2025 11:40  
**Current Focus:** Expand button workflow to other areas

---

## What We Just Did
- Built complete button-based workflow system
- Created 5 working scripts (all copy to clipboard)
- Installed and configured Shell Commands + Buttons plugins
- Added workflow buttons to Bronwyn's task file
- Tested and debugged (encoding, syntax, paths)
- Documented in COMMIT_CONTEXT.md

## What To Do Next

### 1. Add Buttons to Consulting Dashboard (10 min)
**File:** `/Projects/Consulting/📊_Consulting_Dashboard.md`
**Add:** Same workflow buttons (Start Session, Milestone, Add Nuance, End Session)
**Purpose:** Central location for consulting workflow

### 2. Add Buttons to Other Client Files (15 min)
**Files:**
- Tim's task file
- Elizabeth's task file
- Other active clients
**Copy:** Same button block from Bronwyn's file

### 3. Test Full Session Workflow (20 min)
**Steps:**
1. Click Start Session → Paste prompt → AI loads context
2. Work on actual task (e.g., update client file)
3. Click Milestone → Paste prompt → AI documents work
4. Click Add Nuance → Add details → AI updates COMMIT_CONTEXT
5. Click End Session → Paste prompt → AI wraps up

### 4. Test Bases Integration (Next session priority)
**Goal:** Auto-display client data in dashboards
**Steps:**
- Add YAML properties to client task files
- Create Bases view in Consulting Dashboard
- Test if it auto-updates

### 5. Consider Additional Buttons
**Potential additions:**
- Generate Invoice (for specific client)
- Email Template (load email templates)
- Session Notes (create session note file)
- Load Project Context (trigger-based context loading)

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
