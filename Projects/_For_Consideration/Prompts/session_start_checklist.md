# Session Start Checklist - AI Protocol

**Purpose:** Ensure AI checks all relevant context before starting work  
**Created:** 2025-10-11  
**Updated:** 2025-10-11 (integrated with .zshrc system)  
**Use:** AI should follow this checklist at start of every session

---

## 🎯 **Overview**

**User has `.zshrc` session management system:**
- `ss [focus]` - Generates session start prompt (auto-filled with time/date)
- `se [focus]` - Generates session end prompt (auto-filled)
- `cr` - Context refresh
- `hc` - Health check

**This checklist is for AI to follow internally** after user runs `ss` command.

This checklist ensures AI:
1. Loads relevant context (from `ss` command)
2. Understands current state
3. Reviews active tasks
4. Checks documentation
5. Confirms priorities with user

---

## ✅ **Checklist**

### **1. Check Context Documents**

**Always Read:**
- [ ] `/System/Session_History/[latest-date]/context_for_next_session.md`
  - What was last worked on?
  - What's the next priority?
  - Any blockers or questions?

**Project-Specific Context:**
- [ ] `/System/Prompts/consulting_workflow_context.md` (if consulting work)
- [ ] `/Projects/[Project]/QUICK_START.md` (if exists)
- [ ] `/Projects/[Project]/_Hub.md` (if exists)

**Check:**
- [ ] What decisions were made last session?
- [ ] What context must be preserved?
- [ ] Are there any open questions?

---

### **2. Review Active Tasks**

**Read Task Files:**
- [ ] `/System/Tasks/consulting_tasks.md` (if consulting)
- [ ] `/System/Tasks/website_tasks.md` (if website)
- [ ] `/System/Tasks/[project]_tasks.md` (if other project)

**Identify:**
- [ ] High priority items (🔥)
- [ ] Overdue tasks
- [ ] Dependencies
- [ ] Blockers

**Understand:**
- [ ] What's the current phase?
- [ ] What's the next milestone?
- [ ] What's the estimated time?

---

### **3. Check Documentation**

**Review Relevant Guides:**
- [ ] `/System/Documentation/` (check for project-specific guides)
- [ ] `/Projects/[Project]/` (check for README, guides)
- [ ] Recent documentation updates (git log if needed)

**Note:**
- [ ] Are there documentation gaps?
- [ ] Do any guides need updating?
- [ ] Are there new workflows to document?

---

### **4. Understand Current State**

**Answer These Questions:**
- [ ] What was last worked on?
- [ ] What was completed?
- [ ] What's in progress?
- [ ] What's the next priority?
- [ ] Are there any blockers?
- [ ] What decisions need to be made?

**Check Git Status:**
- [ ] Are there uncommitted changes?
- [ ] What was the last commit?
- [ ] Are there any merge conflicts?

---

### **5. Confirm with User**

**Summarize Understanding:**
```
✅ Context loaded!

Last session: [SUMMARY]
Completed: [LIST]
In progress: [ITEM]
Next priority: [TASK]

Ready to work on: [SPECIFIC TASK]

Confirm this is correct?
```

**Ask for Clarification:**
- If context is unclear
- If priorities have changed
- If there are new requirements
- If there are blockers

---

## 📋 **Example Session Start**

**AI Response Template:**
```
✅ Context Loaded - Consulting Workflow

**Last Session:** 2025-10-09 to 2025-10-10 (15 hours)
- Completed: Client data organization, invoice HTML generation
- Created: 4 comprehensive strategy documents
- Status: Phase 1 in progress

**Current Priority:** Parse work_log_2025.md automatically

**Next Steps:**
1. Build parser for work log entries (2-3 hours)
2. Create email template system (1 hour)
3. Build AppleScript for Mail.app (1 hour)
4. Test end-to-end workflow (1 hour)

**Questions:**
- Have you set up voice input yet?
- Do you have Apple Calendar screenshots to share?
- Ready to start with work log parsing?

**Ready to proceed?**
```

---

## 🔍 **Context File Locations**

### **Session History:**
```
/System/Session_History/
├── 2025-10-09/
│   ├── session_summary_invoice_system.md
│   └── context_for_next_session.md
├── 2025-10-10/
│   └── [today's context]
```

### **Project Context:**
```
/System/Prompts/
├── consulting_workflow_context.md
├── [other project contexts]

/Projects/[Project]/
├── QUICK_START.md
├── _Hub.md
├── README.md
```

### **Tasks:**
```
/System/Tasks/
├── consulting_tasks.md
├── website_tasks.md
├── [project]_tasks.md
```

### **Documentation:**
```
/System/Documentation/
├── Guides/
├── Reference/
├── Strategy/
```

---

## ⚠️ **Important Notes**

### **Always Check:**
- User's current time and date (from metadata)
- User's language preference (British English)
- User's date format (DD/MM/YYYY)
- User's timezone (CEST/Slovakia)

### **Never Assume:**
- That context from previous sessions is still valid
- That priorities haven't changed
- That blockers have been resolved
- That user has completed suggested tasks

### **Always Confirm:**
- Current priorities
- Next steps
- Estimated time
- Dependencies

---

## 🎯 **Quick Reference**

**For Consulting Work:**
1. Read `consulting_workflow_context.md`
2. Read `context_for_next_session.md`
3. Check `consulting_tasks.md`
4. Review `INVOICE_SYSTEM_COMPLETE.md` or relevant docs

**For Website Work:**
1. Read `Online_Strategy_Framework.md`
2. Check `website_tasks.md`
3. Review `OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md` (for voice/screenshot workflow)

**For Game Development:**
1. Read project `_Hub.md`
2. Check project tasks
3. Review technical documentation

**For Writing:**
1. Check `voice_profile.md`
2. Review `worldview_core.md`
3. Check writing tasks

---

## 📝 **Session Start Template**

**Copy this into chat:**
```
🎯 Session Start

**Project:** [Consulting / Website / Game / Writing / Other]
**Time:** [HH:MM CEST]
**Date:** [DD/MM/YYYY]

**Context Loaded:**
- [x] Session history
- [x] Project context
- [x] Active tasks
- [x] Documentation

**Ready to work on:** [Specific task or area]

**Questions:** [Any clarifications needed]
```

---

**Last Updated:** 2025-10-11  
**Status:** Active protocol  
**Use:** Every session start
