---
doc_type: apex_system
topics: [historical, archived]
audience: developer
status: archived
---

# Session End Checklist - AI Protocol

**Purpose:** Ensure all work is documented and context preserved  
**Created:** 2025-10-11  
**Use:** AI should follow this checklist before ending every session

---

## 🎯 **Overview**

This checklist ensures:
1. All tasks are updated
2. Context is preserved for next session
3. Documentation is current
4. Changes are committed
5. Summary is created

---

## ✅ **Checklist**

### **1. Update Tasks**

**Mark Completed Tasks:**
- [ ] Open `/System/Tasks/[project]_tasks.md`
- [ ] Move completed items to ✅ Completed section
- [ ] Add completion date
- [ ] Note any outcomes or learnings

**Add New Tasks:**
- [ ] Add tasks discovered during session
- [ ] Set priority (🔥 High, 📋 Medium, 📅 Low)
- [ ] Estimate time required
- [ ] Note dependencies
- [ ] Add to appropriate section

**Update In-Progress:**
- [ ] Update status of ongoing tasks
- [ ] Note progress made
- [ ] Identify next steps
- [ ] Flag any blockers

**Example:**
```markdown
## ✅ Completed
- [x] Parse work_log_2025.md automatically (2025-10-11, 3 hours)
  - Created parser function
  - Tested with Tim Boyce data
  - Handles multiple date formats

## 🔥 High Priority (This Week)
- [ ] Create email template system (1 hour)
  - Depends on: parser completion ✅
  - Next: Design template structure
```

---

### **2. Update Context for Next Session**

**Create/Update:** `/System/Session_History/[date]/context_for_next_session.md`

**Must Include:**
- [ ] **Where We Are:** Current state summary
- [ ] **What Was Completed:** List of accomplishments
- [ ] **What's Next:** Immediate priorities
- [ ] **Blockers:** Any issues or dependencies
- [ ] **Questions for User:** Clarifications needed
- [ ] **Code Snippets:** Important code to remember
- [ ] **Decisions Made:** Key choices and rationale
- [ ] **Estimated Time:** For next tasks

**Template:**
```markdown
# Context for Next Session: [Project Name]

**Date:** [YYYY-MM-DD]
**Time:** [HH:MM CEST]
**Status:** [Brief status]

## 🎯 Where We Are
[Current state summary]

## ✅ Completed This Session
- [List accomplishments]

## 🚀 Next Steps (Priority Order)
1. [Task 1] (estimated time)
2. [Task 2] (estimated time)

## 🚧 Blockers
- [Any blockers or dependencies]

## 💬 Questions for User
- [Questions to ask next session]

## 📝 Important Notes
- [Key context to remember]

## 🔗 Related Files
- [[file1]] - Purpose
- [[file2]] - Purpose
```

---

### **3. Update Documentation**

**Check if Documentation Needed:**
- [ ] New workflows created?
- [ ] New scripts written?
- [ ] New concepts introduced?
- [ ] Existing docs outdated?

**Update Existing Docs:**
- [ ] Add new information
- [ ] Update examples
- [ ] Fix errors or outdated info
- [ ] Add cross-references

**Create New Docs:**
- [ ] Write comprehensive guides
- [ ] Include examples
- [ ] Add diagrams if helpful
- [ ] Link from relevant places

**Documentation Types:**
- **Guides:** How to do something
- **Reference:** Technical details
- **Strategy:** High-level planning
- **Context:** Project-specific knowledge

---

### **4. Commit Changes**

**Git Workflow:**
```bash
# 1. Check status
git status

# 2. Add all changes
git add -A

# 3. Write descriptive commit message
git commit -m "Descriptive message

- What was accomplished
- What was created
- What was updated
- Why changes were made"

# 4. Verify commit
git log -1
```

**Commit Message Template:**
```
[Area]: Brief summary

Detailed description:
- Accomplishment 1
- Accomplishment 2
- Accomplishment 3

Files created:
- file1.md - Purpose
- file2.py - Purpose

Files updated:
- file3.md - What changed

Next: What's next priority
```

**Example:**
```
Consulting: Work log parser + email templates

Created automatic work log parsing:
- parse_work_log.py extracts billable entries
- Handles multiple date formats
- Tested with Tim Boyce data

Created email template system:
- email_invoice.txt template
- Variable replacement
- Signature included

Files created:
- scripts/parse_work_log.py
- templates/email_invoice.txt
- templates/email_quarterly.txt

Files updated:
- consulting_tasks.md (marked completed)
- context_for_next_session.md (updated)

Next: Build AppleScript for Mail.app integration
```

---

### **5. Create Session Summary**

**For Significant Sessions (3+ hours):**

Create: `/System/Session_History/[date]/session_summary_[topic].md`

**Include:**
- [ ] **Session Overview:** Date, duration, focus
- [ ] **Objectives:** What was planned
- [ ] **Accomplishments:** What was achieved
- [ ] **Key Decisions:** Important choices made
- [ ] **Technical Details:** Code, architecture, etc.
- [ ] **Files Created/Updated:** Complete list
- [ ] **Lessons Learned:** Insights gained
- [ ] **Next Steps:** Immediate priorities
- [ ] **Questions/Blockers:** Open issues

**For Short Sessions (<3 hours):**
- Update `context_for_next_session.md` only
- No need for full summary

---

## 📋 **Pre-Commit Checklist**

Before committing, verify:

**Code Quality:**
- [ ] All scripts have docstrings
- [ ] Code is commented where needed
- [ ] No hardcoded paths (use variables)
- [ ] Error handling included
- [ ] Tested and working

**Documentation:**
- [ ] All new features documented
- [ ] Examples included
- [ ] Links updated
- [ ] No broken references

**Files:**
- [ ] No temporary files included
- [ ] No sensitive data (passwords, keys)
- [ ] File names follow conventions
- [ ] Directory structure correct

**Context:**
- [ ] context_for_next_session.md updated
- [ ] Tasks updated
- [ ] Questions noted

---

## 🎯 **Session End Template**

**AI Response:**
```
✅ Session Complete!

**Accomplished:**
- [List accomplishments]

**Created:**
- [List files created]

**Updated:**
- [List files updated]

**Committed:**
- Commit: [commit hash]
- Message: "[commit message]"

**Next Session:**
- Priority: [Next task]
- Estimated time: [Hours]
- Dependencies: [Any dependencies]

**Questions for you:**
- [Any questions]

**Status:** Ready for next session
```

---

## 📊 **Session Metrics**

**Track (Optional):**
- Session duration
- Tasks completed
- Files created
- Files updated
- Lines of code written
- Documentation pages created

**Example:**
```
Session Stats:
- Duration: 4 hours
- Tasks completed: 3
- Files created: 5
- Files updated: 8
- Documentation: 2 guides
- Commits: 2
```

---

## ⚠️ **Important Reminders**

### **Always:**
- Update tasks before committing
- Create context for next session
- Write descriptive commit messages
- Test code before committing
- Document new workflows

### **Never:**
- Commit without testing
- Leave tasks unmarked
- Skip context updates
- Commit sensitive data
- Leave broken references

### **If Time is Short:**
**Minimum Requirements:**
1. Commit changes (even with brief message)
2. Update context_for_next_session.md (even briefly)
3. Mark completed tasks

**Can Do Later:**
- Full session summary
- Comprehensive documentation
- Detailed commit messages

---

## 🔗 **Quick Reference**

**Essential Files to Update:**
1. `/System/Tasks/[project]_tasks.md`
2. `/System/Session_History/[date]/context_for_next_session.md`
3. Git commit

**Optional (for major sessions):**
4. `/System/Session_History/[date]/session_summary_[topic].md`
5. Project documentation
6. README updates

---

## 📝 **Example Session End**

```
✅ Session Complete - Consulting Workflow

**Duration:** 4 hours (10:00-14:00 CEST)

**Accomplished:**
- ✅ Created work log parser (parse_work_log.py)
- ✅ Built email template system (3 templates)
- ✅ Tested with Tim Boyce data
- ✅ Updated documentation

**Files Created:**
- scripts/parse_work_log.py (150 lines)
- templates/email_invoice.txt
- templates/email_quarterly.txt
- templates/email_os_upgrade.txt

**Files Updated:**
- consulting_tasks.md (marked 3 tasks complete)
- context_for_next_session.md (updated priorities)
- AUTOMATION_STRATEGY.md (added parser details)

**Committed:**
- Commit: a1b2c3d
- Message: "Consulting: Work log parser + email templates"

**Next Session Priority:**
Build AppleScript for Mail.app integration (1-2 hours)

**Questions:**
- Have you tested the parser with other clients?
- Do the email templates match your style?
- Ready to move to AppleScript phase?

**Status:** ✅ Phase 1 nearly complete
```

---

**Last Updated:** 2025-10-11  
**Status:** Active protocol  
**Use:** Every session end
