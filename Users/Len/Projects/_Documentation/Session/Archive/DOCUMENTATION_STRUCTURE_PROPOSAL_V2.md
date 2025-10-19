---
doc_type: session
topics: ['documentation', 'organization', 'proposal', 'network-access']
audience: both
status: archived
archived_date: 2025-10-16
finalized_as: DOCUMENTATION_STRATEGY.md
---

# Documentation Structure Proposal V2

**Created:** 16/10/2025  
**Updated:** After discussion about Jana's Windows access and data migration  
**Purpose:** Clarify where documentation lives and how to access it from Obsidian

---

## Updated Context

### Key Facts
1. **Lots of data still to migrate:**
   - `/Users/len/Apex/*` (old Apex)
   - `/Users/len/Downloads/To Bring into Apex Next`
   - Other scattered locations
   - Apex_Next is NOT complete yet

2. **Jana's situation:**
   - Technical user (but new to AI)
   - Uses Windows
   - Needs to access YOUR Apex instance (not her own copy)
   - Network access likely (avoid multiple copies)

3. **Collaboration:**
   - You + AI only (no human collaborators on Apex itself)
   - Future project collaboration = GitHub (separate concern)
   - Jana needs templated Obsidian setup (modified from yours)

4. **Documentation needs:**
   - How to work with AI (critical for Jana)
   - How to use Apex system
   - How to access across network
   - Windows-specific setup

---

## Revised Recommendation

### Primary Structure: Move Docs INTO Projects

**Why this still makes sense:**
1. **Single source of truth** (one Apex instance, accessed by both)
2. **Obsidian can work over network** (SMB share, Syncthing, etc.)
3. **Documentation travels with the vault** (Jana sees same docs)
4. **Bases works for both users** (shared search/organization)

**Structure:**
```
/Apex_Next/Projects/
├── _Documentation/
│   ├── Apex_System/          # For you (developer docs)
│   ├── Apex_User/            # For Jana (how to USE Apex)
│   │   ├── Getting_Started.md
│   │   ├── Working_With_AI.md           # NEW: Critical for Jana
│   │   ├── Windows_Setup.md             # NEW: Network access
│   │   ├── Obsidian_Basics.md
│   │   └── FAQ.md
│   ├── Tools/                # Obsidian, Bases, Shell Commands
│   │   ├── Obsidian_Setup.md
│   │   ├── Network_Access.md            # NEW: SMB/Syncthing setup
│   │   └── Windows_Obsidian_Setup.md    # NEW: Jana's setup
│   ├── Session/              # AI handoffs (your workflow)
│   │   ├── COMMIT_CONTEXT.md
│   │   ├── NEXT_ACTION.md
│   │   └── Recovery_Guide.md
│   └── Migration/            # NEW: Track data migration
│       ├── Migration_Status.md
│       ├── Old_Apex_Inventory.md
│       └── Downloads_To_Process.md
├── Consulting/
├── Games/
├── Home/
└── Writing/
```

---

## Network Access Options for Jana

### Option 1: SMB Share (Simplest)

**Setup:**
1. Share `/Users/len/Apex_Next/Projects/` on your Mac
2. Jana mounts it on Windows: `\\MacName\Apex_Projects`
3. Jana opens Obsidian vault from network location

**Pros:**
- ✅ Simple setup (built into macOS/Windows)
- ✅ Single source of truth
- ✅ No sync conflicts
- ✅ Jana sees your updates immediately

**Cons:**
- ❌ Requires your Mac to be on
- ❌ Slower than local files
- ❌ Network interruptions = lost access

### Option 2: Syncthing (Better)

**Setup:**
1. Install Syncthing on both Mac and Windows
2. Sync `/Users/len/Apex_Next/Projects/` bidirectionally
3. Jana works on local copy, changes sync automatically

**Pros:**
- ✅ Works offline (local files)
- ✅ Fast (local access)
- ✅ Automatic sync when both online
- ✅ Conflict resolution built-in

**Cons:**
- ❌ More complex setup
- ❌ Potential sync conflicts (if both edit same file)
- ❌ Requires both machines to sync periodically

### Option 3: Git + Obsidian Git Plugin (Most Robust)

**Setup:**
1. Projects folder is already in git
2. Jana clones repo on Windows
3. Obsidian Git plugin auto-commits and syncs

**Pros:**
- ✅ Full version control
- ✅ Works offline
- ✅ Conflict resolution via git
- ✅ Can see who changed what

**Cons:**
- ❌ Jana needs to understand git basics
- ❌ More complex workflow
- ❌ Requires discipline (commit regularly)

### Recommendation: Start with Syncthing

**Why:**
- Works offline (Jana can work when your Mac is off)
- Fast (local files)
- Automatic sync (no manual commits)
- Conflict resolution (if you both edit same file)
- Easy to set up (one-time configuration)

**Fallback to SMB if:**
- Syncthing is too complex
- You rarely edit same files
- Jana only needs read access

---

## Jana's Documentation Needs

### Critical: Working With AI

**File:** `_Documentation/Apex_User/Working_With_AI.md`

**Contents:**
1. **What AI Can Do:**
   - Answer questions about files
   - Make code changes
   - Create documents
   - Search and organize

2. **How to Ask Good Questions:**
   - Be specific
   - Provide context
   - Show examples
   - Iterate on answers

3. **Common Workflows:**
   - "Update this client file with new session"
   - "Generate invoice for this client"
   - "Find all documents about X topic"
   - "Create new project from template"

4. **What AI Cannot Do:**
   - Read your mind
   - Access files outside vault
   - Remember previous conversations (without context)
   - Make decisions for you

5. **Safety:**
   - Always review AI changes before committing
   - AI can make mistakes
   - Keep backups (git does this)
   - Ask if unsure

### Critical: Windows Setup

**File:** `_Documentation/Tools/Windows_Obsidian_Setup.md`

**Contents:**
1. **Install Obsidian on Windows**
2. **Setup Syncthing** (or SMB share)
3. **Open vault from synced location**
4. **Install required plugins:**
   - Shell Commands (if scripts work on Windows)
   - Bases (when we set it up)
   - Obsidian Git (if using git sync)

5. **Configure Obsidian:**
   - Copy Len's settings (`.obsidian/` folder syncs)
   - Adjust paths if needed (Windows vs Mac)
   - Test that everything works

### Important: Getting Started

**File:** `_Documentation/Apex_User/Getting_Started.md`

**Contents:**
1. **What is Apex?**
   - Your project management system
   - Organized in Obsidian
   - Backed by git

2. **How Projects are Organized:**
   - Consulting, Games, Home, Writing
   - Each project has its own structure
   - Templates for consistency

3. **Basic Workflows:**
   - Creating a new project
   - Adding a session note
   - Finding information
   - Using templates

4. **Where to Find Help:**
   - Documentation folder
   - Ask Len
   - Ask AI (with examples)

---

## Migration Documentation

### Track What Needs Moving

**File:** `_Documentation/Migration/Migration_Status.md`

**Contents:**
```markdown
# Data Migration Status

## Sources to Process

### Old Apex (`/Users/len/Apex/*`)
- [ ] Project files
- [ ] Documentation
- [ ] Scripts
- [ ] Templates
- Status: Not started
- Priority: High

### Downloads Folder
- [ ] `/Users/len/Downloads/To Bring into Apex Next`
- Status: Not started
- Priority: Medium

### Other Locations
- [ ] [List other sources]
- Status: Unknown
- Priority: TBD

## Migration Process

1. **Inventory:** List all files in source
2. **Categorize:** Decide where each belongs
3. **Move:** Copy to new location
4. **Verify:** Check nothing broken
5. **Update:** Fix any references
6. **Delete:** Remove from old location

## Completed Migrations

- [Date] [What was moved] [Where it went]
```

This gives you a checklist to track progress.

---

## Obsidian Setup for Jana

### Approach: Template Her Setup from Yours

**What Gets Shared (via sync):**
- `.obsidian/` folder (settings, plugins, themes)
- All vault content (Projects, Documentation)
- Templates
- CSS snippets

**What Needs Customization:**
- Shell Commands paths (if different on Windows)
- Hotkeys (if she prefers different keys)
- Appearance (if she wants different theme)

### Implementation

**Step 1: Get Jana's Obsidian Working**
1. Install Obsidian on Windows
2. Setup sync (Syncthing recommended)
3. Open vault from synced location
4. Verify she sees everything you see

**Step 2: Test Basic Functionality**
1. Can she open files?
2. Can she search?
3. Can she create notes?
4. Can she use templates?

**Step 3: Test Advanced Features**
1. Do plugins work? (Bases, Shell Commands)
2. Do buttons work? (Shell Commands on Windows?)
3. Does CSS apply correctly?

**Step 4: Customize as Needed**
1. Adjust paths if Windows requires it
2. Disable features she doesn't need
3. Add documentation for her workflows

---

## Shell Commands on Windows

### Potential Issue

**Your scripts are bash (macOS/Linux):**
```bash
#!/bin/bash
cat << EOF
...
EOF
```

**Windows uses:**
- PowerShell (different syntax)
- CMD (even more different)
- WSL (Linux subsystem - could work!)

### Solutions

**Option 1: WSL (Windows Subsystem for Linux)**
- Install WSL on Jana's Windows
- Scripts run unchanged
- Shell Commands plugin calls WSL bash
- **Best compatibility**

**Option 2: PowerShell Versions**
- Rewrite scripts in PowerShell
- Maintain two versions (bash + PowerShell)
- **More work, better Windows integration**

**Option 3: Disable Shell Commands for Jana**
- She doesn't use scripts
- She uses Obsidian for viewing/editing only
- AI does the heavy lifting
- **Simplest for her**

### Recommendation: Option 3 Initially

**Why:**
- Jana is new to AI (learning curve already)
- She doesn't need to run scripts (you do that)
- She needs to VIEW and EDIT content
- Keep her setup simple

**Later:**
- If she wants scripts, add WSL
- If she wants automation, teach her
- If she's comfortable, give her more power

---

## Revised Implementation Plan

### Phase 1: Create Documentation Structure (Now)

```bash
cd /Users/len/Apex_Next/Projects
mkdir -p _Documentation/{Apex_System,Apex_User,Tools,Session,Migration}
```

### Phase 2: Move Existing Docs (This Session)

**To `_Documentation/Session/`:**
- Move `/Apex_Next/COMMIT_CONTEXT.md`
- Move `/Apex_Next/NEXT_ACTION.md`
- Move `/Apex_Next/WINDSURF_RECOVERY_GUIDE.md`
- Move `/Apex_Next/DOCUMENTATION_STRUCTURE_PROPOSAL.md` (this file)

**To `_Documentation/Apex_System/`:**
- Move from `/System/Documentation/`:
  - APEX_STRUCTURE_GUIDE.md
  - CONTEXT_MANAGEMENT_SYSTEM.md
  - NAMING_CONVENTIONS.md
  - Structure_Guide.md
  - SYSTEM_CLARIFICATION_2025-10-12.md

**To `_Documentation/Tools/`:**
- Move from `/System/Documentation/`:
  - Obsidian_Configuration_Guide.md
  - Obsidian_Setup_Reference.md
  - OBSIDIAN_BASES_COMPLETE_PLAN.md
  - OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md
  - OBSIDIAN_SETUP_PLAN_2025-10-12.md

### Phase 3: Create User Documentation (Next Session)

**New files in `_Documentation/Apex_User/`:**
- `Getting_Started.md` - Overview of Apex
- `Working_With_AI.md` - How to use AI effectively
- `Obsidian_Basics.md` - Obsidian fundamentals
- `FAQ.md` - Common questions

**New files in `_Documentation/Tools/`:**
- `Windows_Obsidian_Setup.md` - Jana's setup guide
- `Network_Access.md` - Syncthing/SMB setup
- `Syncthing_Setup.md` - Step-by-step sync setup

### Phase 4: Create Migration Tracking (Next Session)

**New files in `_Documentation/Migration/`:**
- `Migration_Status.md` - Checklist of what to move
- `Old_Apex_Inventory.md` - What's in old Apex
- `Downloads_Inventory.md` - What's in Downloads folder

### Phase 5: Update References (After Move)

**Files that reference old paths:**
- Scripts in `/System/Scripts/prompts/`
- AI session start prompts
- Links in existing documentation

### Phase 6: Setup Jana's Access (Future)

1. Choose sync method (Syncthing recommended)
2. Install and configure
3. Test from Windows
4. Create her user documentation
5. Walk her through setup

---

## Questions for You

### Immediate Decisions

1. **Approve moving docs into `Projects/_Documentation/`?** (Yes/No)
2. **Do it now or wait until after more data migration?** (Now/Later)
3. **Which sync method for Jana?** (Syncthing/SMB/Git)

### Documentation Priorities

4. **What should Jana's first doc be?** (Working_With_AI? Getting_Started?)
5. **Does she need script access or just viewing/editing?** (Scripts/View-only)
6. **Any specific workflows she'll use?** (So we can document them)

### Migration Planning

7. **Should we inventory old Apex before moving docs?** (To avoid re-organizing later)
8. **Priority for data migration?** (Docs first? Projects first? All together?)

---

## Recommendation Summary

**Do NOW:**
1. ✅ Create `_Documentation/` structure
2. ✅ Move session docs (COMMIT_CONTEXT, NEXT_ACTION, etc.)
3. ✅ Move existing system docs from `/System/Documentation/`
4. ✅ Update references in scripts

**Do NEXT SESSION:**
1. Create Jana's user documentation (Working_With_AI, Getting_Started)
2. Create migration tracking (inventory old Apex)
3. Plan network access (Syncthing setup)

**Do LATER:**
1. Complete data migration (old Apex → Apex_Next)
2. Setup Jana's Windows access
3. Setup Bases for documentation
4. Template her Obsidian config

---

**Your call:** Should we start moving docs now, or wait until you've inventoried old Apex to avoid re-organizing later?
