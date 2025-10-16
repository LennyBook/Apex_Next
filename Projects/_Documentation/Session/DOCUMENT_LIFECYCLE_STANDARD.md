---
doc_type: session
topics: [documentation, lifecycle, versioning, archival]
audience: both
status: complete
created: 2025-10-16
---

# Document Lifecycle Standard

**Created:** 16/10/2025  
**Purpose:** Prevent documentation sprawl by establishing clear lifecycle rules  
**Problem:** We keep creating STATUS, PLAN, PROPOSAL, STRATEGY docs without archiving old versions

---

## 🎯 The Problem

**We currently have:**
- `DOCUMENTATION_STRUCTURE_PROPOSAL.md` (superseded)
- `DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md` (superseded)
- `DOCUMENTATION_STRATEGY.md` (current)
- `Setup_Status.md` (Oct 4 - outdated)
- `CURRENT_STATUS_2025-10-16.md` (current)

**This creates:**
- Confusion (which is current?)
- Duplication (similar content)
- Sprawl (more files over time)
- Wasted effort (searching old docs)

---

## 📋 Document Types & Lifecycle

### 1. Living Documents (Always Current)

**Definition:** Single source of truth, continuously updated

**Examples:**
- `COMMIT_CONTEXT.md` - Ongoing log
- `NEXT_ACTION.md` - Current priorities
- `SESSION_WORKFLOW_COMPLETE.md` - Workflow reference
- `DOCUMENTATION_STRATEGY.md` - Current strategy

**Lifecycle:**
- ✅ Create once
- ✅ Update continuously
- ✅ Never archive (always current)
- ✅ Git history provides versioning

**Naming:**
- No dates in filename
- Descriptive name (e.g., `WORKFLOW_GUIDE.md`)
- Update "Last Updated" field in frontmatter

**Metadata:**
```yaml
---
doc_type: session
topics: [relevant, topics]
status: active  # Always "active"
last_updated: 2025-10-16
---
```

---

### 2. Snapshot Documents (Point-in-Time)

**Definition:** Captures state at specific moment, archived when superseded

**Examples:**
- `CURRENT_STATUS_2025-10-16.md` - System state snapshot
- `SYSTEM_CLARIFICATION_2025-10-12.md` - Decisions made
- `TASK_MANAGEMENT_ANALYSIS_2025-10-14.md` - Analysis results

**Lifecycle:**
- ✅ Create with date in filename
- ✅ Never update after creation
- ✅ Archive when superseded
- ✅ Keep for historical reference

**Naming:**
- **MUST include date:** `DOCUMENT_NAME_YYYY-MM-DD.md`
- Use ISO date format (YYYY-MM-DD)
- Descriptive name before date

**Metadata:**
```yaml
---
doc_type: session
topics: [relevant, topics]
status: archived  # When superseded
created: 2025-10-16
superseded_by: NEXT_STATUS_2025-10-23.md  # Optional
---
```

**When to Archive:**
- New snapshot created → Archive old one
- Move to `_Documentation/Session/Archive/` or `_Documentation/Apex_System/Historical/`
- Update status to "archived"
- Add `superseded_by` field

---

### 3. Proposal Documents (Temporary)

**Definition:** Explores options, becomes strategy or gets archived

**Examples:**
- `DOCUMENTATION_STRUCTURE_PROPOSAL.md` (V1)
- `DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md` (V2)
- `ORGANIZATION_PROPOSAL.md`

**Lifecycle:**
- ✅ Create during planning
- ✅ Iterate (V1, V2, V3)
- ✅ **Convert to STRATEGY when finalized**
- ✅ Archive all versions

**Naming:**
- `TOPIC_PROPOSAL.md` (first version)
- `TOPIC_PROPOSAL_V2.md` (iterations)
- OR `TOPIC_PROPOSAL_YYYY-MM-DD.md` (dated versions)

**Metadata:**
```yaml
---
doc_type: session
topics: [relevant, topics]
status: superseded  # When finalized
finalized_as: TOPIC_STRATEGY.md  # Link to final version
---
```

**When Finalized:**
1. Create `TOPIC_STRATEGY.md` (living document)
2. Archive all proposal versions
3. Update proposal status to "superseded"
4. Add `finalized_as` field

---

### 4. Plan Documents (Execution Tracking)

**Definition:** Tracks implementation of a strategy, archived when complete

**Examples:**
- `OBSIDIAN_BASES_COMPLETE_PLAN.md`
- `OBSIDIAN_SETUP_PLAN_2025-10-12.md`
- `Apex_Transition_Plan.md`

**Lifecycle:**
- ✅ Create from strategy
- ✅ Update as tasks complete
- ✅ Archive when fully implemented
- ✅ Keep for historical reference

**Naming:**
- `TOPIC_PLAN.md` (if ongoing)
- `TOPIC_PLAN_YYYY-MM-DD.md` (if dated)

**Metadata:**
```yaml
---
doc_type: session
topics: [relevant, topics]
status: active  # or "complete" when done
progress: 40%  # Optional
created: 2025-10-16
---
```

**When Complete:**
- Update status to "complete"
- Move to Archive/ or Historical/
- Link from strategy doc

---

## 🗂️ Archival Strategy

### When to Archive

**Archive when:**
- ✅ Superseded by newer version
- ✅ Plan completed
- ✅ Proposal finalized
- ✅ No longer relevant
- ✅ Historical reference only

**Don't archive:**
- ❌ Living documents (continuously updated)
- ❌ Current strategies
- ❌ Active plans
- ❌ Recent snapshots (keep last 2-3)

### Where to Archive

**Session Documents:**
- Create: `_Documentation/Session/Archive/`
- Move old proposals, old snapshots, completed plans

**System Documents:**
- Use existing: `_Documentation/Apex_System/Historical/`
- Move old system docs, transition plans

**Tool Documents:**
- Create: `_Documentation/Tools/Archive/`
- Move old setup plans, old configurations

### How to Archive

**Steps:**
1. Update document metadata:
   ```yaml
   status: archived
   archived_date: 2025-10-16
   superseded_by: NEW_DOCUMENT.md  # If applicable
   ```

2. Move to Archive folder:
   ```bash
   git mv DOCUMENT.md Archive/DOCUMENT.md
   ```

3. Update any links in other documents

4. Commit with message:
   ```
   Archive OLD_DOCUMENT.md (superseded by NEW_DOCUMENT.md)
   ```

---

## 📝 Standard Document Templates

### Living Document Template

```markdown
---
doc_type: [apex_system|apex_user|tool|session]
topics: [topic1, topic2]
audience: [developer|user|both|ai]
status: active
last_updated: YYYY-MM-DD
---

# Document Title

**Purpose:** What this document does  
**Last Updated:** DD/MM/YYYY  
**Status:** Active

---

## Content

[Always current content]

---

**Update this document continuously. Git history provides versioning.**
```

### Snapshot Document Template

```markdown
---
doc_type: session
topics: [status, snapshot]
audience: both
status: active  # Change to "archived" when superseded
created: YYYY-MM-DD
superseded_by:  # Add when archived
---

# Document Title - YYYY-MM-DD

**Date:** DD/MM/YYYY  
**Purpose:** Snapshot of [what] at this point in time  
**Status:** Current

---

## Content

[Point-in-time content - never update after creation]

---

**This is a snapshot. Do not update. Create new snapshot when needed.**
```

### Proposal Document Template

```markdown
---
doc_type: session
topics: [proposal, planning]
audience: both
status: active  # Change to "superseded" when finalized
created: YYYY-MM-DD
finalized_as:  # Add when finalized
---

# Topic Proposal [V2]

**Created:** DD/MM/YYYY  
**Purpose:** Explore options for [topic]  
**Status:** Under consideration

---

## Options

### Option A
[Details]

### Option B
[Details]

## Recommendation

[Which option and why]

---

**When finalized, create TOPIC_STRATEGY.md and archive this.**
```

### Plan Document Template

```markdown
---
doc_type: session
topics: [plan, implementation]
audience: both
status: active  # Change to "complete" when done
progress: 0%
created: YYYY-MM-DD
---

# Topic Implementation Plan

**Created:** DD/MM/YYYY  
**Purpose:** Execute [strategy]  
**Status:** In Progress (0%)

---

## Tasks

### Phase 1
- [ ] Task 1
- [ ] Task 2

### Phase 2
- [ ] Task 3

---

**Update progress as tasks complete. Archive when 100%.**
```

---

## 🎯 Applying This Standard

### Current Documentation Cleanup

**Session Documents:**

1. **DOCUMENTATION_STRUCTURE_PROPOSAL.md** → Archive
   - Status: superseded
   - Finalized as: DOCUMENTATION_STRATEGY.md

2. **DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md** → Archive
   - Status: superseded
   - Finalized as: DOCUMENTATION_STRATEGY.md

3. **DOCUMENTATION_STRATEGY.md** → Keep (Living)
   - Status: active
   - Type: Living document

4. **CURRENT_STATUS_2025-10-16.md** → Keep (Snapshot)
   - Status: active
   - Type: Snapshot
   - Archive when next snapshot created

5. **SESSION_WORKFLOW_COMPLETE.md** → Keep (Living)
   - Status: active
   - Type: Living document

**Tool Documents:**

1. **Setup_Status.md** → Archive or Update
   - Option A: Archive (superseded by CURRENT_STATUS_2025-10-16.md)
   - Option B: Convert to living document (always current)
   - Recommendation: Archive (use CURRENT_STATUS for snapshots)

2. **OBSIDIAN_BASES_COMPLETE_PLAN.md** → Keep (Plan)
   - Status: active
   - Type: Plan (track progress)

3. **OBSIDIAN_SETUP_PLAN_2025-10-12.md** → Archive when complete
   - Status: active (for now)
   - Type: Plan

---

## ✅ Decision Rules

### "Should I create a new document?"

**Ask:**
1. **Is there an existing living document?** → Update it, don't create new
2. **Is this a point-in-time snapshot?** → Create with date in filename
3. **Is this exploring options?** → Create proposal (will archive later)
4. **Is this tracking implementation?** → Create plan (will archive when complete)

**Examples:**

**❌ DON'T:**
- Create `DOCUMENTATION_STRATEGY_V2.md` → Update existing `DOCUMENTATION_STRATEGY.md`
- Create `CURRENT_STATUS.md` → Use dated filename `CURRENT_STATUS_YYYY-MM-DD.md`
- Create `NEW_PLAN.md` when old plan exists → Update old plan or archive it first

**✅ DO:**
- Update `DOCUMENTATION_STRATEGY.md` when strategy changes
- Create `CURRENT_STATUS_2025-10-23.md` when new snapshot needed
- Archive old proposals when finalized
- Archive old plans when complete

---

## 📊 Document Inventory

### Living Documents (Never Archive)
- `COMMIT_CONTEXT.md`
- `NEXT_ACTION.md`
- `SESSION_WORKFLOW_COMPLETE.md`
- `DOCUMENTATION_STRATEGY.md`
- `NAMING_CONVENTIONS.md`
- `CONTEXT_MANAGEMENT_SYSTEM.md`

### Snapshot Documents (Archive When Superseded)
- `CURRENT_STATUS_2025-10-16.md` (keep until next snapshot)
- `SYSTEM_CLARIFICATION_2025-10-12.md` (keep - historical decisions)
- `TASK_MANAGEMENT_ANALYSIS_2025-10-14.md` (keep - historical analysis)

### Proposal Documents (Archive When Finalized)
- `DOCUMENTATION_STRUCTURE_PROPOSAL.md` → **ARCHIVE NOW**
- `DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md` → **ARCHIVE NOW**
- `ORGANIZATION_PROPOSAL.md` (already in Reference/)

### Plan Documents (Archive When Complete)
- `OBSIDIAN_BASES_COMPLETE_PLAN.md` (active - 0% complete)
- `OBSIDIAN_SETUP_PLAN_2025-10-12.md` (active - partial)
- `Apex_Transition_Plan.md` (already in Historical/)

### To Archive Now
- `Setup_Status.md` (superseded by CURRENT_STATUS_2025-10-16.md)
- `DOCUMENTATION_STRUCTURE_PROPOSAL.md` (finalized as DOCUMENTATION_STRATEGY.md)
- `DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md` (finalized as DOCUMENTATION_STRATEGY.md)

---

## 🎯 Implementation

### Step 1: Create Archive Folders
```bash
mkdir -p /Users/len/Apex_Next/Projects/_Documentation/Session/Archive
mkdir -p /Users/len/Apex_Next/Projects/_Documentation/Tools/Archive
```

### Step 2: Archive Superseded Documents
```bash
# Move proposals (finalized as DOCUMENTATION_STRATEGY.md)
git mv Projects/_Documentation/Session/DOCUMENTATION_STRUCTURE_PROPOSAL.md \
       Projects/_Documentation/Session/Archive/

git mv Projects/_Documentation/Session/DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md \
       Projects/_Documentation/Session/Archive/

# Move old status (superseded by CURRENT_STATUS_2025-10-16.md)
git mv Projects/_Documentation/Tools/Setup_Status.md \
       Projects/_Documentation/Tools/Archive/
```

### Step 3: Update Metadata
Update archived files with:
```yaml
status: archived
archived_date: 2025-10-16
superseded_by: [new document]
```

### Step 4: Commit
```bash
git commit -m "Archive superseded documentation

Archived:
- DOCUMENTATION_STRUCTURE_PROPOSAL.md (finalized as DOCUMENTATION_STRATEGY.md)
- DOCUMENTATION_STRUCTURE_PROPOSAL_V2.md (finalized as DOCUMENTATION_STRATEGY.md)
- Setup_Status.md (superseded by CURRENT_STATUS_2025-10-16.md)

All archived documents moved to Archive/ folders.
Metadata updated with archived status and superseded_by links."
```

---

## 🔄 Ongoing Maintenance

### Monthly Review
- Check for documents with `status: active` that should be archived
- Archive completed plans
- Archive old snapshots (keep last 2-3)
- Update living documents

### When Creating New Documents
1. Check if living document exists → Update it
2. Use appropriate template
3. Include date in filename if snapshot/proposal/plan
4. Add proper metadata

### When Finalizing Proposals
1. Create strategy/guide document (living)
2. Archive all proposal versions
3. Update proposal metadata (status: superseded, finalized_as: ...)
4. Link from strategy doc

---

## ✅ Success Criteria

**System is working when:**
- ✅ No duplicate "current" documents
- ✅ Clear which docs are living vs. snapshot
- ✅ Old versions archived, not deleted
- ✅ Easy to find current information
- ✅ Historical context preserved
- ✅ No confusion about which doc to use

---

**This is a living document. Update as document management needs evolve.**
