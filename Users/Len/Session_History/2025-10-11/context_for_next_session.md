# Context for Next Session: Consulting Workflow

**Date:** 2025-10-11  
**Time:** 14:02 CEST  
**Status:** Enhanced session management system

---

## 🎯 **Where We Are**

Enhanced your existing `.zshrc` session management system with:
- Task file integration (consulting_tasks.md, website_tasks.md)
- Context file integration (consulting_workflow_context.md)
- Comprehensive session end protocol
- AI checklist documentation

**Key Discovery:** You already had a robust `ss`/`se` system in `.zshrc` that I wasn't aware of at session start. I've now enhanced it rather than replacing it.

---

## ✅ **Completed This Session**

### **Documentation Created:**
1. **OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md** (comprehensive guide)
   - How Obsidian links work (wikilinks, frontmatter, dataview)
   - Comparison: Old Apex dependencies vs Obsidian approach
   - Voice input options (MacWhisper $29 recommended)
   - Screenshot + voice workflow for website development
   - Divi knowledge and CSS generation workflow

2. **website_tasks.md** (task tracking)
   - Design change requests
   - Content strategy (from Online_Strategy_Framework)
   - Technical tasks (Divi, CSS, integration)
   - Screenshot + voice workflow template

3. **session_start_checklist.md** (AI protocol)
   - What AI should check at session start
   - Context file locations
   - Project-specific guidance

4. **session_end_checklist.md** (AI protocol)
   - Task update protocol
   - Context preservation
   - Commit message templates
   - Session summary guidelines

5. **consulting_tasks.md** (task tracking)
   - Current state from checkpoint
   - Phase 1/2/3 breakdown
   - Progress tracking
   - Completed items logged

### **Enhanced .zshrc:**
- `ss` command now includes task files and context files
- `se` command includes comprehensive protocol
- New focus modes: `ss consulting`, `ss website`
- Dynamic file numbering based on focus

---

## 🚀 **Next Steps (Priority Order)**

### **Critical Insight:**
Consulting workflow (Phase 2 & 3) **depends on** system-level Obsidian setup:
- Shell Commands plugin → "Generate Invoice" button
- Buttons plugin → One-click actions
- Bases → Client tracking, invoice management
- Calendar → Appointment scheduling

**Recommendation:** Consider doing Apex system setup first (Bases, plugins) OR continue with Consulting Phase 1 (which doesn't need plugins yet).

### **Option A: Continue Consulting (Phase 1):**
1. **Parse work_log_2025.md automatically** (2-3 hours)
   - Build Python parser for work log entries
   - Extract billable entries by date range
   - Handle multiple date formats
   - Extract client info from headers
   - Test with Tim Boyce data

2. **Build AppleScript for Mail.app** (1 hour)
   - Draft email with invoice attachment
   - Pre-populate recipient, subject, body
   - User reviews before sending

3. **Test end-to-end workflow** (1 hour)
   - Generate invoice from work log
   - Create HTML invoice
   - Convert to PDF (browser print)
   - Draft email
   - Send after review

### **Option B: Apex System Setup (Benefits ALL Projects):**
1. **Enable and test Bases plugin** (30 min)
   - Create test Base
   - Test embedding and inline editing

2. **Add properties to hub files** (1 hour)
   - Add frontmatter to all _Hub.md files
   - Properties: type, status, priority, progress

3. **Create Master Projects Base** (1 hour)
   - Aggregate all projects
   - Views: Active, Planning, On Hold, Completed

4. **Create Master Tasks Base** (1 hour)
   - Aggregate all tasks across projects
   - Views: Today, This Week, High Priority

5. **Install Shell Commands + Buttons** (30 min)
   - Required for consulting automation
   - Required for all project workflows

### **Optional (Website):**
4. **Test voice input workflow**
   - Try built-in dictation (System Settings → Keyboard)
   - Consider MacWhisper if you like voice workflow

5. **Test screenshot + voice workflow**
   - Take screenshot of website
   - Annotate with desired changes
   - Record voice description
   - Upload to AI for Divi instructions or CSS

---

## 🚧 **Blockers**

*None currently*

---

## 💬 **Questions for User**

1. **Session Start:** Did you use `ss consulting` to start this session? If not, we should use it next time for proper context loading.

2. **Voice Input:** Have you tried built-in dictation yet? Want to test it before considering MacWhisper?

3. **Website Work:** Do you want to test the screenshot + voice workflow, or continue with consulting work?

4. **Priority:** Continue with Phase 1 (work log parsing) or switch to something else?

---

## 📝 **Important Notes**

### **Session Management System:**
Your `.zshrc` already has:
- `ss [focus]` - Generate session start prompt (auto-filled)
- `se [focus]` - Generate session end prompt (auto-filled)
- `cr` - Context refresh
- `hc` - Health check

**Enhanced with:**
- Task file integration (consulting, website)
- Context file integration (consulting)
- Comprehensive end protocol (tasks, context, summary, commit)

### **For Next Session:**
Run `ss consulting` in terminal, copy the block, paste into Cascade. This ensures AI loads:
1. Quick_Context.md
2. AI_COLLABORATION_GUIDE.md
3. voice_profile.md
4. how_len_thinks.md
5. Session_Summary_Latest.md
6. PROJECT_STATUS.md
7. DECISIONS.md
8. consulting_workflow_context.md (if consulting)
9. consulting_tasks.md (if consulting)
10. Project hub (if applicable)

### **Key Files:**
- `/Users/len/.zshrc` - Enhanced session management
- `/System/Tasks/consulting_tasks.md` - Consulting tasks
- `/System/Tasks/website_tasks.md` - Website tasks
- `/System/Prompts/session_start_checklist.md` - AI protocol
- `/System/Prompts/session_end_checklist.md` - AI protocol
- `/System/Documentation/OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md` - Comprehensive guide

---

## 🔗 **Related Files**

**Consulting:**
- [[INVOICE_SYSTEM_COMPLETE]] - Implementation plan
- [[INVOICE_WORKFLOW]] - Streamlined workflow
- [[AUTOMATION_STRATEGY]] - Email, calendar, cross-platform
- [[consulting_workflow_context]] - Persistent context
- [[consulting_tasks]] - Task tracking

**Website:**
- [[Online_Strategy_Framework]] - Content strategy
- [[website_tasks]] - Task tracking
- [[OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS]] - Voice/screenshot workflow

**System:**
- [[Quick_Context]] - Essential info
- [[PROJECT_STATUS]] - Overall progress
- [[DECISIONS]] - Key decisions
- [[Session_Summary_Latest]] - Last session summary

---

**Status:** ✅ Session management enhanced, ready for next session  
**Next Session:** Use `ss consulting` for proper context loading  
**Estimated Time for Next Tasks:** 4-5 hours (work log parsing + AppleScript + testing)
