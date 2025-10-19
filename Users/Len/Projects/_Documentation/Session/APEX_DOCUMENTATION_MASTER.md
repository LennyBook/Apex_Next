---
doc_type: session
topics: ['documentation', 'migration', 'tracking']
audience: both
status: active
---

# Apex Documentation Master Plan

**Created:** 16/10/2025  
**Purpose:** Master document for Apex documentation structure, migration, and network access setup  
**Status:** In Progress

---

## Table of Contents

1. [Documentation Structure](#documentation-structure)
2. [Migration Plan](#migration-plan)
3. [Network Access Setup](#network-access-setup)
4. [Jana's Windows Setup](#janas-windows-setup)
5. [Implementation Status](#implementation-status)

---

## Documentation Structure

### Final Structure

```
/Apex_Next/Projects/
├── _Documentation/
│   ├── Apex_System/          # For developers (Len)
│   │   ├── APEX_STRUCTURE_GUIDE.md
│   │   ├── CONTEXT_MANAGEMENT_SYSTEM.md
│   │   ├── NAMING_CONVENTIONS.md
│   │   ├── Structure_Guide.md
│   │   └── SYSTEM_CLARIFICATION_2025-10-12.md
│   │
│   ├── Apex_User/            # For users (Jana)
│   │   ├── Getting_Started.md
│   │   ├── Working_With_AI.md
│   │   ├── Obsidian_Basics.md
│   │   └── FAQ.md
│   │
│   ├── Tools/                # Tool configuration
│   │   ├── Obsidian_Configuration_Guide.md
│   │   ├── Obsidian_Setup_Reference.md
│   │   ├── OBSIDIAN_BASES_COMPLETE_PLAN.md
│   │   ├── OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md
│   │   ├── OBSIDIAN_SETUP_PLAN_2025-10-12.md
│   │   ├── Windows_Obsidian_Setup.md
│   │   ├── Network_Access_Guide.md
│   │   └── Syncthing_Setup.md
│   │
│   ├── Session/              # AI handoffs
│   │   ├── COMMIT_CONTEXT.md
│   │   ├── NEXT_ACTION.md
│   │   └── WINDSURF_RECOVERY_GUIDE.md
│   │
│   └── Migration/            # Track data migration
│       ├── Migration_Status.md
│       ├── Old_Apex_Inventory.md
│       └── Downloads_Inventory.md
│
├── Consulting/
├── Games/
├── Home/
└── Writing/
```

### Why This Structure

**All documentation accessible from Obsidian:**
- ✅ Can search all docs with Obsidian search
- ✅ Can use Bases to organize/filter
- ✅ Can link between docs
- ✅ Single source of truth

**Clear audience separation:**
- `Apex_System/` = Developer docs (technical, detailed)
- `Apex_User/` = User docs (simple, clear)
- `Tools/` = Configuration (both audiences)
- `Session/` = AI workflow (Len only)
- `Migration/` = Tracking (Len only)

**Syncs to Jana's Windows:**
- Everything in `Projects/` syncs via Syncthing
- She sees same structure
- She can ignore `Apex_System/` and `Session/`
- She focuses on `Apex_User/` and her projects

---

## Migration Plan

### Phase 1: Create Structure ✅ DONE

```bash
cd /Users/len/Apex_Next/Projects
mkdir -p _Documentation/{Apex_System,Apex_User,Tools,Session,Migration}
```

### Phase 2: Move Session Documents (In Progress)

**From `/Apex_Next/` root to `_Documentation/Session/`:**
- [ ] COMMIT_CONTEXT.md
- [ ] NEXT_ACTION.md
- [ ] WINDSURF_RECOVERY_GUIDE.md
- [ ] DOCUMENTATION_STRUCTURE_PROPOSAL.md (archive)
- [ ] DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md (archive)

### Phase 3: Move System Documents

**From `/System/Documentation/` to `_Documentation/Apex_System/`:**
- [ ] APEX_STRUCTURE_GUIDE.md
- [ ] CONTEXT_MANAGEMENT_SYSTEM.md
- [ ] NAMING_CONVENTIONS.md
- [ ] Structure_Guide.md
- [ ] SYSTEM_CLARIFICATION_2025-10-12.md
- [ ] KNOWLEDGE_PERSISTENCE_PROTOCOL.md
- [ ] TASK_MANAGEMENT_ANALYSIS_2025-10-14.md

### Phase 4: Move Tool Documents

**From `/System/Documentation/` to `_Documentation/Tools/`:**
- [ ] Obsidian_Configuration_Guide.md
- [ ] Obsidian_Setup_Reference.md
- [ ] OBSIDIAN_BASES_COMPLETE_PLAN.md
- [ ] OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md
- [ ] OBSIDIAN_SETUP_PLAN_2025-10-12.md
- [ ] Setup_Status.md

### Phase 5: Archive Old Documentation

**Keep in `/System/Documentation/` but mark as archived:**
- [ ] APEX_KNOWLEDGE_BASE.md (superseded by new structure)
- [ ] Empty subfolders (Guides/, Historical/, etc.)

### Phase 6: Update References

**Files that reference old paths:**
- [ ] Scripts in `/System/Scripts/prompts/`
- [ ] AI session start prompts
- [ ] Links in moved documentation

### Phase 7: Create New User Documentation

**New files in `_Documentation/Apex_User/`:**
- [ ] Getting_Started.md
- [ ] Working_With_AI.md
- [ ] Obsidian_Basics.md
- [ ] FAQ.md

### Phase 8: Create Network Setup Documentation

**New files in `_Documentation/Tools/`:**
- [ ] Windows_Obsidian_Setup.md
- [ ] Network_Access_Guide.md
- [ ] Syncthing_Setup.md

### Phase 9: Create Migration Tracking

**New files in `_Documentation/Migration/`:**
- [ ] Migration_Status.md
- [ ] Old_Apex_Inventory.md
- [ ] Downloads_Inventory.md

---

## Network Access Setup

### Testing Environment

**Hardware:**
- Mac: Len's primary machine (macOS)
- Windows 11 PC: Test machine for Jana's setup

**Goal:**
- Access Apex from Windows
- Test sync reliability
- Document setup process
- Create guide for Jana

### Recommended: Syncthing

**Why Syncthing:**
- ✅ Works offline (local files on both machines)
- ✅ Fast (no network lag when working)
- ✅ Automatic sync (when both online)
- ✅ Conflict resolution (if both edit same file)
- ✅ Free and open source
- ✅ Cross-platform (Mac + Windows)

**How it works:**
1. Install Syncthing on Mac and Windows
2. Configure folder to sync: `/Users/len/Apex_Next/Projects/`
3. Both machines have local copy
4. Changes sync automatically when online
5. Works offline, syncs when reconnected

### Setup Process (To Test on Windows 11 PC)

**Step 1: Install Syncthing on Mac**
```bash
brew install syncthing
brew services start syncthing
# Opens web UI at http://localhost:8384
```

**Step 2: Install Syncthing on Windows 11**
- Download from https://syncthing.net/
- Install and run
- Opens web UI at http://localhost:8384

**Step 3: Connect Devices**
1. On Mac: Add Windows device (use device ID)
2. On Windows: Accept connection from Mac
3. Verify devices are connected

**Step 4: Share Folder**
1. On Mac: Add folder `/Users/len/Apex_Next/Projects/`
2. Share with Windows device
3. On Windows: Accept folder share
4. Choose local path (e.g., `C:\Users\Jana\Apex_Projects\`)

**Step 5: Wait for Initial Sync**
- First sync takes time (all files transfer)
- Watch progress in web UI
- Verify files appear on Windows

**Step 6: Test Obsidian on Windows**
1. Install Obsidian on Windows
2. Open vault from synced folder
3. Verify all files visible
4. Test editing a file
5. Verify change syncs to Mac

**Step 7: Test Conflict Resolution**
1. Edit same file on both machines (offline)
2. Reconnect to network
3. Syncthing creates conflict file
4. Manually resolve conflict
5. Document process for Jana

**Step 8: Document Everything**
- Create step-by-step guide
- Screenshot each step
- Note any issues encountered
- Create troubleshooting section

---

## Jana's Windows Setup

### Prerequisites

**Software to install:**
1. Syncthing (for file sync)
2. Obsidian (for vault access)
3. Git (optional - for version control)

### Setup Steps (After Testing)

**1. Install Syncthing**
- Follow tested procedure
- Configure to start on boot
- Set up folder sync

**2. Install Obsidian**
- Download from https://obsidian.md/
- Install on Windows
- Open vault from synced folder

**3. Configure Obsidian**
- Settings sync automatically (`.obsidian/` folder)
- Verify plugins work:
  - Bases (when we set it up)
  - Other plugins as needed
- Disable Shell Commands (won't work on Windows without WSL)

**4. Test Basic Workflows**
- Open files
- Search
- Create notes
- Use templates
- Navigate between projects

**5. Test Advanced Features**
- Bases (when implemented)
- Links between files
- Embedded images
- PDF exports

### Shell Commands on Windows

**Problem:** Bash scripts won't work on Windows

**Solutions:**
1. **WSL (Windows Subsystem for Linux):**
   - Install WSL on Windows
   - Scripts work unchanged
   - More complex setup

2. **Disable for Jana:**
   - She doesn't need to run scripts
   - She views/edits content
   - Len runs scripts on Mac
   - **Recommended initially**

3. **PowerShell versions (future):**
   - Rewrite scripts in PowerShell
   - Maintain two versions
   - Only if Jana needs automation

### Documentation for Jana

**Critical docs to create:**

**1. Working_With_AI.md**
- What AI can do
- How to ask good questions
- Common workflows
- Safety guidelines
- Examples

**2. Getting_Started.md**
- What is Apex
- How projects are organized
- Basic workflows
- Where to find help

**3. Windows_Obsidian_Setup.md**
- Install Syncthing
- Install Obsidian
- Open vault
- Verify everything works
- Troubleshooting

**4. Obsidian_Basics.md**
- Navigation
- Search
- Creating notes
- Using templates
- Links and embeds

---

## Implementation Status

### Completed
- ✅ Created documentation structure plan
- ✅ Identified all docs to migrate
- ✅ Planned network access approach
- ✅ Created this master document
- ✅ Created folder structure (Apex_System, Apex_User, Tools, Session, Migration)
- ✅ Moved session documents (COMMIT_CONTEXT, NEXT_ACTION, recovery guides)
- ✅ Moved system documents (7 files from /System/Documentation/)
- ✅ Moved tool documents (6 files from /System/Documentation/)
- ✅ Git commit with preserved file history

### In Progress
- 🔄 Updating references in scripts (next step)

### To Do
- ⏳ Create user documentation (Getting_Started, Working_With_AI)
- ⏳ Create network setup docs (Syncthing, Windows setup)
- ⏳ Create migration tracking (Migration_Status.md)
- ⏳ Test Syncthing on Windows 11 PC
- ⏳ Setup Jana's Windows access
- ⏳ Setup Bases for documentation

### Blocked/Waiting
- ⏸️ Old Apex data migration (separate effort)
- ⏸️ Downloads folder processing (separate effort)

---

## Next Steps

### Immediate (This Session)
1. Create folder structure
2. Move session documents
3. Move system documents
4. Move tool documents
5. Update git to track moves
6. Commit with detailed message

### Soon (Next Session)
1. Update references in scripts
2. Create Migration_Status.md
3. Inventory old Apex data
4. Create user documentation (Getting_Started, Working_With_AI)

### Later (Future Sessions)
1. Test Syncthing on Windows 11 PC
2. Create network setup documentation
3. Setup Jana's Windows access
4. Setup Bases for documentation
5. Complete old Apex migration

---

## Notes

### Design Decisions

**Why move docs into Projects:**
- Single source of truth
- Accessible from Obsidian
- Searchable with Bases
- Syncs to Jana's Windows
- Usability > theoretical portability

**Why Syncthing over SMB:**
- Works offline
- Fast (local files)
- Automatic sync
- Conflict resolution
- No dependency on Mac being on

**Why disable Shell Commands for Jana:**
- She's new to AI (learning curve)
- She doesn't need automation yet
- Bash scripts won't work on Windows
- Keep her setup simple initially

### Future Considerations

**When old Apex data is migrated:**
- May need to reorganize some docs
- May discover missing documentation
- May need to merge duplicate docs

**When Jana is comfortable:**
- Can enable more features
- Can teach her Shell Commands (via WSL)
- Can give her more automation

**When Bases is setup:**
- Add YAML properties to all docs
- Create filtered views
- Enable advanced search

---

**This document tracks the entire documentation reorganization effort.**
**Update status as work progresses.**
