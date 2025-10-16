---
doc_type: session
topics: [handoff, next-steps, priorities]
audience: ai
status: active
---

# Next Action

**Last Updated:** 16/10/2025 19:40  
**Current Focus:** System organization and session management setup

---

## What We Just Did (This Session)
- ✅ Consolidated session history into Users/Len/Session_History/
- ✅ Created Users/Jana/ folder for future multi-user support
- ✅ Organized System/Tasks/ into Active/ and Planned/
- ✅ Moved unimplemented features to Projects/_For_Consideration/
- ✅ Created start_apex_session.sh (4 files + git context)
- ✅ Created Apex System Dashboard with session action links
- ✅ Updated AI_Instructions.md with working philosophy and file management rules
- ✅ Fixed session start scripts to reference correct file paths
- ✅ Added behavioral reminders (announce file locations, context refresh triggers)

## What To Do Next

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

### 4. Onboard Files from Outside Apex_Next (FUTURE)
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
