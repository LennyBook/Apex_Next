---
doc_type: task
status: active
priority: critical
topics: [priorities, roadmap, immediate-work, system-cleanup, consulting]
created: 2025-10-24
updated: 2025-10-24
audience: ai
---

# Apex Priorities - 2025-10-24

**Purpose:** Consolidated priority list for session planning
**Last Updated:** 2025-10-24
**Current Status:** VS Code setup complete, ready for focused work

---

## 🎯 IMMEDIATE PRIORITIES (This Week)

### **1. CONSULTING: Invoice System - Operationalize**
**Status:** 40% complete, needs testing and generalization
**Effort:** 6-8 hours

#### 1a. Create New Invoices
- [ ] Test invoice generator with Bronwyn's real work sessions
- [ ] Generate outstanding invoices from Bronwyn (Oct-Oct bundles if needed)
- [ ] Create invoices for Tim (1.75 hours outstanding)
- [ ] Test with Elizabeth and other clients (once dashboards ready)

**Files:**
- `Projects/Consulting/Scripts/generate_invoice.py` - invoice generator
- `Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md` - template
- `Projects/Consulting/Consulting_Dashboard.md` - analytics

#### 1b. Process Historical Invoices
- [ ] Locate Year.rtf files (bundled historical invoices)
- [ ] Run conversion script to extract .json for Obsidian Bases
- [ ] Verify dataview queries work with extracted data
- [ ] Update consulting_dashboard.md analytics

**Related:**
- Conversion script location: TBD (find in Consulting/Scripts)
- Bases setup: See `System/Tasks/Active/obsidian_bases_plan.md`

#### 1c. Formalize Bronwyn Dashboard as Template
- [ ] Document what's working (buttons, sections, layout)
- [ ] What's specifically Bronwyn (her timezones, DST schedule, specific tasks)
- [ ] What's template for other clients (structure, action buttons, invoice workflow)
- [ ] Create standard client dashboard template
- [ ] Test: Can we apply it to Tim, Elizabeth without modification?

**Key Question:** What should live in Master Consulting Dashboard vs. Individual Client Dashboards?

---

### **2. SYSTEM: Formalize Session Management**
**Status:** Partially implemented, needs documentation and testing
**Effort:** 3-4 hours

- [ ] Document: How to start a session
  - Current: Open chat, I read NEXT_ACTION.md + git log
  - Needed: Explicit protocol, quick reference
- [ ] Document: How to end a session
  - Update task files
  - Commit to git
  - Update NEXT_ACTION.md for next session
- [ ] Create: Session Start Checklist (for quick reference)
- [ ] Create: Session End Checklist (for consistency)
- [ ] Test: Full session workflow (start → work → end)

**Files to update:**
- `System/Context/Session_Protocol.md` - formalize procedures
- `System/Tasks/Active/NEXT_ACTION.md` - make this the single entry point

---

### **3. SYSTEM: Create Index & Stop Building More**
**Status:** Planned, not started
**Effort:** 4-6 hours

- [ ] Create QUICK_INDEX.md (master entry point)
  - What's active (pick one to work on)
  - What's planned (future work)
  - What's decided not to do (see DECISIONS.md)
  - Recent breadcrumbs (git + session history)

- [ ] Create DOCUMENTATION_INDEX.md
  - All 34 System/Documentation files listed
  - Purpose of each
  - When to use
  - Link to file

- [ ] Add pre-commit hook check #14
  - Enforce: When creating new .md file, must check index first
  - Prevent: Duplicate documentation

- [ ] Audit System/Documentation
  - Which files are actually used?
  - Which are obsolete/superseded?
  - Consolidate duplicates
  - Archive what's not needed

---

## 📋 HIGH PRIORITY (Week 2)

### **4. SYSTEM: Complete File & Config Audit**
**Status:** Not started
**Effort:** 6-8 hours

#### 4a. System Files Audit
- [ ] Inventory all files in `/System/Config/`
- [ ] Inventory all files in `/System/Scripts/`
- [ ] Inventory all files in `/System/Templates/`
- [ ] Decide: Keep, Archive, or Delete each
- [ ] Archive obsolete files (don't delete, preserve in git history)
- [ ] Document purpose of each file that stays

**Key files to check:**
- All shell scripts - are they used? Working?
- Config files - redundant?
- Templates - do we use them?

#### 4b. VS Code & Claude Configuration
- [ ] Review settings.json for completeness
- [ ] Add model selection strategy to comments
- [ ] Document which plugins are essential vs. optional
- [ ] Test: Can we switch models per task easily?
- [ ] Document: When to use Haiku vs. Sonnet vs. Opus

**Settings to organize:**
- Python configuration (linting, formatting)
- Git/GitLens configuration
- Editor settings
- Claude Code settings (model selection)
- Plugin configuration (which ones matter?)

#### 4c. Archive Strategy
- [ ] Create `/System/Archive/` folder
- [ ] Move obsolete files there
- [ ] Document why each was archived
- [ ] Commit as single "archive cleanup" commit

---

### **5. PROJECTS: Generalize Client Dashboards**
**Status:** Bronwyn template working, Tim/Elizabeth pending
**Effort:** 4-6 hours

- [ ] Create standard Client Dashboard Template
  - Based on Bronwyn's structure
  - Generalize for any client
  - What's client-specific vs. standard?

- [ ] Create standard Client Profile Template
  - Client info (name, timezone, contact)
  - Rate, payment terms
  - Project history

- [ ] Audit: What other projects need dashboards?
  - Consulting project itself (master view)
  - Games project (DSNNW, FPP)
  - Writing project
  - Website project

- [ ] Create: Master Consulting Dashboard
  - Query: All clients across all files
  - This month: Hours + revenue
  - Outstanding invoices
  - Next appointments

---

### **6. SYSTEM: Documentation Organization**
**Status:** Fragmented (34 files), no index
**Effort:** 8-10 hours (Dedicated session)

**This deserves its own session day.** See `System/Documentation/Documentation_Audit_Session_Plan.md`

- [ ] Catalog all 34 documentation files
- [ ] Group by category (Consulting, System, Workflow, Reference, etc.)
- [ ] Identify duplicates or overlap
- [ ] Consolidate where possible
- [ ] Create master index
- [ ] Archive superseded files

---

## 🔮 MEDIUM PRIORITY (Week 3-4)

### **7. DATA: Onboard Historical Data**
**Status:** Files exist but not in Apex system
**Effort:** 6-10 hours

#### 7a. Historical Invoices
- [ ] Find and locate Year.rtf files (2024, 2023, etc.)
- [ ] Convert to .json for Obsidian Bases
- [ ] Test dataview analytics queries
- [ ] Populate consulting_dashboard.md with lifetime earnings

#### 7b. Other Project Data
- [ ] Identify what exists outside Apex_Next
  - Old Apex folder
  - Scattered documents
  - Email/chat archives
- [ ] Audit: Is it valuable? Does it fit in Apex?
- [ ] Decide: Keep, Archive, or Discard
- [ ] Plan migration strategy

---

### **8. SYSTEM: Chat Archive & Mining Strategy**
**Status:** Windsurf chats extracted, not indexed or mined
**Effort:** 4-6 hours planning + ongoing mining

- [ ] Index Windsurf chats (18 extracted, need cataloging)
  - Topics: intelligence-system, consulting, obsidian, dashboard
  - Date range: What period covered?
  - Link to Users/Len/Session_History/ extraction location

- [ ] Index Grok chats (pending extraction)
  - Similar cataloging

- [ ] Plan: Mining strategy
  - When to reference old chats?
  - How to extract insights?
  - Where to store findings?

- [ ] Create: MINING_GUIDE.md
  - How to use chat archives for learning
  - Pattern recognition examples
  - Decision history from chats

---

### **9. PROJECTS: Standard Project Template**
**Status:** Designed but not formalized
**Effort:** 4-6 hours

- [ ] Design: Standard Project Structure
  - Based on Consulting project template
  - Adapted for different project types (Games, Writing, Website)
  - What's always needed? What's project-specific?

- [ ] Create: Project_Template/ folder
  - Dashboard template
  - Tasks template
  - Context folder structure
  - Scripts folder structure

- [ ] Apply to: Games project (DSNNW)
  - Use template to set up
  - Document what needed customization
  - Refine template based on learning

- [ ] Apply to: Writing project
  - Use template
  - Document what needed customization

---

## 🤖 KNOWLEDGE MANAGEMENT (Ongoing)

### **10. MODEL SELECTION & CONTEXT STRATEGY**
**Status:** Identified but not documented
**Effort:** 2-3 hours

**What we know:**
- Session start: Use Haiku (fast, just reading files)
- Complex work: Use Sonnet (balanced)
- Research/analysis: Use Sonnet
- Debugging: Use Sonnet
- Simple edits: Use Haiku

**Needed:**
- [ ] Document model selection strategy
- [ ] Create CLAUDE_MODEL_GUIDE.md
- [ ] When to upgrade from Haiku to Sonnet?
- [ ] When to use Opus (if ever)?
- [ ] How to switch models mid-session?
- [ ] Token management per model

**Files to create:**
- `System/Documentation/CLAUDE_MODEL_STRATEGY.md`
- Update `settings.json` with comments explaining configuration

---

## ✅ COMPLETED (Recap)

**This Month (Oct 2025):**
- ✅ VS Code + Claude Code setup complete
- ✅ Windsurf chats extracted (18 files, 7MB)
- ✅ Bronwyn workflow template created
- ✅ Invoice generator working (HTML-based)
- ✅ Pre-commit hooks enhanced (14 checks)
- ✅ Git integration verified working
- ✅ Consulting dashboard analytics set up
- ✅ Migration from Windsurf complete

---

## 🚧 BLOCKERS

**None currently - ready to resume work**

---

## 📊 EFFORT ESTIMATES

| Priority | Area | Effort | Status |
|----------|------|--------|--------|
| **Immediate** | Consulting invoices | 6-8h | Ready to start |
| **Immediate** | Session formalization | 3-4h | Ready to start |
| **Immediate** | Index + stop building | 4-6h | Ready to start |
| **High** | File audit | 6-8h | Ready to plan |
| **High** | VS Code config | 2-3h | Ready to plan |
| **High** | Client templates | 4-6h | Ready to plan |
| **High** | Doc organization | 8-10h | Needs dedicated session |
| **Medium** | Historical data | 6-10h | Ready to plan |
| **Medium** | Chat mining | 4-6h | Ready to plan |
| **Medium** | Project templates | 4-6h | Ready to plan |
| **Ongoing** | Model strategy | 2-3h | Ready to start |

---

## 🎯 NEXT SESSION

**Recommend starting with:** Immediate Priority #1 (Consulting: Test invoice generator)

**Why:**
- Quick win (already 40% done)
- Generates actual value (invoices for clients)
- Tests the workflow (start → work → end → commit)
- Validates all systems are working

**Alternative:** If you want to establish foundation first, start with #2 or #3 (Session formalization + Index)

---

## 📝 HOW TO USE THIS FILE

**At session start:**
- Open this file
- Pick a priority (or let me suggest based on context)
- I load specific task file/documentation
- We work

**During session:**
- Update checkboxes as we complete items
- Add new sub-tasks if discovered
- Note blockers

**At session end:**
- Mark completed items
- Update NEXT_ACTION.md to point here
- Commit the changes

---

**This is your "pick something and go" file.**

**Status:** Ready for immediate work
**Last Session:** 2025-10-24 (today, VS Code setup)
**Next:** Choose a priority, let's go
