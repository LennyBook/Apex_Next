# System Folder Audit - Post Multi-User Restructure

**Date:** 18/10/2025  
**Purpose:** Identify files/folders that need review, updating, or removal after multi-user restructure

---

## Current System Structure

```
System/
├── Archive/                    # Chat archives
├── Config/                     # Git hooks, shell config
├── Context/                    # AI instructions
├── Documentation/              # NEW - Clean ✅
├── Scripts/                    # Various scripts
├── Sentinel/                   # Validation scripts
├── Tasks/                      # System tasks
└── Templates/                  # Templates
```

---

## Items Requiring Review

### 🔴 HIGH PRIORITY - Update for New Structure

#### 1. Scripts in `Scripts/prompts/` (Need path updates)
**Status:** Most reference old `Projects/` paths

**Files to check:**
- [ ] `refresh_context.sh` - References `Projects/_Documentation/Session`
- [ ] `start_apex_session.sh` - May reference old paths
- [ ] `start_consulting_session.sh` - May reference old paths
- [ ] `end_session.sh` - May reference old paths
- [ ] `milestone_commit.sh` - References old paths
- [ ] `generate_invoice_bronwyn.sh` - Needs path update
- [ ] `move_completed_tasks_bronwyn.sh` - Needs path update
- [ ] `prepare_next_session_bronwyn.sh` - Check if still needed
- [ ] `generate_session_sections.sh` - Check purpose
- [ ] `add_nuance.sh` - Check purpose
- [ ] `test_shell_commands.sh` - Check if needed

**Action:** Update all to use `Users/Len/Projects/` paths with relative resolution

---

#### 2. Validation Scripts (Need path updates)
**Location:** `System/Config/git/validate_apex.py`

**Issue:** References `Projects/_Documentation/Session` which no longer exists

**Action:** Update validation to check `Users/Len/` structure OR remove outdated checks

---

#### 3. Context Files (Need review)
**Location:** `System/Context/`

**Files:**
- [ ] `AI_Instructions.md` - May reference old structure
- [ ] `Session_Protocol.md` - May reference old paths
- [ ] `Apex_Overview.md` - May need updating

**Action:** Review and update for new multi-user structure

---

#### 4. Tasks Files (Need review)
**Location:** `System/Tasks/Active/` and `System/Tasks/Planned/`

**Files:**
- [ ] `NEXT_ACTION.md` - References old paths?
- [ ] `apex_system_tasks.md` - Outdated tasks?
- [ ] `consulting_tasks.md` - Still relevant?
- [ ] `context_management_implementation.md` - Still needed?
- [ ] `obsidian_bases_plan.md` - Still needed?
- [ ] `portable_setup_plan.md` - Update for new structure
- [ ] `Chat_Archive_System.md` - Still planned?
- [ ] `website_tasks.md` - Still relevant?
- [ ] `writing_workflow_tasks.md` - Still relevant?
- [ ] `Intelligence_System_Design.md` - Still planned?

**Action:** Review each, update or archive

---

### 🟡 MEDIUM PRIORITY - Review Purpose

#### 5. Scripts in Root and Subdirectories
**Files:**
- [ ] `Scripts/setup_structure.sh` - Does this work with new structure?
- [ ] `Scripts/mark_pre_september_complete.py` - Still needed?
- [ ] `Scripts/update_zshrc.sh` - Still needed?
- [ ] `Scripts/audio/ConvertMp3toWav.sh` - User-specific or system?
- [ ] `Scripts/conversion/markdown_to_pdf.py` - User-specific or system?

**Action:** Determine if these are:
- System utilities (keep in System/)
- User-specific (move to Users/Len/)
- Obsolete (archive or delete)

---

#### 6. Archive Folder
**Location:** `System/Archive/`

**Contents:**
- `raw_chats/windsurf/` - Chat archives
- `extract_windsurf_chat.sh` - Extraction script
- `README.md`

**Question:** Should this be in System/ or Users/Len/?

**Consideration:**
- If chat archives are system-wide → Keep in System/
- If chat archives are user-specific → Move to Users/Len/

**Action:** Decide on chat archive strategy

---

#### 7. Sentinel Validators
**Location:** `System/Sentinel/`

**Files:**
- `session_template_validator.py`
- `naming_validator.py`
- `pattern_detector.py`
- `TEST_RESULTS.md`
- `sentinel_test_scenarios.md`

**Action:** Update validators for new structure, test they still work

---

### 🟢 LOW PRIORITY - Review Later

#### 8. Config Files
**Location:** `System/Config/`

**Files:**
- `timezone_context.md` - Still relevant?
- `shell/zshrc_master.sh` - User-specific or system?
- `shell/SESSION_TEMPLATE_WORKFLOW.md` - Still relevant?
- `git/pre-commit.sh` - Works with new structure?

**Action:** Review when setting up new user

---

#### 9. Templates
**Location:** `System/Templates/`

**Files:**
- `article_template.md` - User-specific or system?

**Action:** Determine if templates should be:
- System-wide (keep)
- User-specific (move to Users/Len/Projects/_Templates/)

---

## Recommended Action Plan

### Phase 1: Critical Path Updates (NOW)
1. ✅ Update `add_future_sessions_bronwyn.sh` (DONE)
2. ⏳ Update `generate_invoice_bronwyn.sh`
3. ⏳ Update `move_completed_tasks_bronwyn.sh`
4. ⏳ Update validation scripts (`validate_apex.py`)
5. ⏳ Review and update Context files

### Phase 2: Script Cleanup (SOON)
1. Review all scripts in `Scripts/prompts/`
2. Update or archive obsolete scripts
3. Test all updated scripts

### Phase 3: Documentation Review (LATER)
1. Review Task files
2. Update or archive outdated tasks
3. Clean up Archive strategy

### Phase 4: Final Cleanup (WHEN READY)
1. Review Config files
2. Review Templates
3. Test Sentinel validators

---

## Questions to Answer

1. **Chat Archives:** System-wide or user-specific?
2. **Templates:** System-wide or user-specific?
3. **Shell Config:** System-wide or user-specific?
4. **Audio/Conversion Scripts:** Keep or move to user workspace?

---

## Next Steps

**Immediate:**
- Review this audit with Len
- Prioritize which items to tackle first
- Create cleanup plan

**Goal:**
- Clean, minimal System/ folder
- Only portable, system-wide files
- Clear separation from user data

---

**Status:** 🔴 NEEDS ATTENTION
