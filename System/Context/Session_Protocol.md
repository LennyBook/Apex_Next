# 📋 Session Protocol

**Purpose:** Step-by-step procedures for session start and end  
**Audience:** AI at session start (Level 1 context)  
**Updated:** 14/10/2025

---

## 🚀 Session Start Protocol

### **User runs:** `ss [focus] [module]`

**Examples:**
- `ss apex` - Working on Apex system
- `ss consulting` - Working on consulting project
- `ss consulting client-bronwyn` - Working with Bronwyn specifically
- `ss dsnnw combat` - Working on DSNNW combat system

---

### **Step 1: AI Loads Context Files**

**Level 1 (Always):**
1. System/Context/Apex_Overview.md
2. System/Context/AI_Instructions.md
3. System/Context/Session_Protocol.md
4. Users/Len/Voice/voice_profile.md
5. Users/Len/Voice/how_len_thinks.md
6. Users/Len/Len_Quick_Context.md
7. Quick_Context.md
8. PROJECT_STATUS.md
9. DECISIONS.md
10. Session_Summary_Latest.md

**Level 2 (If project focus):**
- Projects/[Project]/Context/[Project]_Overview.md
- Projects/[Project]/Tasks.md
- Projects/[Project]/[Project]_Dashboard.md

**Level 3 (If module focus):**
- Specific component/client/feature files
- Detailed tasks and implementation

---

### **Step 2: AI Confirms Context Health Check**

**Confirm understanding:**
```markdown
✅ Context Health Check:

- **Name:** Len
- **Language:** British English
- **Date format:** DD/MM/YYYY
- **Current time & date:** [HH:MM Slovakia time, DD/MM/YYYY]
- **Icons to use:** ✅ 🔨 📋 ⚠️ 💡 🎯 🔄
- **Current focus:** [apex/consulting/dsnnw/etc.]
- **Module (if any):** [client-bronwyn/combat/etc.]
- **Context level loaded:** Level 1 + Level 2 + Level 3 (if module)
- **Last session summary:** [Brief summary of what was accomplished]
- **Today's goal:** [What we're working on today]

If any of the above is incorrect or missing, STOP and reload context files.

Ready to continue.
```

---

### **Step 3: Begin Work**

**AI should:**
- Understand the focus (system/project/module)
- Know which files are loaded
- Be ready to work at appropriate level
- Ask for clarity if uncertain

**Len will:**
- Confirm or correct context
- State today's specific goal
- Begin working

---

## 🏁 Session End Protocol

### **User indicates session is ending**

**Trigger phrases:**
- "/end"
- "Let's wrap up"
- "Session end"
- Or runs: `se [focus]`

---

### **Step 1: Update Task Files**

**For each relevant task file:**
- Mark completed tasks with ✅ and date
- Add new tasks discovered during session
- Update in-progress tasks with current status
- Note any blockers or dependencies

**Task files to update:**
- System/Tasks/apex_master.md (if system work)
- Projects/[Project]/Tasks.md (if project work)
- Projects/Consulting/Clients/[Client]/[Client]_Tasks_2025.md (if client work)

**Announce:** "Updated [task file] with session progress"

---

### **Step 2: Create Context for Next Session**

**File:** `System/Session_History/[Date]/context_for_next_session.md`  
**Or:** `Projects/[Project]/Session_History/[Date]/context_for_next_session.md`

**Include:**

```markdown
# Context for Next Session

**Date:** DD/MM/YYYY HH:MM Slovakia time
**Focus:** [What we worked on]
**Duration:** [Approximate session length]

---

## 🎯 Where We Are

[Brief summary of current state]

### **Completed This Session:**
- ✅ [Major accomplishment 1]
- ✅ [Major accomplishment 2]
- ✅ [Major accomplishment 3]

### **Completed Previous Sessions (if relevant):**
[Brief context from earlier work]

---

## 📋 What's Next (Priority Order)

### **Immediate (Next Session):**
1. [Next task]
2. [Next task]
3. [Next task]

### **Soon After:**
4. [Upcoming task]
5. [Upcoming task]

---

## 🚧 Blockers

**Current:**
- [Any blockers]

**Workaround:**
- [How to proceed despite blockers]

---

## 🎯 Broader Project Context

[If needed, provide context about ongoing work across multiple sessions]

---

## ❓ Questions for Next Session

1. [Question]
2. [Question]

---

## 📝 Important Notes

[Any critical information to remember]

---

**Status:** [Status summary]
**Next:** [What to do next]
```

**Announce:** "Created context_for_next_session.md"

---

### **Step 3: Create Session Summary**

**File:** `System/Session_History/[Date]/Session_Summary_[Date].md`  
**Or:** `Projects/[Project]/Session_History/[Date]/Session_Summary_[Date].md`

**Include:**

```markdown
# Session Summary - [Date]

**Date:** DD/MM/YYYY
**Time:** HH:MM - HH:MM CEST
**Focus:** [What we worked on]
**Status:** ✅ Complete / ⏳ In Progress

---

## 🎯 Main Accomplishments

### **1. [Major Area]**
- ✅ [Specific accomplishment]
- ✅ [Specific accomplishment]

### **2. [Major Area]**
- ✅ [Specific accomplishment]
- ✅ [Specific accomplishment]

---

## 📁 Files Created

1. **[Filename]** - [Purpose]
2. **[Filename]** - [Purpose]

---

## 📝 Files Modified

1. **[Filename]** - [What changed]
2. **[Filename]** - [What changed]

---

## 📚 Knowledge Updates

### **User Files Updated:**
- ✅ [File]: [What was learned/updated]

### **System Files Updated:**
- ✅ [File]: [What was learned/updated]

### **Project Files Updated:**
- ✅ [File]: [What was learned/updated]

---

## 💡 Key Decisions

1. **[Decision]**
   - **Rationale:** [Why]
   - **Impact:** [What this affects]

---

## 🔄 Git Commits (Session)

1. **[commit hash]** - [Brief description]
2. **[commit hash]** - [Brief description]

**Total:** [N] commits

---

## 🎯 Next Steps

1. [Next priority]
2. [Next priority]
3. [Next priority]

---

**Status:** [Overall status]
**Next Session:** [What to focus on]
**Git Status:** All committed
```

**Announce:** "Created Session_Summary_[Date].md"

---

### **Step 4: Update SESSION_SUMMARY_LATEST**

**Copy the session summary to root:**

```bash
cp System/Session_History/[Date]/Session_Summary_[Date].md Session_Summary_Latest.md
```

**Or:**

```bash
cp Projects/[Project]/Session_History/[Date]/Session_Summary_[Date].md Session_Summary_Latest.md
```

**Announce:** "Updated Session_Summary_Latest.md"

---

### **Step 5: Update PROJECT_STATUS.md**

**Update relevant sections:**
- Mark completed items with ✅
- Update progress percentages
- Add new accomplishments
- Update "Last Updated" date
- Update "Next Session Priority" section

**Announce:** "Updated PROJECT_STATUS.md with session progress"

---

### **Step 6: Commit to Git**

**Create comprehensive commit:**

```bash
git add -A && git commit -m "Session [Date]: [Brief description]

[Detailed explanation of what was accomplished]

Major Accomplishments:
1. [Accomplishment]
2. [Accomplishment]
3. [Accomplishment]

Files Created:
- [File]
- [File]

Files Modified:
- [File]
- [File]

Next: [What's next]"
```

**Announce:** "Committed all changes to git"

---

### **Step 7: Confirm Completion**

**Display checklist:**

```markdown
## ✅ Session End Protocol Complete

- ✅ Tasks updated ([task file names])
- ✅ Context created (context_for_next_session.md)
- ✅ Summary created (Session_Summary_[Date].md)
- ✅ Latest updated (Session_Summary_Latest.md)
- ✅ PROJECT_STATUS updated
- ✅ Git committed ([N] commits)

---

## 📊 Session Summary

**Duration:** ~[N] hours
**Focus:** [What we worked on]
**Major Accomplishments:**
1. ✅ [Accomplishment]
2. ✅ [Accomplishment]
3. ✅ [Accomplishment]

**Files Created:** [N]
**Files Modified:** [N]
**Git Commits:** [N]

**Status:** [Overall status]
**Next Session Focus:** [What to work on next]

---

Thank you! Session end protocol complete. 🎯
```

---

## 🔄 Mid-Session Context Refresh

**If session is long or context needs refresh:**

**User runs:** `cr`

**AI should:**
1. Briefly summarize progress so far
2. Confirm current focus
3. Check if context is still appropriate
4. Ask if different files need to be loaded
5. Continue working

**Format:**
```markdown
## 🔄 Context Refresh

**Session started:** [HH:MM]
**Current time:** [HH:MM]
**Duration so far:** ~[N] hours

**Progress this session:**
- ✅ [Completed]
- ✅ [Completed]
- 🔨 [In progress]

**Current focus:** [What we're working on now]
**Context loaded:** [Level 1 + Level 2 + Level 3]

**Continue with current focus?** Or switch to something else?
```

---

## 📊 Session Types & History Location

### **Development Session (Building Apex)**
- **Focus:** System architecture, infrastructure
- **History:** `Users/Len/Session_History/Development/[Date]/`
- **Example:** Setting up Obsidian Bases, restructuring files

### **Project Session (Using Apex)**
- **Focus:** Actual project work
- **History:** `Projects/[Project]/Session_History/[Date]/`
- **Example:** Working with Bronwyn, designing DSNNW combat

---

## ⚠️ Important Notes

### **Always Create Both Files:**
- context_for_next_session.md (what's next)
- Session_Summary_[Date].md (what happened)

### **Always Update:**
- Task files (immediate progress)
- PROJECT_STATUS.md (overall status)
- Session_Summary_Latest.md (for next session start)

### **Always Commit:**
- Frequent commits during session
- Comprehensive commit at session end
- Clear, descriptive messages

### **Always Confirm:**
- Display completion checklist
- Show session summary
- Confirm all steps completed

---

## 🔗 Related Files

**For context loading:**
- [[Apex_Overview]] - What is Apex
- [[AI_Instructions]] - How AI should work

**For knowledge management:**
- [[Knowledge_Persistence_Protocol]] - How to capture learnings

**For file organization:**
- [[File_Organization_Rules]] - Where to store files
- [[Naming_Conventions]] - How to name files

---

**Follow this protocol for every session start and end.**
