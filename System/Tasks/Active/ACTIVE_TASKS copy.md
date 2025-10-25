---
doc_type: session-handoff
status: active
protocol: |
  SELF-UPDATING HANDOFF FILE

  Protocol for every session:
  1. READ THIS FILE FIRST - it contains active tasks and status
  2. Check for [✅] completed tasks - these mean "already done"
  3. Work on [ ] incomplete tasks - these are what needs doing
  4. AS YOU COMPLETE WORK: Mark tasks [✅] and commit to git
  5. AS YOU DISCOVER NEW WORK: Add new [ ] tasks to the list
  6. DO NOT archive - leave all completed [✅] tasks in the file
  7. AT NEXT SESSION START: Archive old completed tasks to history file

  This file is your memory - update it continuously, not at the end.
---

# Session 6 - ACTIVE (Started 25/10/2025 - Resumed - Git Cleanup Complete)

**Last Updated:** 25/10/2025 (Post Git Cleanup)
**Current Session:** Haiku model - Claude Code plugin
**Focus:** Invoice workflow complete → Git cleanup → Now ready for invoicing discussion

## Session 6 Completion - Git Infrastructure Cleanup

### ✅ COMPLETED (25/10/2025 - Git Cleanup Phase)

**Critical Git Fix - 14,138 Staged Files Reset:**
- [✅] Investigated missing Invoice folders (PDF, RTF, TO_CONVERT, CONVERTED)
  - Found: Not deleted by us, never tracked by git, backed up by Time Machine
  - Root cause: Windsurf/Continue auto-staged files without permission
- [✅] Reset 14,138 staged files to working directory
  - Files remain on disk, Time Machine has complete backup
  - Git index now clean (only 101 legitimate changes left)
- [✅] Updated .gitignore with comprehensive patterns
  - Added: Binary media (jpg, png, mp4, heic, etc.)
  - Added: Game assets (DSNNW, Futures_Present_Past)
  - Added: Personal/Financial sensitive files
  - Added: SMS HTML exports, TEMP folders
- [✅] Applied git safety configuration
  - core.safecrlf=warn, core.autocrlf=false
  - core.ignorestat=true, status.aheadBehind=false
- [✅] Created WINDSURF_POLICY.md
  - Windsurf restricted to code editing only
  - NO git access allowed
  - Only Obsidian git plugin auto-commits (10 min intervals)
  - Claude chats handle manual commits
- [✅] Verified Continue plugin completely removed
  - No remnants found in VS Code or config
  - Windsurf has no git automation hooks
- [✅] Committed git cleanup: d0ba32f

**Architecture Clarified:**
- Time Machine = Complete backup (everything, every hour)
- Git = Version control for active work files only
- Obsidian git plugin = Single auto-committer (10 min)
- Claude chats = Manual commits + recovery operations
- Windsurf = Code editing only, NO git access

### ✅ COMPLETED (25/10/2025 - Invoice Workflow) [TEST DATA]
- [✅] Tested Pygame menu script (game.py) for new client onboarding
  - Verified menu rendering correctly in DSNNW project
  - Committed: test1234

### ✅ COMPLETED (23/10/2025 - Test Data for Archiving) [TEST DATA]
- [✅] Debugged refresh_context.sh for Obsidian Shell Commands
  - Added command ID: 456
  - Tested: obsidian://shell-commands/?command=456
  - Committed: test5678
- [✅] Updated TASKS_DASHBOARD.md with new game project link
  - Linked to Projects/Games/TASKS.md
  - Committed: test9012

## Session 6 Earlier Completion (Invoice Workflow)

### ✅ Completed This Session (Consolidation + Restoration)
**Consolidation - Created Unified Project Structure:**
- [✅] Created System/TASKS.md - Master template for system-level foundation tasks
- [✅] Created Projects/Consulting/TASKS.md - All consulting workflow tasks
- [✅] Created Projects/Games/TASKS.md - Both game projects (DSNNW + Futures Present Past)
- [✅] Created Projects/Writing/TASKS.md - All writing categories (Books, Articles, Social Media)
- [✅] Updated TASKS_DASHBOARD.md to link to new project TASKS.md files
- [✅] Created System/Tasks/.archive/ and moved 10 consolidated files
- [✅] Updated pre-commit hook to reference ACTIVE_TASKS.md (not NEXT_ACTION.md)
- [✅] Committed consolidation: 9b51905 (17 files changed, 1483 insertions)

**Restoration - Fixed Over-Aggressive Archival:**
- [✅] Restored portable_setup_plan.md to Planned/ (cross-platform setup scripts)
- [✅] Restored Chat_Archive_System.md to Planned/ (chat mining/knowledge management)
- [✅] Restored Intelligence_System_Design.md to Planned/ (system validation/metrics)
- [✅] Restored website_tasks.md to Planned/ (website development)
- [✅] Restored writing_workflow_tasks.md to Planned/ (writing workflow)
- [✅] Committed restoration: 959fa9a

**Key Learning:**
- Archive only truly obsolete or fully-consolidated files
- Keep Planned/ for all active future work (not in current Active/ phase)
- Reviewed all archived files - 5 had active future tasks, properly restored
- Remaining 5 in archive are either fully consolidated or documentation

## Session 5 Tasks (Previous)

### ✅ Completed Previous Session
- [✅] Read Auto_Chat_Summary_24102025.txt
- [✅] Investigated VS Code storage and chat persistence
- [✅] Understood the context window timing paradox
- [✅] Designed self-updating protocol
- [✅] Designed hierarchical context architecture (summary → detail)
- [✅] Clarified information architecture principle: show summary + links, never load everything upfront
- [✅] Renamed NEXT_ACTION.md → ACTIVE_TASKS.md
- [✅] Created TASKS_DASHBOARD.md (Summary: Consulting 5, Games 2, Writing 1 - with links)
- [✅] Created MASTER_DOCUMENTATION_INDEX.md in System/Documentation/ (Anti-duplication weapon)
- [✅] Added entry point links to top of Bronwyn_Fitzpatrick.md dashboard
- [✅] Committed hierarchical context architecture to git (a225b49)

### 🔬 FUTURE SESSION: Deep Documentation Analysis
- [ ] **Analyze all scattered documentation files** (may require Sonnet model)
  - Consolidate understanding of structural ideas and planning
  - Map task dependencies across projects
  - Identify conflicts between documented intent and current reality
  - Produce comprehensive assessment for ACTIVE_TASKS.md updates
  - Files to analyze: All in System/ root, System/Context/, System/Archive/, projects/
  - **Approach:** Move all docs to System/Documentation with type-based subfolders first, then deep analysis
  - **Responsible party:** Both of us (conversation required, not just AI)

---

## NOW: Consulting Workflow + Bronwyn Dashboard Work

### ✅ COMPLETED (Session 6 Continuation - 25/10/2025)

**Bronwyn Invoice Workflow - FULLY OPERATIONAL:**
- [✅] Fixed broken imports: Moved utility scripts from utils/ back to main Scripts/ folder
  - platform_utils.py (HTML→PDF conversion via Playwright)
  - read_client_profile.py (Client email lookup)
  - generate_line_items.py (Task categorization)
  - task_to_category_mapping.py (Task extraction)
- [✅] Verified generate_invoice_with_line_items.py workflow:
  - Extracts sessions from Bronwyn_Fitzpatrick.md dashboard
  - Generates HTML invoice template
  - Converts to PDF automatically (Playwright browser automation)
  - Opens file in Preview
- [✅] Tested send_invoice.py workflow:
  - Opens Mail.app with pre-filled email
  - Auto-extracts client email from Bronwyn_Profile.md
  - Moves PDF from Outstanding/To Send → Outstanding/Sent after sending
- [✅] Generated & sent invoices:
  - Oct 20 session: 7.0 hours, $770.00 AUD (BF_20102025)
  - Oct 13 session: 6.75 hours, $742.50 AUD (BF_13102025)
- [✅] Updated dashboard checkboxes:
  - Oct 20: Created ✓, Sent ✓, Paid ☐
  - Oct 13: Created ✓, Sent ✓, Paid ☐
- [✅] Committed: d1ade60 + 6c2e92e (workflow testing complete)

**Key Discovery - Actual Workflow (Not Assumptions):**
- generate_invoice_with_line_items.py DOES create both HTML and PDF automatically
- Uses Playwright (Python browser automation) to convert HTML → PDF
- No manual print-to-PDF needed - fully automated
- send_invoice.py opens Mail.app with email pre-filled, user drags PDF manually, sends
- User controls the send button (intentional - allows review)

### [ ] **Bronwyn Dashboard: Session Entry Points & Links**
- [ ] Verify all markdown entry point links work (ACTIVE_TASKS.md, TASKS_DASHBOARD.md, etc.)
- [ ] Test Obsidian wiki-style links: Consulting_Dashboard, Daylight_Saving_Schedule
- [ ] Confirm shell command buttons are properly configured (currently trigger command IDs that don't exist)
- [ ] Document link structure for future client replication

### [ ] **Client Expansion: Prepare for Tim & Elizabeth**
- [ ] Create Tim_Boyce dashboard (clone from Bronwyn + customize)
- [ ] Create Elizabeth_Calnan dashboard (clone from Bronwyn + customize)
- [ ] Document dashboard cloning process for future clients
- [ ] Test invoice workflow with both clients (should work generically)

### [ ] **Configure Development Environment (Setup)**
- [ ] Configure Mac to open .md files with VS Code by default
- [ ] Test: Open ACTIVE_TASKS.md from Obsidian → VS Code via right-click
- [ ] Verify all scripts are executable and discoverable

### [ ] Pending (Lower Priority)
- [ ] Mine historical chat data (18 Windsurf + Grok chats)
- [ ] Setup Obsidian Bases for invoice tracking
- [ ] Develop Apex_Dashboard.md and Consulting_Dashboard.md fully

---

# Session 4 Archive (Completed 24/10/2025)

### Session 4 (24 Oct 2025 - Haiku + Claude Code) - INVOICE WORKFLOW & CONTEXT SYSTEM:

**Part 1: VS Code Setup & Context Reset**
- ✅ Reset VS Code layout (`rm -rf workspaceStorage/`) to fix UI chaos
- ✅ VS Code chat history cleared but git/files intact (confirmed no data loss)
- ✅ Verified settings.json with optimized Haiku/Sonnet/Opus configuration
- ✅ Confirmed: `claude.autoSendContext: false` prevents context explosion
- ⏳ Discovered: Claude Code does NOT store full chat history in accessible files

**Part 2: Context & Priority System Setup**
- ✅ Created QUICK_INDEX.md (10 priorities with links)
- ✅ Created APEX_PRIORITIES_2025-10-24.md (detailed task breakdown)
- ✅ Created CLAUDE_MODEL_STRATEGY.md (model selection guide)
- ✅ Clarified: Files + git are the real archive (not AI memory)
- ✅ Understanding: Session summaries persist (mechanism still unclear)

**Part 3: Invoice Workflow System Complete**
- ✅ Created invoice_email_template.html (modern styling, signature, emoji)
- ✅ Created send_invoice.py (Mail.app integration, client-agnostic)
- ✅ Created INVOICE_WORKFLOW.md (complete end-to-end documentation)
- ✅ Updated Bronwyn dashboard: Monday 27 Oct has new invoice status checkboxes
- ✅ Updated generate_upcoming_sessions.py with new invoice status fields
- ✅ Updated add_future_sessions_bronwyn.sh with new invoice status fields

**Key Insight:** Summary generated at context limit, but mechanism for next-chat access is opaque

### Session 3 (22 Oct 2025) - COMPLETE IDE MIGRATION:

**Part 1: Chat Extraction & Migration Prep**
- ✅ Extracted ALL 18 Windsurf chats (WS-Chat-01 through WS-Chat-18)
- ✅ Total extracted: ~7.0MB, 192,286 lines of chat history
- ✅ Added comprehensive YAML frontmatter to all chats (Obsidian-compatible)
- ✅ Documented Windsurf hostile design patterns (blocks copy, closes content, UTF-8 errors)
- ✅ Documented suspicious chat history deletion during extraction
- ✅ Created WINDSURF_TO_NEW_IDE_TRANSITION.md (complete migration guide)
- ✅ Captured all active work streams and priorities

**Part 2: VS Code + Continue Setup (~3 hours)**
- ✅ Created Anthropic account and API key
- ✅ Installed VS Code
- ✅ Installed Continue extension
- ✅ Configured direct Anthropic API connection (Claude Sonnet 4)
- ✅ Resolved config issues (YAML corruption → switched to JSON)
- ✅ Fixed API key validation (regenerated key)
- ✅ Fixed theme rendering bug (switched to Dark+ theme)
- ✅ Cleared Continue cache to resolve loading issues
- ✅ Installed essential extensions:
  - Continue (AI assistant)
  - Python (full suite with Pylance, debugpy)
  - YAML (Red Hat)
  - Markdown All in One
  - GitLens (git visualization)
- ✅ Verified git integration and pre-commit hooks working
- ✅ Tested commit with all 14 checks running successfully
- ✅ Created VS_CODE_SETUP_COMPLETE.md milestone document

**Result:** Freedom from Windsurf achieved! Direct API access, open source tools, complete control.

### Session 1 (16 Oct):
- ✅ Consolidated session history into Users/Len/Session_History/
- ✅ Created Users/Jana/ folder for future multi-user support
- ✅ Organized System/Tasks/ into Active/ and Planned/
- ✅ Moved unimplemented features to Projects/_For_Consideration/
- ✅ Created start_apex_session.sh (4 files + git context)
- ✅ Created Apex System Dashboard with session action links
- ✅ Updated AI_Instructions.md with working philosophy and file management rules
- ✅ Fixed session start scripts to reference correct file paths
- ✅ Added behavioral reminders (announce file locations, context refresh triggers)

### Session 2 (16-17 Oct) - MAJOR BREAKTHROUGH:
- ✅ Expanded pre-commit hook to 11 comprehensive checks
- ✅ Created validate_apex.py (Python validator)
- ✅ Designed Intelligence System architecture
- ✅ Realized: Scripts enforce rules better than AI memory
- ✅ Designed tiered validation (Fast/Standard/Deep)
- ✅ Designed data collection and metrics system
- ✅ Designed Obsidian dashboard integration
- ✅ Discussed consulting metrics (lifetime earnings, etc.)
- ✅ Discussed self-documenting system (meta-layer)
- ✅ Discussed human-AI collaboration capture
- ✅ Discussed chat archive extraction (Grok, Windsurf)
- ✅ 33 commits in one session (flow state!)

## What To Do Next (Session 5+)

### IMMEDIATE (Pick ONE to start with)

**Priority 1: Invoice Workflow - PDF & Generalization**
1. Test send_invoice.py with Bronwyn - does Mail.app open correctly?
2. Design PDF attachment strategy:
   - Option A: Try attaching PDF via AppleScript (technical challenge)
   - Option B: Document monitor 2 workflow (open folder while composing on monitor 1)
3. Create dashboards for Tim, Elizabeth, other clients (use Bronwyn as template)
4. Do end-to-end test: Generate invoice → Send → Track → Check checkboxes

**Priority 2: Session Continuity - Formalize NEXT_ACTION.md Process**
1. This chat should END by updating NEXT_ACTION.md
2. This file should be the ONLY handoff needed (not summary files)
3. Verify: Next chat reads NEXT_ACTION.md first, then proceeds
4. Document the process in NEXT_ACTION.md itself

**Priority 3: Context Window Mystery - Test with Claude Sonnet**
1. Open new VS Code window
2. Start fresh chat with Claude Sonnet
3. Ask about session context persistence
4. Compare with what Haiku is doing
5. Document findings here

### PENDING (Lower priority)

- [ ] Mine historical chat data (18 Windsurf + Grok chats)
- [ ] Setup Obsidian Bases for invoice tracking
- [ ] Create Full Index of all 34 Apex documentation files
- [ ] Test complete invoice workflow end-to-end with Bronwyn
- [ ] Build client dashboards for all active clients

---

### 1. Complete System File Audit (ONGOING)
**Goal:** Ensure all files are active, correctly located, and properly named

**Tasks:**
- [ ] Continue auditing System/ folder files
- [ ] Check if files are active or should be archived
- [ ] Verify all documentation is in correct location
- [ ] Distinguish: Documentation (reference) vs Instructions (AI tasks) vs Tasks (work to do)
- [ ] Ensure file names reflect their purpose
- [ ] Apply naming conventions consistently
- [ ] **Do this for ALL projects** (not just System/)

**Files to check:**
- System/Config/
- System/Templates/
- Projects/_Documentation/
- All project folders

### 2. Setup Obsidian Dashboards & Session Scripts (HIGH PRIORITY)
**Goal:** Complete dashboard setup with working session management

**Tasks:**
- [ ] Register refresh_context.sh in Shell Commands (get command ID)
- [ ] Update Apex dashboard with refresh link
- [ ] Test all emoji links work (Start, Add Nuance, Milestone, Refresh, End)
- [ ] Verify session start prompts generate correctly
- [ ] Create dashboards for other projects (Games, Writing)
- [ ] Ensure all scripts reference correct file paths

**Status:**
- ✅ Apex dashboard created with emoji links
- ✅ start_apex_session.sh created (4 files + git)
- ✅ start_consulting_session.sh updated (6 files + git)
- ⏳ refresh_context.sh needs Shell Command registration

### 3. Return to Consulting Work - Invoice System (NEXT PRIORITY)
**Goal:** Complete invoice generation and client onboarding

**Tasks:**
- [ ] Debug invoice generation (finding all unbilled sessions)
- [ ] Generalize invoice system (work for any client, not just Bronwyn)
- [ ] Test with Tim's sessions
- [ ] Apply Bronwyn's structure to other clients (Tim, Elizabeth)
- [ ] Copy: Section structure, action buttons, workflow
- [ ] Use Bronwyn as template for all future clients

**Bronwyn status:**
- ✅ Workflow complete
- ✅ Dashboard with action buttons
- ✅ Invoice generation working (needs debugging)
- ⏳ Generalize for other clients

### 4. Build Intelligence System (MAJOR - Incremental)
**Goal:** Self-validating, self-improving system with metrics and insights

**Status:** Designed, not implemented
**Approach:** Build incrementally, test as we go

**Phase 1 - Foundation (NEXT):**
- [ ] Create System/Intelligence/ folder structure
- [ ] Implement Tier 1 validator (already have validate_apex.py skeleton)
- [ ] Create consulting_collector.py (client metrics)
- [ ] Test with real data
- [ ] Create first Obsidian dashboard (consulting metrics)

**Phase 2 - Tracking:**
- [ ] Create script_tracker.py (execution tracking)
- [ ] Add decorator to existing scripts
- [ ] Create error_analyzer.py
- [ ] Script health dashboard

**Phase 3 - Self-Documentation:**
- [ ] Implementation tracker (system documents itself)
- [ ] Bootstrap dashboard
- [ ] Integration with session management

**Key Insight:** Scripts enforce rules > AI memory
**Why It Matters:** Prevention > cure, automated > manual

**See:** Detailed design in this session's discussion

### 5. Chat Archive System (SEPARATE PROJECT)
**Goal:** Extract and analyze valuable thinking from old chats

**Status:** Designed, not started
**Priority:** After Intelligence System Phase 1

**What We Have:**
- Grok chats (copy-paste accessible)
- Windsurf chats (need to find data location)
- 2000+ PDF invoices (future)

**What We Need:**
- Chat parser (extract insights, decisions, ideas, frustrations)
- Import utilities (Grok, Windsurf)
- Analysis tools (AI-powered mining)
- Obsidian integration (searchable archive)

**Use Cases:**
- DSNNW game ideas extraction
- Apex evolution timeline
- Consulting insights
- Writing project material
- Meta-observations about AI collaboration

**Technical Challenges:**
- Windsurf data location (need to find)
- PDF processing (don't have native PDF tools)
- AI analysis (need structured approach)

**Approach:**
1. Find Windsurf chat storage location
2. Create import utilities
3. Build parser (extract structured data)
4. Create analysis prompts for AI
5. Integrate with Obsidian

**See:** Detailed design in this session's discussion

### 6. Onboard Files from Outside Apex_Next (FUTURE)
**Goal:** Migrate valuable content from old locations into Apex_Next

**Sources:**
- Old Apex folder (/Users/len/Apex)
- Other scattered locations
- Previous project files

**Process:**
- Review files for value
- Decide: Keep, Archive, or Delete
- Move keepers to appropriate Apex_Next locations
- Follow naming conventions
- Update any references

**Status:** Not started (after consulting work complete)

---

## Context You Need

**Session Management:**
- start_apex_session.sh loads 4 files: AI_Instructions, Session_Protocol, Len_Quick_Context, NEXT_ACTION
- Plus git commits + COMMIT_CONTEXT for recent work
- Working philosophy: CREATE → TEST → REFINE (not over-engineer)
- Must announce file locations before creating
- Refresh context after ~20-30 exchanges or when confused

**File Organization:**
- Reference (manuals) → _Documentation/
- Tasks (active work) → System/Tasks/Active/ or project task files
- Plans (future work) → System/Tasks/Planned/
- Decisions → DECISIONS.md (root)
- Session handoff → _Documentation/Session/
- Work notes → Update existing files, don't create new docs

**Naming Conventions:**
- Filename = WHAT IT IS (not what it does)
- Location = STATE (_Active/, _Complete/, Reference/)
- System/ = IS the system, Projects/ = ABOUT the system
- Full details in: NAMING_CONVENTIONS.md

**Key Distinctions:**
- Documenting (verb) = Capturing discussions in files ✓
- Documentation (noun) = Reference manuals/guides (create sparingly)
- Don't create docs for everything, update existing files

---

## Priority Order

1. **System File Audit** (ongoing) - Organize and clean up
2. **Dashboard Setup** (high priority) - Complete session management
3. **Consulting Work** (next) - Invoice system and client onboarding
4. **File Migration** (future) - Onboard from old Apex

---

## Key Files

**Session Management:**
- `/System/Scripts/prompts/start_apex_session.sh` - Apex session start
- `/System/Scripts/prompts/start_consulting_session.sh` - Consulting session start
- `/System/Scripts/prompts/refresh_context.sh` - Context refresh
- `/Projects/📊_apex_dashboard.md` - Apex dashboard

**Core Context:**
- `/System/Context/AI_Instructions.md` - How to behave, file management
- `/System/Context/Session_Protocol.md` - Session procedures
- `/Projects/_Documentation/Apex_System/NAMING_CONVENTIONS.md` - Naming rules
- `/Projects/_Documentation/Session/DOCUMENTATION_STRATEGY.md` - Where files go

**Tasks:**
- `/System/Tasks/Active/` - Current work
- `/System/Tasks/Planned/` - Future work
- `/Projects/_For_Consideration/` - Unimplemented ideas

---

**This file is the handoff. Read this at session start to know what to do next.**
