# Commit Context Log

**Purpose:** Add nuance to git commits that can't fit in commit messages  
**Updated:** Continuously as we commit significant work  
**How to use:** AI reads last 3-5 entries at session start for context

---

## 2025-10-15 10:30 - Context Management Refinement

### What We Built
- Minimal session loading system (4 files + commits, not 14)
- COMMIT_CONTEXT.md (this file) - nuance layer for commits
- NEXT_ACTION.md - single handoff file
- ACTION_LOG.md - compact action tracking
- Button-based workflow for Obsidian

### Why This Approach
**Problem:** AI can't keep 9+ files "front of mind" for 8-hour sessions
**Solution:** Load minimal context at start, trigger additional context on demand

**Tried first:** Loading 9 files at session start
**Failed because:** AI forgets most of it after 50+ messages, works from recent context
**Pivoted to:** Minimal load + trigger-based loading + git commits as primary context

### Key Decisions
- **4 files at start:** Len_Quick_Context, voice_profile, how_len_thinks, NEXT_ACTION
- **Git commits = context:** Detailed commit messages + this file provide continuity
- **Buttons for everything:** Obsidian buttons trigger prompts/scripts
- **No .zshrc dependency:** Scripts are standalone, work from anywhere

### What Worked
- Git commits as context compression (50 words vs 5000 word summary)
- Partner model: AI documents technical details, user adds nuance
- Trigger-based loading: User says "check knowledge base" when needed

### What Didn't Work
- Loading 9 files at start (AI forgets them)
- "Living documentation" that updates itself (AI won't do this automatically)
- Assuming AI keeps instructions "front of mind" (context window limitations)

### Nuance for Next Session
**Financial context:** Len spends in € (Slovakia) but earns in $AUD (Australian clients)
- Use $AUD for all consulting/invoice work
- Use € for personal expenses
- Context precedence: File > Project > User

**Browser for invoices:** 
- Chrome for normal invoices (default browser)
- Safari for extra-long invoices (Chrome has page break rendering issue)
- Not just "Safari is best" - both are needed for different cases

**AI collaboration:**
- Semi-polite pushback expected (not servile)
- No "Perfect!" after every exchange
- Partner model: discuss before implementing
- Mode-aware: Technical = "yes, and but", Creative = "yes, and"

### Technical Details
**Shell Commands plugin:** Community plugin for Obsidian, runs bash scripts from buttons
**Button workflow:** Click button → Script runs → Output to clipboard/terminal → User pastes to AI
**Script location:** `/Apex_Next/Scripts/prompts/` (standalone, no .zshrc dependency)

### Next Session Needs
- Test Shell Commands plugin (verify it works with current Obsidian)
- Create button scripts (start_session, milestone, add_nuance, end_session)
- Add buttons to Consulting Dashboard
- Test workflow: Click button → See prompt → Paste to AI

---

**Add new entries above this line as we commit significant work.**
