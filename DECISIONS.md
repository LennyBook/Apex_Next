# Key Decisions - Apex Next

**Purpose:** Track important decisions so AI doesn't re-debate settled questions  
**Last Updated:** 2025-10-06 18:24 Slovakia time

---

## System Architecture

### **2025-09-30: Abandoned Complex Apex**
**Decision:** Stop building complex domain-based Apex system, start fresh with Apex_Next  
**Reason:** Months of system building, no actual work completed, analysis paralysis  
**Result:** Simpler Obsidian + IDE approach, focus on actual work

### **2025-10-01: Single Workspace Approach**
**Decision:** Use single Apex_Next workspace (not multiple workspaces)  
**Reason:** All projects interconnected, AI can cross-reference, unified Git history  
**Alternative rejected:** Separate workspaces per project (loses context)

### **2025-10-04: Naming Convention - Underscores**
**Decision:** Use underscores for folder names (Deep_Sea_NN_Wars, not DeepSeaNN-Wars)  
**Reason:** Consistency, readability, shell-friendly  
**Applied to:** All project folders, no hyphens or camelCase

### **2025-10-06: Session Summaries > IDE Memories**
**Decision:** Rely on explicit session summaries, not Windsurf "memories"  
**Reason:** Windsurf memories unreliable (never visible), session summaries explicit and portable  
**Result:** Platform-agnostic system, works with any AI/IDE

### **2025-10-06: All Files Within Workspace**
**Decision:** Keep all reference files within /Users/len/Apex_Next/  
**Reason:** Reading external files causes Cascade errors, workspace organization better  
**Action:** Moved windsurf_rules_for_len.md, Task_Dependency_System.md, etc. into System/Documentation/Reference/

---

## Client Work

### **2025-10-05: Standardized Rate - €110/hr**
**Decision:** Single rate for all work (computer support + yoga instruction)  
**Reason:** Simplicity, no need to distinguish on invoices  
**Alternative rejected:** Different rates per service type (too complex)

### **2025-10-05: Invoice Title Format**
**Decision:** "Len Gillespie Consulting Services" (clean, professional)  
**Reason:** Simple, not filename-style (Len_Gillespie_Computer_Consulting_Services)  
**Alternative rejected:** Descriptive but clunky titles

### **2025-10-05: Work Logs Per Year**
**Decision:** Separate work_log file per year (work_log_2025.md, work_log_2024.md)  
**Reason:** Manageable file sizes, easy to archive  
**Rule:** Auto-complete tasks >6 months old

### **2025-10-05: Bronwyn as Template Client**
**Decision:** Use Bronwyn Fitzpatrick as template for all client structures  
**Reason:** Longest relationship, most complete data, representative workflow  
**Action:** Design structure for her first, then replicate

---

## File Management

### **2025-10-06: Avoid Reading PDFs**
**Decision:** Use screenshots or text extraction instead of direct PDF reading  
**Reason:** PDF parsing causes Cascade errors, crashes sessions  
**Alternatives:** Screenshot → AI reads image, or pdftotext → read .txt file

### **2025-10-06: Git Commits Every 30-60 Minutes**
**Decision:** Commit work frequently during long sessions  
**Reason:** Preserves work if crash occurs, provides recovery breadcrumbs  
**Method:** Manual commits (not automated) for control

---

## Platform & Tools

### **2025-09-30: Obsidian + Windsurf**
**Decision:** Obsidian (free) for knowledge management, Windsurf ($20/month) for AI coding  
**Reason:** Obsidian replaces Dropbox Paper (save $15/month), Windsurf provides AI + file access  
**Alternative considered:** Anthropic web platform (rejected - no file access)

### **2025-10-06: Platform-Agnostic Session System**
**Decision:** Build session management via .zshrc (not IDE-specific features)  
**Reason:** Can switch IDEs (Windsurf → Cline → Cursor) without losing workflow  
**Result:** Session summaries + Git commits work with any AI

### **2025-10-06: Claude Sonnet 4.5 as Default**
**Decision:** Use Claude Sonnet 4.5 for all work (while promo pricing lasts)  
**Reason:** Best reasoning, context retention, voice matching (tested vs GPT-5 Codex: 5 min vs 2 hours)  
**Future:** Test other models for specific tasks, but Claude remains default

---

## Writing & Content

### **Voice Profile System**
**Decision:** AI must write in Len's voice (not generic AI style)  
**Reason:** Authenticity matters, generic AI writing is slop  
**Implementation:** voice_profile.md, how_len_thinks.md, mode prompts  
**Rule:** AI must match voice, not summarize/condense/genericize

### **X Post Style**
**Decision:** No questions in X replies (unless specified), address readers not posters  
**Reason:** Len's established style, conversational but not interrogative  
**Phrases:** Use exact phrases ("sparkly facades," "fertiliser for weeds")

---

## Task Management

### **Simple Checkboxes vs Complex Dependencies**
**Decision:** TBD (need to decide)  
**Options:**  
- Simple: `- [ ] Task 📅 2025-10-07` (lightweight)  
- Complex: `DSNNW-COMBAT-001` with dependencies (formal)  
**Context:** Task_Dependency_System.md exists but not yet implemented  
**Decision needed:** Which approach for which projects?

---

## Finance

### **Numbers → Markdown Migration**
**Decision:** Migrate from Apple Numbers to Markdown + Dataview  
**Reason:** Version control, searchability, portability, Obsidian integration  
**Method:** Export to CSV, convert to individual transaction files  
**Note:** Formulas recreated in Dataview queries (not in data files)

---

## Notes

**How to use this file:**
- AI should reference this when questions arise
- Don't re-debate settled decisions
- Add new decisions as they're made
- Include date, decision, reason, alternatives rejected

**When to add entries:**
- Major architectural choices
- Workflow decisions
- Format/structure decisions
- Tool selection decisions
- Anything that might be questioned later
