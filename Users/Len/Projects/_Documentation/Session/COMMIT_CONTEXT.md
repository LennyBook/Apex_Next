---
doc_type: session
topics: [context, commits, nuance, handoff]
audience: ai
status: active
---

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

## 2025-10-15 11:40 - Button-Based Workflow System Complete

### What We Built
- Button-based workflow system for Obsidian
- 5 working scripts (test, start_session, milestone, add_nuance, end_session)
- All scripts copy prompts to clipboard for pasting to AI
- Shell Commands plugin integration with Buttons plugin
- Workflow buttons in Bronwyn's task file

### Why This Approach
**Problem:** Terminal commands (100+ in .zshrc) are hard to remember and error-prone
**Solution:** Visual buttons in Obsidian with clear labels and descriptions
**Benefit:** Right prompts for right project, visible and easy to use

### Key Decisions
- Standalone scripts (no .zshrc dependency) for portability
- All scripts follow same pattern (generate prompt → copy → display)
- Buttons + Command Palette (both work, user chooses)
- Minimal session loading (4 files + commits, not 9 files)

### What Worked
- Command Palette execution (reliable, fast)
- Clipboard copy with pbcopy
- Button rendering with Buttons plugin
- Iterative debugging (test, fix, test again)

### What Didn't Work
- Button syntax (needed full "Execute:" prefix)
- Output channel conflicts (Shell Commands vs script's pbcopy)
- Special characters in heredoc (arrows, apostrophes broke syntax)
- Scripts in wrong location initially (/Scripts vs /System/Scripts)

### Nuance
**Technical details:**
- Scripts location: `/System/Scripts/prompts/`
- Button syntax: `action Shell commands: Execute: /full/path/to/script.sh`
- Encoding fix: Changed `→` to `->` (prevented UTF-8 issues)
- Syntax fix: Changed `Don't` to `Do not` (apostrophe broke heredoc)
- Shell Commands output: Set to "Ignore" (script handles clipboard)

**Workflow preference:**
- Buttons work but Command Palette (`Cmd+P`) is faster for power users
- User prefers Obsidian for workflow, terminal for dev work (vim, python testing)
- This button system will be template for other clients (Tim, Elizabeth, etc.)

### Next Session Needs
- Add buttons to Consulting Dashboard (not just Bronwyn's file)
- Create buttons for other client files (Tim, Elizabeth)
- Test full session workflow (start → work → milestone → end)
- Consider: Bases integration for auto-displaying context

---

## 2025-10-15 17:45 - Client File Improvements & Button System Refinement

### What We Built
- Bronwyn client file structure improvements (5 commits)
- HTML link-based buttons (replaced Buttons plugin code blocks)
- Consulting Dashboard workflow actions updated to match
- Session recovery process after UTF-8 error

### Why This Approach
**Problem:** Buttons plugin code blocks don't line up well, create visual clutter
**Solution:** Use HTML links with `command:shell-commands:` protocol (same as existing action buttons)
**Benefit:** Single-line layout, consistent with existing patterns, cleaner appearance

### Key Decisions
- **HTML links over Buttons plugin:** Better layout, matches existing action buttons
- **Reverse chronological order:** November above October (easier to find recent sessions)
- **Placeholder standardization:** Use "xxx" for time/duration (easy to find and replace)
- **Checkbox placeholders:** Add `- [ ] xxx` to Completed sections for easy task entry

### What Worked
- HTML link format: `<a href="command:shell-commands:name" title="description">emoji Label</a>`
- Inline layout with middot separators (·) keeps everything on one line
- Git commits preserved work despite chat session loss
- Retroactive milestone documentation recovered context

### What Didn't Work
- **Previous chat session:** Lost to "Internal: marshal message: string field contains invalid UTF-8" error
- **Buttons plugin approach:** Created multi-line layout, didn't align well with existing buttons
- **Session end protocol:** Didn't complete milestone/end session before error occurred

### Nuance
**Button implementation evolution:**
- Started with Buttons plugin (visual buttons, multi-line)
- Discovered layout issues when mixing with existing HTML link buttons
- Pivoted to HTML links for consistency
- All workflow actions now use same format across all files

**Recovery from chat errors:**
- Git commits are source of truth (work is preserved)
- Can run milestone script retroactively to document work
- COMMIT_CONTEXT.md can be updated manually if needed
- Next session loads from git log + this file (chat history not required)

**File structure improvements:**
- Reverse chronological = most recent first (reduces scrolling)
- "xxx" placeholders = easy search/replace workflow
- Checkbox placeholders = faster task entry during sessions
- Back-to-top links = better navigation in long files

### Technical Details
**HTML link syntax:**
```html
<a href="command:shell-commands:command_name" title="Tooltip text">Display Text</a>
```

**Bronwyn file commits (previous session):**
- d9b76e5: Add checkbox placeholders to Completed sections
- 6a7a996: Change time placeholders to xxx for easy replacement
- 882df5f: Reverse chronological order - November above October
- f957cbb: Fix back to top links and add time input placeholders
- 4f56940: Fix icons, back to top links, and reminder anchors

### Next Session Needs
- Test the HTML link buttons in both files (verify Shell Commands integration)
- Add same workflow actions to other client files (Tim, Elizabeth, etc.)
- Document any additional nuance from testing
- Consider: Should all client files have same action buttons?

---

## 2025-10-15 20:37 - Invoice System & Task Management Complete

### What We Built
- **Invoice generator with correct client info** (reads from profile files, not task files)
- **Move completed tasks script** (finds most recent PAST session, handles emoji headers)
- **Invoice layout improvements** (35/65 column split, HR separator, proper alignment)
- **Task file reorganization** (Tasks, Notes, Communications sections separated)
- **File renamed:** `Bronwyn_Client_File.md` → `Bronwyn_Fitzpatrick_Task_Dashboard.md`
- **Fixed Shell Commands integration** (obsidian:// URI format with command IDs)
- **CSS snippet renamed:** `wider-content.css` → `client-files.css` (better naming)

### Why This Approach
**Problem 1:** Invoice generator was pulling wrong client info (empty names, wrong addresses)
**Solution:** Read from profile files (`👤 Bronwyn_Profile.md`) with hardcoded fallbacks

**Problem 2:** Move Tasks script couldn't find sessions (regex didn't handle emoji)
**Solution:** Updated regex to handle `### 📆 Session:` format, filter for PAST sessions only

**Problem 3:** Invoice layout didn't match user's existing format
**Solution:** Iterative refinement based on user's PDF examples (35/65 split, HR placement)

### Key Decisions
- **Client info source:** Profile files are source of truth (not task files)
- **Invoice number format:** `BF08102025` (initials + date, not date + initials)
- **Column split:** 35/65 (gives more space for long client emails like Bronwyn's)
- **Session filtering:** Only invoice PAST sessions, skip future placeholders (xxx)
- **Icon changes:** 📑 Tasks, 🏃 Actions, 📝 Notes, 📧 Communications
- **Back to top links:** Point to header (not Future Sessions section)

### What Worked
- **Profile-based client info:** Reliable, consistent, easy to maintain
- **Regex with emoji support:** `###\s+(?:📆\s+)?Session:?` handles both formats
- **Date filtering:** `datetime.strptime()` + comparison prevents future session invoicing
- **Iterative layout testing:** Generated test invoices with different address lengths
- **Git commits preserved work:** Session survived despite multiple iterations

### What Didn't Work
- **`command:shell-commands:` protocol:** Broken in Obsidian, needed `obsidian://` URI
- **Buttons plugin for inline layout:** Stacked vertically, couldn't achieve single-line
- **Sticky header CSS:** Too complex for Obsidian's markdown structure (disabled)
- **HTML div alignment:** Obsidian doesn't respect flex/inline styles for images
- **Initial column split (45/55):** Not enough space for long emails

### Nuance for Next Session
**Invoice system limitations:**
- Currently hardcoded for Bronwyn (needs generalization for other clients)
- Only finds ONE session per invoice (should find multiple for combined invoices)
- Session 08/10 not found (needs debugging - why only 06/10 was detected?)
- Invoice description is generic (should pull from session completed tasks)

**Shell Commands integration:**
- Use `obsidian://shell-commands?vault=Projects&execute=COMMAND_ID`
- Command IDs found in `.obsidian/plugins/obsidian-shellcommands/data.json`
- NOT aliases (aliases don't work with URI scheme)
- `command:` protocol is broken (macOS says "no application to open")

**Move Tasks script:**
- Works perfectly for single task moves
- Finds most recent PAST session (not future)
- Handles emoji in session headers (`📆`)
- Filters out placeholder times (`xxx`)
- Test session (15/10/2025) successfully moved task to correct date

**Invoice layout decisions:**
- **35/65 split:** Tested 45/55, 42/58, 35/65 - final choice gives max space for client emails
- **HR placement:** After "Net 30" to separate invoice info from banking details
- **Font sizes:** Kept at 22px/14px (user rejected 20px/13px as "way too small")
- **Date/Terms spacing:** Reduced from 3 spaces to 1 space (tighter layout)
- **Bronwyn's email is longest:** If `bronwyn.fitzpatrick@icloud.com` fits, all others will

**File organization:**
- Tasks section: Future, Ongoing, October, November, Older
- Notes section: Len Notes, Bronwyn Notes (separated for clarity)
- Communications section: Log (will store email/SMS results)
- Icons: 📑 (bookmark tabs), 🏃 (running person), 📝 (notes), 📧 (communications)

### Technical Details
**Invoice generator flow:**
1. Read profile file for client info (fallback to hardcoded if missing)
2. Find unbilled sessions (regex: `###\s+(?:📆\s+)?Session:?`)
3. Filter: Skip if `xxx` in time OR session date > today
4. Extract hours from `Total = X hours` pattern
5. Generate invoice number: `{initials}{DDMMYYYY}` (e.g., `BF06102025`)
6. Create HTML with 35/65 column split
7. Update task file: Change `Not Created` to `Created`

**Move Tasks script flow:**
1. Find all sessions with `###\s+📆\s+Session:?` pattern
2. Parse dates, filter for PAST sessions only (session_date <= today)
3. Take first match (most recent past session)
4. Find Ongoing Tasks section (ends at `##` or `---`)
5. Extract completed tasks: `- [x] ... ✅ YYYY-MM-DD`
6. Remove from Ongoing Tasks
7. Insert into session's **Completed:** section

**Shell Commands data.json structure:**
```json
{
  "id": "1kzecj3u4d",
  "platform_specific_commands": {
    "default": "/path/to/script.sh"
  },
  "alias": ""
}
```
Use ID in URI: `obsidian://shell-commands?vault=Projects&execute=1kzecj3u4d`

**CSS snippet organization:**
- `client-files.css` handles: wider content, inline buttons, (disabled: sticky headers)
- Width: 1400px (from default ~700px)
- Applies to both reading and editing views
- Buttons forced inline with `display: inline-block !important`

### What Still Needs Work
**Invoice system:**
- [ ] Find ALL unbilled sessions (currently only finds 1)
- [ ] Debug why 08/10 session not found (only 06/10 detected)
- [ ] Generalize for other clients (not just Bronwyn)
- [ ] Pull description from session completed tasks (not generic text)
- [ ] Handle combined invoices (multiple sessions, date = last session)
- [ ] Update invoice number in task file after generation

**Task management:**
- [ ] Test with multiple completed tasks across different dates
- [ ] Verify emoji handling across all session formats
- [ ] Add error handling for missing sections

**File structure:**
- [ ] Apply same structure to other client files (Tim, Elizabeth)
- [ ] Test workflow with real sessions (not just test data)
- [ ] Document Communications section usage (email/SMS results)

### Next Session Needs
1. **Debug invoice generation:** Why only 1 session found? (Should find 06/10 AND 08/10)
2. **Test combined invoice:** Generate invoice for 06/10 + 08/10 together
3. **Generalize client info:** Make it work for any client (not hardcoded Bronwyn)
4. **Test full workflow:** Start session → work → move tasks → generate invoice → end session
5. **Apply to other clients:** Replicate Bronwyn's structure for Tim and Elizabeth

---

**Add new entries above this line as we commit significant work.**
