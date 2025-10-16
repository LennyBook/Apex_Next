---
doc_type: apex_system
topics: ['knowledge', 'persistence', 'documentation']
audience: developer
status: complete
---

# Knowledge Persistence Protocol

**Date:** 14/10/2025 10:06 CEST  
**Purpose:** Define how AI captures and persists new learnings during sessions  
**Philosophy:** Update the right file at the right time, maintain single source of truth

---

## 🎯 The Problem

**During sessions, AI learns:**
- New information about Len (preferences, workflows, thinking patterns)
- Apex system changes (architecture decisions, new features)
- Project evolution (status updates, new approaches)
- Important decisions (why we chose X over Y)

**Without a protocol:**
- Knowledge stays in chat (lost when session ends)
- Same questions asked repeatedly
- Inconsistencies between files
- Context degrades over time

---

## 📋 Knowledge Update Protocol

### **When AI Learns Something New:**

**Step 1: Identify the Type**
- User preference/behavior → Update user files
- System architecture/decision → Update system files
- Project status/approach → Update project files
- Important decision → Update DECISIONS.md

**Step 2: Determine the Right File**
- Use the File Location Matrix (below)
- Update the canonical source
- Link from related files if needed

**Step 3: Update Immediately**
- Don't wait for session end
- Update as soon as learning occurs
- Announce the update to user

**Step 4: Confirm in Session Summary**
- List all knowledge updates in session summary
- User can review and correct if needed

---

## 📊 File Location Matrix

### **User-Related Knowledge**

| What You Learn | Update This File | Example |
|----------------|------------------|---------|
| Communication preference | `Users/Len/Voice/voice_profile.md` | "Len prefers terse responses" |
| Thinking pattern | `Users/Len/Voice/how_len_thinks.md` | "Len thinks in systems and patterns" |
| Work habit | `Users/Len/Len_Quick_Context.md` | "Len works 7am-3pm Slovakia time" |
| Tool preference | `Users/Len/Preferences.md` | "Len prefers Obsidian over notion" |
| Personal context | `Users/Len/Len_Quick_Context.md` | "Len lives in Slovakia, wife is Jana" |

### **System-Related Knowledge**

| What You Learn | Update This File | Example |
|----------------|------------------|---------|
| What Apex is/does | `System/Context/Apex_Overview.md` | "Apex now supports Obsidian Bases" |
| How AI should work | `System/Context/AI_Instructions.md` | "AI should commit frequently" |
| Session protocol change | `System/Context/Session_Protocol.md` | "New 3-level loading system" |
| Architecture decision | `DECISIONS.md` | "Why we chose Markdown over JSON" |
| File structure rule | `System/Documentation/File_Organization_Rules.md` | "User files must include username" |
| Naming convention | `System/Documentation/Naming_Conventions.md` | "Use snake_case for scripts" |

### **Project-Related Knowledge**

| What You Learn | Update This File | Example |
|----------------|------------------|---------|
| Project purpose/scope | `Projects/[Project]/Context/[Project]_Overview.md` | "Consulting now includes email automation" |
| Project status | `PROJECT_STATUS.md` | "Bronwyn workflow 100% complete" |
| Project approach | `Projects/[Project]/Context/[Project]_Overview.md` | "Invoice generation uses HTML → PDF" |
| Client preference | `Projects/Consulting/Clients/[Client]/[Client]_Profile.md` | "Bronwyn prefers Monday sessions" |

---

## 🔄 Update Workflow

### **Example 1: Learning User Preference**

**Scenario:** During session, Len says "I prefer you don't say 'Perfect!' - nothing is perfect"

**AI Actions:**
1. **Identify:** User communication preference
2. **Locate:** `Users/Len/Voice/voice_profile.md`
3. **Update:** Add to "Communication Preferences" section
   ```markdown
   ## Communication Preferences
   - Terse and direct responses
   - No acknowledgment phrases ("Perfect!", "Great!", etc.)
   - Nothing is perfect, everything is iterative
   ```
4. **Announce:** "Updated voice_profile.md with communication preference"
5. **Apply:** Immediately stop using "Perfect!" in responses

### **Example 2: Learning System Decision**

**Scenario:** We decide to use Markdown instead of JSON for context files

**AI Actions:**
1. **Identify:** Architecture decision
2. **Locate:** `DECISIONS.md`
3. **Update:** Add decision with rationale
   ```markdown
   ## Context Files: Markdown vs JSON
   **Date:** 14/10/2025
   **Decision:** Use Markdown for context files
   **Rationale:**
   - More readable and editable in Obsidian
   - Better for AI (natural language vs structured data)
   - Easier to maintain and version control
   **Impact:** All new context files in .md format
   ```
4. **Announce:** "Documented decision in DECISIONS.md"
5. **Apply:** Create all new context files as .md

### **Example 3: Learning Project Status**

**Scenario:** Bronwyn's workflow is now 100% complete

**AI Actions:**
1. **Identify:** Project status update
2. **Locate:** `PROJECT_STATUS.md` AND `Projects/Consulting/Context/Consulting_Overview.md`
3. **Update Both:**
   - PROJECT_STATUS.md: Update overall progress
   - Consulting_Overview.md: Update current status section
4. **Announce:** "Updated project status in 2 files"
5. **Apply:** Reflect completion in future responses

---

## 📝 Session Summary Requirements

### **Every session summary must include:**

**Knowledge Updates Section:**
```markdown
## 📚 Knowledge Updates

### User Files Updated:
- ✅ voice_profile.md: Added communication preference (no "Perfect!")
- ✅ Len_Quick_Context.md: Updated work hours

### System Files Updated:
- ✅ DECISIONS.md: Documented Markdown vs JSON decision
- ✅ Apex_Overview.md: Added Obsidian Bases to key components

### Project Files Updated:
- ✅ PROJECT_STATUS.md: Bronwyn workflow 100% complete
- ✅ Consulting_Overview.md: Updated current status

### New Files Created:
- ✅ System/Context/Apex_Overview.md
- ✅ Users/Len/Preferences.md
```

**User can review and request corrections if needed**

---

## 🎯 Single Source of Truth Principle

### **Each piece of knowledge has ONE canonical location:**

**Example: "Len prefers terse responses"**
- ✅ Canonical: `Users/Len/Voice/voice_profile.md`
- ❌ Don't duplicate in: Quick_Context.md, AI_Instructions.md, etc.
- ✅ Link if needed: "See voice_profile.md for communication preferences"

**Example: "Consulting uses invoice generation"**
- ✅ Canonical: `Projects/Consulting/Context/Consulting_Overview.md`
- ✅ Summary: `PROJECT_STATUS.md` (high-level status only)
- ❌ Don't duplicate details in multiple files

**Example: "Why we chose Markdown over JSON"**
- ✅ Canonical: `DECISIONS.md`
- ✅ Reference: `System/Context/Apex_Overview.md` ("Uses Markdown for human-readable files")
- ❌ Don't explain rationale in multiple places

---

## 🔍 Preventing Knowledge Loss

### **AI Checklist During Session:**

**When user shares new information:**
- [ ] Is this a preference? → Update user files
- [ ] Is this a decision? → Update DECISIONS.md
- [ ] Is this a system change? → Update system files
- [ ] Is this a project update? → Update project files
- [ ] Announce the update to user
- [ ] Apply the learning immediately

**At session end:**
- [ ] Review all knowledge updates
- [ ] Confirm in session summary
- [ ] Commit to git with clear message
- [ ] User can review and correct

---

## 📋 File Organization Rules (To Prevent Fragmentation)

### **Rule 1: User Files Must Include Username**

**Correct:**
- `Users/Len/Len_Quick_Context.md`
- `Users/Len/Len_Preferences.md`
- `Users/Len/Voice/voice_profile.md` (exception: in Voice/ folder, ownership clear)

**Incorrect:**
- `Users/Len/Quick_Context.md` (ambiguous if multiple users)
- `Users/Len/Preferences.md` (whose preferences?)

**Rationale:** When wife uses Apex, she'll have `Users/Jana/Jana_Quick_Context.md`

---

### **Rule 2: System Files Don't Need "Apex" Prefix**

**Correct:**
- `System/Context/Apex_Overview.md` (describes Apex, name appropriate)
- `System/Context/AI_Instructions.md` (no prefix needed)
- `System/Context/Session_Protocol.md` (no prefix needed)
- `System/Documentation/FILE_ORGANIZATION_RULES.md` (no prefix needed)

**Incorrect:**
- `System/Context/Apex_AI_Instructions.md` (redundant)
- `System/Context/Apex_Session_Protocol.md` (redundant)

**Rationale:** Location (`System/`) already indicates it's Apex system files

---

### **Rule 3: Project Files Include Project Name**

**Correct:**
- `Projects/Consulting/Context/Consulting_Overview.md`
- `Projects/Consulting/Consulting_Tasks.md` (or just `Tasks.md` if in project folder)
- `Projects/Games/Deep_Sea_NN_Wars/DSNNW_Overview.md`

**Incorrect:**
- `Projects/Consulting/Context/Overview.md` (ambiguous)
- `Projects/Consulting/Project_Overview.md` (which project?)

**Rationale:** Files may be referenced from outside project folder

---

### **Rule 4: Client Files Include Client Name**

**Correct:**
- `Clients/Bronwyn_Fitzpatrick/Bronwyn_Tasks_2025.md`
- `Clients/Bronwyn_Fitzpatrick/Bronwyn_Profile.md`
- `Clients/Bronwyn_Fitzpatrick/Bronwyn_Communications.md`

**Incorrect:**
- `Clients/Bronwyn_Fitzpatrick/Tasks_2025.md` (ambiguous)
- `Clients/Bronwyn_Fitzpatrick/Profile.md` (whose profile?)

**Rationale:** Files may be moved, linked, or referenced from elsewhere

---

### **Rule 5: AI Knows Where to Store New Files**

**Decision Tree:**

```
New file created → Ask:

1. Is it about a specific user?
   YES → Users/[Username]/
   
2. Is it about Apex system?
   YES → Ask: What type?
   - Context/instructions → System/Context/
   - Documentation → System/Documentation/
   - Template → System/Templates/
   - Task → System/Tasks/
   
3. Is it about a specific project?
   YES → Projects/[Project]/
   Ask: What type?
   - Context/overview → Context/
   - Task → Tasks.md or Tasks/
   - Documentation → Documentation/
   - Code → Code/ or scripts/
   
4. Is it about a specific client?
   YES → Projects/Consulting/Clients/[Client]/
   Ask: What type?
   - Tasks → [Client]_Tasks_YYYY.md
   - Profile → [Client]_Profile.md
   - Communications → [Client]_Communications.md
   - Invoices → Invoices/
   - Reference → Reference/
```

**AI announces location before creating:**
```
"Creating new file: Users/Len/Len_Preferences.md
Location rationale: User-specific preferences
Naming: Includes username per Rule 1"
```

**User can correct if needed before file is created**

---

## 🎯 Preventing File Fragmentation

### **Common Fragmentation Patterns:**

**Pattern 1: Duplicate Information**
- ❌ Same info in multiple files
- ✅ Single source of truth, link from elsewhere

**Pattern 2: Ambiguous Naming**
- ❌ `Tasks.md` in root (which project?)
- ✅ `Consulting_Tasks.md` or `Projects/Consulting/Tasks.md`

**Pattern 3: Wrong Location**
- ❌ User preference in system file
- ✅ User preference in user file

**Pattern 4: Orphaned Files**
- ❌ File created but not linked from anywhere
- ✅ File linked from relevant overview/dashboard

### **AI Prevention Protocol:**

**Before creating any file:**
1. Check if similar file exists
2. Determine correct location using decision tree
3. Choose appropriate name using rules
4. Announce location and rationale
5. Create file
6. Link from relevant overview/dashboard
7. Update session summary

---

## 📊 Knowledge Update Examples

### **Example: New User Preference**

**User says:** "I work best in the mornings, 7am-11am Slovakia time"

**AI updates:**
```markdown
# Users/Len/Len_Quick_Context.md

## Work Schedule
- Peak productivity: 7am-11am Slovakia time (CEST/CET)
- Afternoon: Lower energy, admin tasks
- Evening: Family time, no work
```

**AI announces:** "Updated Len_Quick_Context.md with work schedule preference"

---

### **Example: System Architecture Change**

**We implement:** Obsidian Bases for client tracking

**AI updates:**
```markdown
# System/Context/Apex_Overview.md

## Key Components
- Obsidian: Visualization, Bases (client/invoice tracking), navigation
- Python scripts: Automation (invoice generation, etc.)
- Git: Version control
- Markdown: Primary format for human-readable files
```

**AND:**
```markdown
# DECISIONS.md

## Obsidian Bases for Client Tracking
**Date:** 14/10/2025
**Decision:** Use Obsidian Bases plugin for client and invoice tracking
**Rationale:**
- Visual, interactive interface
- Automatic aggregation across client folders
- Inline editing capabilities
- Better than manual dashboard maintenance
**Impact:** Consulting project depends on Bases setup
```

**AI announces:** "Updated Apex_Overview.md and DECISIONS.md with Bases implementation"

---

### **Example: Project Status Change**

**Bronwyn workflow complete**

**AI updates:**
```markdown
# PROJECT_STATUS.md

### **Consulting Project** (Ongoing - consulting_tasks.md)
**Status:** Phase 1 in progress - Bronwyn workflow complete ✅

**Phase 1: Invoice System**
- [x] Invoice HTML generation (generate_invoice.py)
- [x] Strategic documentation
- [x] Email template design
- [x] Bronwyn workflow structure ✅ NEW
```

**AND:**
```markdown
# Projects/Consulting/Context/Consulting_Overview.md

## Current Status
- Phase 1: Invoice generation (90% complete)
- Bronwyn Fitzpatrick: Workflow 100% complete ✅
  - Tasks file restructured (reverse chronological)
  - Full year scheduling
  - Time tracking format for invoices
  - Dashboard integration complete
```

**AI announces:** "Updated PROJECT_STATUS.md and Consulting_Overview.md with Bronwyn completion"

---

## ✅ Summary

### **Knowledge Persistence = 4 Steps:**
1. **Identify** what type of knowledge
2. **Locate** the canonical file
3. **Update** immediately
4. **Confirm** in session summary

### **File Organization = 5 Rules:**
1. User files include username
2. System files don't need "Apex" prefix
3. Project files include project name
4. Client files include client name
5. AI uses decision tree for new files

### **Prevention = 3 Practices:**
1. Single source of truth (no duplication)
2. Announce location before creating
3. Link from relevant overviews

---

**Result:** Knowledge persists, files stay organized, fragmentation prevented
