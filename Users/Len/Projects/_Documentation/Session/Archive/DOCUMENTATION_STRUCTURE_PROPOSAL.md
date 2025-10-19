---
doc_type: session
topics: ['documentation', 'organization', 'proposal']
audience: both
status: archived
archived_date: 2025-10-16
finalized_as: DOCUMENTATION_STRATEGY.md
---

# Documentation Structure Proposal

**Created:** 16/10/2025  
**Purpose:** Clarify where documentation lives and how to access it from Obsidian

---

## Current Problem

### What's Wrong
1. **Apex documentation lives outside Obsidian's reach:**
   - `/Apex_Next/System/Documentation/` (NOT in Obsidian vault)
   - Obsidian vault = `/Apex_Next/Projects/` only
   - Cannot access Apex docs from within Obsidian

2. **Documentation is scattered:**
   - System docs: `/Apex_Next/System/Documentation/`
   - Project docs: `/Apex_Next/Projects/[Project]/`
   - Root docs: `/Apex_Next/` (COMMIT_CONTEXT.md, NEXT_ACTION.md, etc.)

3. **No unified search:**
   - Can't search all documentation from one place
   - Can't use Bases to organize/query docs
   - Can't link between Apex docs and Project docs

### Why This Happened
- **Design goal:** Keep Apex portable (separate from user's Projects)
- **Obsidian limitation:** Vault = one directory only
- **Result:** Documentation split across accessible/inaccessible locations

---

## Types of Documentation

### 1. Apex System Documentation (For Developers)
**Purpose:** How Apex itself works
**Audience:** You (Len), future Apex developers
**Examples:**
- APEX_STRUCTURE_GUIDE.md
- CONTEXT_MANAGEMENT_SYSTEM.md
- NAMING_CONVENTIONS.md
- SYSTEM_CLARIFICATION_2025-10-12.md

**Current location:** `/Apex_Next/System/Documentation/`
**Accessible from Obsidian:** ❌ NO

### 2. Apex User Documentation (For Users)
**Purpose:** How to USE Apex
**Audience:** Jana, future users
**Examples:**
- How to start a project
- How to use Obsidian with Apex
- How to run scripts
- How to organize files

**Current location:** Doesn't really exist yet (mixed with system docs)
**Accessible from Obsidian:** ❌ NO

### 3. Tool Documentation (Obsidian, etc.)
**Purpose:** How tools are configured
**Audience:** Both developers and users
**Examples:**
- Obsidian_Configuration_Guide.md
- Obsidian_Setup_Reference.md
- OBSIDIAN_BASES_COMPLETE_PLAN.md

**Current location:** `/Apex_Next/System/Documentation/`
**Accessible from Obsidian:** ❌ NO

### 4. Project Documentation
**Purpose:** How specific projects work
**Audience:** Project stakeholders
**Examples:**
- Bronwyn_Workflow_Guide.md
- Tasks_File_Structure_Guide.md
- Reminders_And_Dates_Guide.md

**Current location:** `/Apex_Next/Projects/[Project]/`
**Accessible from Obsidian:** ✅ YES

### 5. Session Documentation (Handoffs)
**Purpose:** AI session continuity
**Audience:** AI assistants, you
**Examples:**
- COMMIT_CONTEXT.md
- NEXT_ACTION.md
- WINDSURF_RECOVERY_GUIDE.md

**Current location:** `/Apex_Next/` (root)
**Accessible from Obsidian:** ❌ NO

---

## Proposed Solution

### Option 1: Move Documentation INTO Projects (Recommended)

**Structure:**
```
/Apex_Next/Projects/
├── .obsidian/                    # Obsidian config
├── _Documentation/               # NEW: All documentation here
│   ├── Apex_System/             # For developers
│   │   ├── Structure_Guide.md
│   │   ├── Context_Management.md
│   │   └── Naming_Conventions.md
│   ├── Apex_User/               # For users (Jana)
│   │   ├── Getting_Started.md
│   │   ├── Using_Obsidian.md
│   │   └── Running_Scripts.md
│   ├── Tools/                   # Tool configuration
│   │   ├── Obsidian_Setup.md
│   │   ├── Bases_Guide.md
│   │   └── Shell_Commands.md
│   └── Session/                 # AI handoffs
│       ├── COMMIT_CONTEXT.md
│       ├── NEXT_ACTION.md
│       └── Recovery_Guide.md
├── Consulting/
├── Games/
├── Home/
└── Writing/
```

**Advantages:**
- ✅ All docs accessible from Obsidian
- ✅ Can use Bases to search/organize
- ✅ Can link between docs
- ✅ Single source of truth
- ✅ Unified search

**Disadvantages:**
- ❌ Apex docs mixed with user projects
- ❌ Less portable (docs tied to Projects folder)
- ❌ AI needs to look in Projects for session docs

### Option 2: Symlink Documentation INTO Projects

**Structure:**
```
/Apex_Next/System/Documentation/  # Real location
/Apex_Next/Projects/_Documentation/ -> ../System/Documentation/  # Symlink
```

**Advantages:**
- ✅ Docs accessible from Obsidian (via symlink)
- ✅ Apex remains portable (docs stay in System/)
- ✅ Can use Bases to search/organize
- ✅ Single source of truth

**Disadvantages:**
- ❌ Symlinks can break
- ❌ Obsidian might not follow symlinks properly
- ❌ More complex setup

### Option 3: Dual Documentation (Separate User/Dev Docs)

**Structure:**
```
/Apex_Next/System/Documentation/  # Developer docs (outside Obsidian)
/Apex_Next/Projects/_Documentation/ # User docs (inside Obsidian)
```

**Advantages:**
- ✅ Clear separation (dev vs user)
- ✅ User docs accessible from Obsidian
- ✅ Apex remains portable
- ✅ Jana only sees what she needs

**Disadvantages:**
- ❌ Documentation split across two locations
- ❌ Risk of duplication/inconsistency
- ❌ Can't search all docs at once

---

## Recommendation: Option 1 (Move Everything)

### Why This is Best

**1. Obsidian is your primary interface:**
- You work in Obsidian daily
- You need to access docs while working
- Bases will be your search/organization tool

**2. Portability is less important than usability:**
- Apex is YOUR system (not a product for distribution)
- Jana will use YOUR Apex instance (not her own)
- If you ever need to share Apex, you can extract docs then

**3. Session docs belong with projects:**
- COMMIT_CONTEXT.md documents project work
- NEXT_ACTION.md is project-specific
- AI should look in Projects/ for context

**4. Unified search is critical:**
- Bases can index ALL documentation
- Search by keywords, tags, properties
- Link between Apex docs and project docs

### Implementation Plan

**Phase 1: Create Structure (5 min)**
```bash
cd /Users/len/Apex_Next/Projects
mkdir -p _Documentation/{Apex_System,Apex_User,Tools,Session}
```

**Phase 2: Move Existing Docs (10 min)**

**To `_Documentation/Apex_System/`:**
- APEX_STRUCTURE_GUIDE.md
- CONTEXT_MANAGEMENT_SYSTEM.md
- NAMING_CONVENTIONS.md
- SYSTEM_CLARIFICATION_2025-10-12.md
- Structure_Guide.md

**To `_Documentation/Tools/`:**
- Obsidian_Configuration_Guide.md
- Obsidian_Setup_Reference.md
- OBSIDIAN_BASES_COMPLETE_PLAN.md
- OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md
- OBSIDIAN_SETUP_PLAN_2025-10-12.md

**To `_Documentation/Session/`:**
- /Apex_Next/COMMIT_CONTEXT.md
- /Apex_Next/NEXT_ACTION.md
- /Apex_Next/WINDSURF_RECOVERY_GUIDE.md

**Phase 3: Create User Documentation (30 min)**

**New files in `_Documentation/Apex_User/`:**
- `Getting_Started.md` - How to use Apex
- `Project_Setup.md` - How to create new projects
- `Using_Obsidian.md` - Obsidian basics for Apex
- `Running_Scripts.md` - How to use Shell Commands
- `FAQ.md` - Common questions

**Phase 4: Update References (15 min)**
- Update scripts to look for docs in new location
- Update links in existing docs
- Update .gitignore if needed

**Phase 5: Setup Bases (Next session)**
- Create Documentation base
- Add properties (type, audience, topic, keywords)
- Create views (by type, by audience, by topic)
- Test search functionality

---

## Documentation Organization with Bases

### Properties for All Docs

**YAML frontmatter:**
```yaml
---
doc_type: [system|user|tool|project|session]
audience: [developer|user|both]
topics: [obsidian, scripting, workflow, etc.]
status: [draft|review|complete]
last_updated: YYYY-MM-DD
---
```

### Base Views

**1. By Audience:**
- Developer docs (for you)
- User docs (for Jana)
- Both (shared knowledge)

**2. By Type:**
- System documentation
- User guides
- Tool configuration
- Project documentation
- Session handoffs

**3. By Topic:**
- Obsidian
- Scripting
- Workflow
- Context management
- Recovery

**4. By Status:**
- Draft (needs work)
- Review (needs checking)
- Complete (ready to use)

### Search Capabilities

**With Bases you can:**
- "Show me all Obsidian documentation"
- "Show me user guides that need updating"
- "Show me session documentation for Consulting project"
- "Show me all docs about workflow"

---

## What Goes Where (After Reorganization)

### `_Documentation/Apex_System/` (For Developers)
- How Apex is structured
- How context management works
- Naming conventions
- System architecture
- Development guidelines

**Audience:** You, future Apex developers  
**Accessible from Obsidian:** ✅ YES

### `_Documentation/Apex_User/` (For Users)
- Getting started with Apex
- How to create projects
- How to use Obsidian
- How to run scripts
- FAQ and troubleshooting

**Audience:** Jana, future users  
**Accessible from Obsidian:** ✅ YES

### `_Documentation/Tools/` (For Both)
- Obsidian configuration
- Bases setup
- Shell Commands setup
- Plugin documentation
- Tool integrations

**Audience:** Both developers and users  
**Accessible from Obsidian:** ✅ YES

### `_Documentation/Session/` (For AI)
- COMMIT_CONTEXT.md (nuance layer)
- NEXT_ACTION.md (handoff file)
- Recovery guides
- Session protocols

**Audience:** AI assistants, you  
**Accessible from Obsidian:** ✅ YES

### `Projects/[Project]/` (Project-Specific)
- Workflow guides
- Client documentation
- Project-specific processes
- Templates

**Audience:** Project stakeholders  
**Accessible from Obsidian:** ✅ YES

---

## Migration Strategy

### Step 1: Create New Structure (Do First)
```bash
cd /Users/len/Apex_Next/Projects
mkdir -p _Documentation/{Apex_System,Apex_User,Tools,Session}
```

### Step 2: Move Files (Do Carefully)
- Move (don't copy) to avoid duplication
- Update git to track moves (preserves history)
- Test that nothing breaks

### Step 3: Update References
- Scripts that reference old paths
- Links in documentation
- AI session start prompts

### Step 4: Create User Docs (Do Gradually)
- Start with Getting_Started.md
- Add others as needed
- Get Jana's feedback

### Step 5: Setup Bases (Next Session)
- Add properties to all docs
- Create views
- Test search

---

## Addressing Your Concerns

### "Apex should be portable"
**Response:** Portability is less important than usability for YOUR system. If you ever need to share Apex:
1. Extract `_Documentation/Apex_System/` back to `System/Documentation/`
2. Keep `_Documentation/Apex_User/` in Projects (users need it there)
3. Package as needed

### "Jana needs user docs, not system docs"
**Response:** Separate folders solve this:
- `Apex_User/` = Jana's docs (simple, clear)
- `Apex_System/` = Your docs (technical, detailed)
- She can ignore `Apex_System/` folder

### "Documentation is in a mess"
**Response:** This reorganization fixes it:
- Clear categories (System, User, Tools, Session, Project)
- All accessible from Obsidian
- Searchable with Bases
- Proper organization

### "Need to search by keywords"
**Response:** Bases provides this:
- Add YAML properties (topics, keywords)
- Create filtered views
- Full-text search across all docs

---

## Next Steps

### Immediate (This Session)
1. ✅ Create this proposal (done)
2. Get your approval on Option 1
3. Create new folder structure
4. Move WINDSURF_RECOVERY_GUIDE.md to proper location

### Soon (Next Session)
1. Move all existing docs to new structure
2. Update references in scripts/docs
3. Add YAML frontmatter to all docs
4. Create Getting_Started.md for Jana

### Later (Future Session)
1. Setup Bases for documentation
2. Create views (by audience, type, topic)
3. Test search functionality
4. Get Jana's feedback on user docs

---

## Questions for You

1. **Do you approve Option 1** (move everything into Projects/_Documentation/)?
2. **Should we keep System/Documentation/** as a backup or delete it after moving?
3. **What user documentation does Jana need first?** (Getting Started? Obsidian basics?)
4. **Any other documentation categories** we're missing?

---

**Decision needed:** Approve this structure so we can start implementing it.
