---
doc_type: session
topics: [documentation, organization, metadata, findability]
audience: ai
status: complete
---

# Documentation Strategy

**Created:** 16/10/2025  
**Purpose:** Define where documentation lives and how to make it findable  
**Philosophy:** Location matters less than discoverability

---

## The Reality

### Current Situation

**Documentation is scattered:**
- `_Documentation/` - Apex system docs (53 files)
- `Consulting/` - Workflow guides, invoice docs, templates (20+ files)
- `Writing/DSNNW/` - Project-specific docs (7 files)
- `Games/` - Project hubs and tasks
- Root - Where AI often creates docs during work

**File types are ambiguous:**
- Everything is `.md` (markdown)
- No way to distinguish "documentation" from "document" by extension
- Only filename and content reveal purpose

**AI behavior:**
- Creates docs where we're working (contextual)
- Creates docs in root (when unclear where to put them)
- Doesn't know project structure without guidance

---

## The Core Question

**Should all documentation be centralized?**

### Centralized (_Documentation/)

**Pros:**
- ✅ Single place to look
- ✅ Easy to find Apex system docs
- ✅ Clear organization

**Cons:**
- ❌ Separates docs from projects
- ❌ Breaks "everything together" principle
- ❌ Harder to find project-specific docs
- ❌ Doesn't match how work happens

### Distributed (Per Project)

**Pros:**
- ✅ Everything together
- ✅ Docs live with what they document
- ✅ Natural organization
- ✅ Matches workflow

**Cons:**
- ❌ Harder to find all docs
- ❌ No single source of truth
- ❌ Risk of duplication

---

## Proposed Solution: Hybrid + Metadata

### Principle: "Location + Discoverability"

**Keep docs where they belong:**
- Apex system docs → `_Documentation/Apex_System/`
- Apex user docs → `_Documentation/Apex_User/`
- Tool docs → `_Documentation/Tools/`
- Project docs → Stay in project folders
- Session docs → `_Documentation/Session/`

**Make everything findable:**
- Use YAML frontmatter (metadata)
- Use Bases to search/filter
- Use consistent naming conventions
- Use tags for categorization

---

## Documentation Types & Locations

### 1. Apex System Documentation
**What:** How Apex itself works (for developers)  
**Location:** `_Documentation/Apex_System/`  
**Examples:**
- APEX_STRUCTURE_GUIDE.md
- CONTEXT_MANAGEMENT_SYSTEM.md
- NAMING_CONVENTIONS.md

**Metadata:**
```yaml
---
doc_type: apex_system
audience: developer
topics: [structure, context, naming]
status: complete
---
```

### 2. Apex User Documentation
**What:** How to USE Apex (for users like Jana)  
**Location:** `_Documentation/Apex_User/`  
**Examples:**
- Getting_Started.md
- Working_With_AI.md
- Quick_Start_Guide.md

**Metadata:**
```yaml
---
doc_type: apex_user
audience: user
topics: [getting-started, ai, basics]
status: complete
---
```

### 3. Tool Documentation
**What:** How tools are configured (Obsidian, Bases, etc.)  
**Location:** `_Documentation/Tools/`  
**Examples:**
- Obsidian_Configuration_Guide.md
- OBSIDIAN_BASES_COMPLETE_PLAN.md
- Windows_Obsidian_Setup.md

**Metadata:**
```yaml
---
doc_type: tool
audience: both
topics: [obsidian, bases, setup]
tool: obsidian
status: complete
---
```

### 4. Session Documentation
**What:** AI workflow and handoffs  
**Location:** `_Documentation/Session/`  
**Examples:**
- COMMIT_CONTEXT.md
- NEXT_ACTION.md
- WINDSURF_RECOVERY_GUIDE.md

**Metadata:**
```yaml
---
doc_type: session
audience: ai
topics: [workflow, recovery, handoff]
status: active
---
```

### 5. Project Documentation
**What:** How specific projects work  
**Location:** `Projects/[Project]/` (stays with project)  
**Examples:**
- `Consulting/Tasks_File_Structure_Guide.md`
- `Consulting/INVOICE_WORKFLOW_SYSTEM.md`
- `Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Workflow_Guide.md`
- `Writing/DSNNW/Documentation/DSNNW_STRUCTURE_ANALYSIS.md`

**Metadata:**
```yaml
---
doc_type: project
audience: project_team
topics: [workflow, structure, client]
project: consulting
client: bronwyn  # if applicable
status: complete
---
```

### 6. Reference Documentation
**What:** Historical data, earnings, strategies  
**Location:** `Projects/[Project]/Reference/`  
**Examples:**
- `Consulting/Reference/earnings_history.md`
- `Consulting/Reference/general_approach.md`

**Metadata:**
```yaml
---
doc_type: reference
audience: project_team
topics: [earnings, history, strategy]
project: consulting
status: archived
---
```

### 7. Templates
**What:** Reusable templates  
**Location:** `Projects/_Templates/` or `Projects/[Project]/Templates/`  
**Examples:**
- `Consulting/Templates/Client_File_Template.md`
- `Consulting/Clients/SESSION_TEMPLATE.md`

**Metadata:**
```yaml
---
doc_type: template
audience: user
topics: [client, session]
project: consulting
status: active
---
```

---

## Naming Conventions

### Documentation Files

**Pattern:** `[Type]_[Topic]_[Descriptor].md`

**Examples:**
- `INVOICE_WORKFLOW_SYSTEM.md` (system-level)
- `Tasks_File_Structure_Guide.md` (guide)
- `Bronwyn_Workflow_Guide.md` (client-specific)
- `BASES_SETUP_GUIDE.md` (setup guide)

**Indicators of documentation:**
- Contains "Guide", "System", "Workflow", "Strategy", "README"
- ALL_CAPS or Title_Case (not lowercase)
- Located in specific folders (Documentation/, Reference/, Templates/)

### Regular Documents

**Pattern:** `[entity]_[descriptor].md` or `_[special].md`

**Examples:**
- `Bronwyn_Fitzpatrick_Task_Dashboard.md` (task file)
- `invoice_tracker.md` (tracker)
- `_Hub.md` (hub file)
- `Tasks.md` (task list)

**Indicators of documents:**
- Lowercase or mixed case
- Specific entity names (client names, project names)
- Located in working folders (Clients/, Projects/)

---

## AI Guidelines for Creating Documentation

### When AI Creates Documentation

**1. Determine doc type first:**
- Is this about Apex system? → `_Documentation/Apex_System/`
- Is this about using Apex? → `_Documentation/Apex_User/`
- Is this about a tool? → `_Documentation/Tools/`
- Is this about a project? → `Projects/[Project]/`
- Is this a session handoff? → `_Documentation/Session/`

**2. Use proper naming:**
- Documentation = Title_Case or ALL_CAPS
- Include descriptor (Guide, System, Workflow, Strategy, README)
- Be specific (not just "Documentation.md")

**3. Add YAML frontmatter:**
```yaml
---
doc_type: [apex_system|apex_user|tool|session|project|reference|template]
audience: [developer|user|ai|project_team|both]
topics: [list, of, topics]
project: [project_name]  # if project-specific
status: [draft|review|complete|active|archived]
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

**4. Ask if location unclear:**
- "Should this go in _Documentation or stay in Consulting?"
- "Is this Apex system doc or project doc?"
- Don't guess - ask user

### When Working in a Project

**Default behavior:**
- Create docs IN the project folder
- Use project-appropriate naming
- Add metadata with project field
- Keep everything together

**Example:** Working in Consulting
- Create `Consulting/Invoice_Generation_Guide.md`
- NOT `_Documentation/Apex_System/Invoice_Generation_Guide.md`
- Unless it's about Apex's invoice system architecture

### When Creating Apex System Docs

**Only create in `_Documentation/Apex_System/` if:**
- Documenting Apex's internal structure
- Explaining how Apex systems work
- Developer-focused technical docs
- Cross-project architecture

**Example:** Context Management System
- `_Documentation/Apex_System/CONTEXT_MANAGEMENT_SYSTEM.md` ✅
- Explains how Apex loads context (system-level)

---

## Making Everything Findable with Bases

### Base: All Documentation

**Query:** All files with `doc_type` property

**Views:**
1. **By Type** - Group by doc_type
2. **By Project** - Group by project
3. **By Audience** - Group by audience
4. **By Status** - Group by status
5. **By Topic** - Filter by topics

**Result:** Can find any doc regardless of location

### Base: Project Documentation

**Query:** `doc_type = "project"` AND `project = "consulting"`

**Views:**
1. **By Client** - Group by client
2. **By Topic** - Group by topics
3. **Recent** - Sort by updated date

**Result:** All Consulting docs in one view

### Base: User Guides

**Query:** `audience = "user"` OR `audience = "both"`

**Views:**
1. **Getting Started** - Filter by topics: getting-started
2. **Tool Setup** - Filter by topics: setup
3. **Workflows** - Filter by topics: workflow

**Result:** Everything Jana needs to see

---

## Migration Strategy

### Phase 1: Add Metadata to Existing Docs ✅ PRIORITY

**Process:**
1. Identify all documentation files (by name patterns)
2. Add YAML frontmatter to each
3. Classify by doc_type, audience, topics
4. Add project field if project-specific

**Start with:**
- `_Documentation/` files (53 files)
- `Consulting/` guides and workflows (20+ files)
- `Writing/DSNNW/` docs (7 files)

### Phase 2: Setup Bases

**Create bases:**
1. All Documentation (master view)
2. Project Documentation (per project)
3. User Guides (for Jana)
4. Session Docs (for AI)

### Phase 3: Establish Conventions

**Document:**
1. Where to create new docs (this file)
2. How to name them (conventions above)
3. What metadata to add (templates above)
4. How to find them (Bases queries)

### Phase 4: Train AI

**Update session start prompts:**
- Load this strategy document
- Follow location rules
- Always add metadata
- Ask if unclear

---

## Decision Matrix: Where Does This Doc Go?

### Questions to Ask

**1. Is this about Apex itself?**
- YES → `_Documentation/Apex_System/` or `_Documentation/Apex_User/`
- NO → Continue to Q2

**2. Is this about a specific project?**
- YES → `Projects/[Project]/`
- NO → Continue to Q3

**3. Is this about a tool configuration?**
- YES → `_Documentation/Tools/`
- NO → Continue to Q4

**4. Is this a session handoff?**
- YES → `_Documentation/Session/`
- NO → Ask user

### Examples

**"How to generate invoices for Bronwyn"**
- Project-specific → `Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Workflow_Guide.md`

**"How Apex's invoice generation system works"**
- Apex system → `_Documentation/Apex_System/Invoice_System.md`

**"How to setup Obsidian on Windows"**
- Tool config → `_Documentation/Tools/Windows_Obsidian_Setup.md`

**"What we completed this session"**
- Session handoff → `_Documentation/Session/COMMIT_CONTEXT.md`

**"DSNNW game structure analysis"**
- Project-specific → `Writing/DSNNW/Documentation/DSNNW_STRUCTURE_ANALYSIS.md`

---

## Benefits of This Approach

### For Users (Len, Jana)

✅ **Docs live where they make sense**
- Project docs with projects
- System docs centralized
- Everything together

✅ **Can find anything via Bases**
- Search by topic
- Filter by project
- Group by type

✅ **Natural workflow**
- Work in project
- Create docs in project
- No context switching

### For AI

✅ **Clear rules**
- Decision matrix for location
- Naming conventions
- Metadata requirements

✅ **Contextual creation**
- Create docs where working
- Add proper metadata
- Ask if unclear

✅ **Findable for loading**
- Can query by metadata
- Can load project docs
- Can load system docs

### For System

✅ **Scalable**
- Works with any number of projects
- Works with any doc types
- Works with future additions

✅ **Maintainable**
- Metadata is source of truth
- Location is secondary
- Easy to reorganize if needed

✅ **Portable**
- Metadata travels with files
- Bases queries work anywhere
- Not dependent on folder structure

---

## Implementation Checklist

### Immediate (This Session)
- [x] Create this strategy document
- [ ] Add metadata to `_Documentation/` files
- [ ] Add metadata to `Consulting/` docs
- [ ] Add metadata to `Writing/DSNNW/` docs

### Soon (Next Session)
- [ ] Setup Bases for documentation
- [ ] Create base views (by type, project, audience)
- [ ] Test search/filter functionality
- [ ] Update AI session start prompts

### Later (Future Sessions)
- [ ] Add metadata to all remaining docs
- [ ] Create documentation templates (with metadata)
- [ ] Train Jana on finding docs via Bases
- [ ] Review and refine as needed

---

## Summary

**Key Principles:**

1. **Keep docs with projects** (natural organization)
2. **Centralize only system docs** (Apex-specific)
3. **Use metadata for discovery** (not location)
4. **Follow naming conventions** (clear indicators)
5. **AI asks if unclear** (don't guess)

**Result:**
- Documentation lives where it makes sense
- Everything is findable via Bases
- Natural workflow maintained
- Scalable and maintainable

**Next Step:**
Add YAML frontmatter to all existing documentation files so Bases can find them.
