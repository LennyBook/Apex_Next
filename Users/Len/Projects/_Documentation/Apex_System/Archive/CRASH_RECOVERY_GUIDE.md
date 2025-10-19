---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Crash Recovery Guide - For AI Assistants

**Purpose:** Guide for AI to recover session context after unexpected crashes  
**Created:** 2025-10-05  
**Last Updated:** 2025-10-05  
**Status:** Active procedure

---

## 🚨 When to Use This Guide

**Use this guide when:**
- Session crashes unexpectedly (errors, freezes, disconnects)
- User reports "session crashed" or "lost context"
- User asks to "recover what we were doing"
- Session ended without proper `/end` command
- No Session_Summary file exists for the crashed session

---

## ✅ Recovery Procedure

### **Step 1: Identify Last Successful Session**

**Check session history:**
```bash
ls -la /Users/len/Apex_Next/System/Session_History/
```

**Look for:**
- Most recent dated folder with Session_Summary file
- This is the last properly ended session
- Everything after this needs recovery

---

### **Step 2: Analyze Git Commits**

**Git commits are the PRIMARY source of truth for crash recovery.**

**Run this command:**
```bash
cd /Users/len/Apex_Next
git log --since="[LAST_SESSION_DATE] [LAST_SESSION_TIME]" --pretty=format:"%h | %ad | %s" --date=format:"%Y-%m-%d %H:%M"
```

**Example:**
```bash
git log --since="2025-10-04 11:27" --pretty=format:"%h | %ad | %s" --date=format:"%Y-%m-%d %H:%M"
```

**This shows:**
- Every file created/modified since last session
- Commit messages describe what was done
- Timestamps show work progression
- Complete audit trail of all work

---

### **Step 3: Count Commits**

**How many commits since last session?**
```bash
git log --since="[LAST_SESSION_DATE] [LAST_SESSION_TIME]" --oneline | wc -l
```

**This tells you:**
- Volume of work done
- Whether crash was early or late in session
- How much context needs recovery

---

### **Step 4: Read User's .zshrc**

**Check session management system:**
```bash
cat /Users/len/.zshrc
```

**Look for:**
- `ss()` function - Session start format
- `se()` function - Session end format
- `cr()` function - Context refresh format
- `hc()` function - Health check format

**This shows:**
- How user normally starts/ends sessions
- What files should be read at session start
- Expected session boundaries

---

### **Step 5: Check PROCESSING_STATUS.md**

**Read the processing tracker:**
```bash
cat /Users/len/Downloads/To\ Bring\ into\ Apex\ Next/PROCESSING_STATUS.md
```

**This shows:**
- What files were being processed
- What's been moved to PROCESSED/
- What's still pending
- Current progress percentage

---

### **Step 6: Check Session_Summary_Latest.md**

**Read the latest summary:**
```bash
cat /Users/len/Apex_Next/Session_Summary_Latest.md
```

**This shows:**
- What was accomplished in last successful session
- What was planned for next session
- Current priorities
- Known issues or decisions

---

### **Step 7: Reconstruct Session Timeline**

**Using Git commits, create timeline:**

1. **Group commits by time period:**
   - Morning work (06:00-12:00)
   - Afternoon work (12:00-18:00)
   - Evening work (18:00-24:00)

2. **Identify major work blocks:**
   - Related commits (same topic/file)
   - System changes (structure, config)
   - Content creation (documentation, code)
   - File processing (PROCESSED/ moves)

3. **Extract key decisions:**
   - Look for commit messages with "Add", "Create", "Design"
   - These indicate new decisions or directions
   - Note any "Fix" or "Update" commits (refinements)

---

### **Step 8: Check for Incomplete Work**

**Look for signs of interrupted work:**

1. **Uncommitted changes:**
   ```bash
   git status
   ```

2. **Files in Downloads folder:**
   ```bash
   ls -la /Users/len/Downloads/To\ Bring\ into\ Apex\ Next/Dropbox\ Paper\ Files/
   ```

3. **Empty folders in Apex_Next:**
   ```bash
   find /Users/len/Apex_Next/Projects -type d -empty
   ```

---

### **Step 9: Create Recovery Summary**

**Tell the user what you found:**

```markdown
## ✅ Session Context Recovered

**Last successful session:** [DATE] [TIME]  
**Commits since then:** [NUMBER] commits  
**Duration:** ~[HOURS] hours

**What was accomplished:**
- [Major achievement 1]
- [Major achievement 2]
- [etc.]

**What was in progress when crash occurred:**
- [Incomplete task 1]
- [Incomplete task 2]

**Files created:**
- [List key files from commits]

**Decisions made:**
- [Key decisions from commit messages]

**Ready to continue from:** [Last completed task]
```

---

### **Step 10: Offer Next Steps**

**Ask user:**
```markdown
**Should I:**
1. Create Session_Summary for crashed session (document what was done)?
2. Continue where we left off (resume incomplete work)?
3. Both (summary first, then continue)?

**Your call - what would you prefer?**
```

---

## 📋 Example Recovery (Real Case: 05-Oct-2025)

### **Situation:**
- Session crashed at ~17:40 CEST
- User reported Cascade errors when viewing PDFs
- No session summary created
- User asked: "How can I recover what we were doing?"

### **Recovery Steps Taken:**

1. **Identified last session:** 04-Oct-2025, 11:27 CEST
2. **Ran Git log:** Found 33 commits since last session
3. **Analyzed commits:** Grouped into work blocks:
   - Voice profile system (7 commits)
   - AI mode system (1 commit)
   - Online strategy (1 commit)
   - Obsidian docs (2 commits)
   - Workflow analysis (5 commits)
   - Templates (1 commit)
   - Scripts (1 commit)
   - Dropbox Paper processing (2 commits)

4. **Checked PROCESSING_STATUS.md:** 39 files processed total
5. **Read Session_Summary_Latest.md:** Last session ended with DSNNW complete
6. **Reconstructed timeline:** 
   - Morning: Voice profile work
   - Afternoon: Workflow analysis, Dropbox Paper processing
   - Evening: Client work discussion (crashed during this)

7. **Identified incomplete work:**
   - Computer Work folder analysis started but not completed
   - Finance system discussion in progress
   - Client structure design discussed but not implemented

8. **Created recovery summary:** Documented all 33 commits
9. **Offered next steps:** Create session summary, then continue

### **Result:**
- ✅ Full context recovered
- ✅ No work lost
- ✅ User confident in recovery
- ✅ Ready to continue

---

## 🎯 Why Git Commits Are Reliable

### **Git commits capture:**
1. **Every file change** - Nothing is lost
2. **Timestamps** - Exact work timeline
3. **Descriptions** - What was done and why
4. **Atomic changes** - Each commit is complete work unit
5. **Immutable history** - Can't be corrupted by crash

### **Git commits DON'T capture:**
1. ❌ Conversation context (what was discussed)
2. ❌ Decisions not yet implemented (plans)
3. ❌ User's current mental state
4. ❌ Uncommitted work in progress

### **Solution:**
- Commits show WHAT was done
- User can provide CONTEXT for why
- Together = complete recovery

---

## ⚠️ Common Pitfalls

### **Don't:**
1. ❌ Assume you know what user was doing without checking commits
2. ❌ Rely only on file timestamps (Git is more reliable)
3. ❌ Skip reading PROCESSING_STATUS.md
4. ❌ Forget to check for uncommitted changes
5. ❌ Create summary without user confirmation

### **Do:**
1. ✅ Always check Git commits first
2. ✅ Count commits to gauge work volume
3. ✅ Read commit messages carefully
4. ✅ Group related commits together
5. ✅ Ask user to confirm your understanding
6. ✅ Offer to create session summary

---

## 📝 Template: Recovery Response

```markdown
## ✅ Session Context Recovered

**I've analyzed the Git commits since your last session.**

**Last successful session:** [DATE] [TIME]  
**Commits since then:** [NUMBER] commits  
**Work period:** ~[HOURS] hours

---

## 📊 What Was Accomplished

### **[Major Work Block 1]:**
- [Achievement 1]
- [Achievement 2]

### **[Major Work Block 2]:**
- [Achievement 1]
- [Achievement 2]

[etc.]

---

## 🔄 What Was In Progress When Crash Occurred

**Context:** [Describe what was being discussed/worked on]

**Decisions Made:**
- ✅ [Decision 1]
- ✅ [Decision 2]

**Next Steps (Not Completed):**
- ⏳ [Incomplete task 1]
- ⏳ [Incomplete task 2]

---

## ✅ I Have Complete Context

**From Git commits + session history, I understand:**
1. ✅ [Key understanding 1]
2. ✅ [Key understanding 2]
3. ✅ [Key understanding 3]

**Ready to continue where we left off.**

---

## 🎯 Next Action

**Should I:**
1. **Create Session_Summary** for crashed session (document work)?
2. **Continue immediately** with [next task]?
3. **Both** (summary first, then continue)?

**Your call?**
```

---

## 🔧 Useful Commands for Recovery

### **Git Analysis:**
```bash
# Commits since date/time
git log --since="YYYY-MM-DD HH:MM" --oneline

# Commits with full details
git log --since="YYYY-MM-DD HH:MM" --pretty=format:"%h | %ad | %s" --date=format:"%Y-%m-%d %H:%M"

# Count commits
git log --since="YYYY-MM-DD HH:MM" --oneline | wc -l

# Files changed in period
git log --since="YYYY-MM-DD HH:MM" --name-only --pretty=format: | sort -u

# Detailed diff of changes
git log --since="YYYY-MM-DD HH:MM" -p
```

### **File Analysis:**
```bash
# Check for uncommitted changes
git status

# List session history
ls -la /Users/len/Apex_Next/System/Session_History/

# Check processing status
cat /Users/len/Downloads/To\ Bring\ into\ Apex\ Next/PROCESSING_STATUS.md

# List processed files
ls -la /Users/len/Downloads/To\ Bring\ into\ Apex\ Next/PROCESSED/

# Find recent files
find /Users/len/Apex_Next -type f -mtime -1 -ls
```

---

## 📚 Files to Reference During Recovery

**Always read these:**
1. `/Users/len/Apex_Next/Quick_Context.md` - User preferences
2. `/Users/len/Apex_Next/Session_Summary_Latest.md` - Last session
3. `/Users/len/Downloads/To Bring into Apex Next/PROCESSING_STATUS.md` - Progress
4. `/Users/len/.zshrc` - Session management system

**Check these if needed:**
5. `/Users/len/windsurf_rules_for_len.md` - Work style rules
6. `/Users/len/Apex_Next/System/Config/timezone_context.md` - Time handling
7. Git commit log (as shown above)

---

## ✅ Success Criteria

**Recovery is successful when:**
1. ✅ You can list all commits since last session
2. ✅ You can describe what was accomplished
3. ✅ You can identify what was in progress
4. ✅ You understand the context of discussions
5. ✅ User confirms your understanding is correct
6. ✅ You're ready to continue work

---

## 🎯 Remember

**Git commits are your friend:**
- They never lie
- They're always complete
- They're timestamped accurately
- They survive any crash
- They're the single source of truth

**When in doubt:**
- Check Git commits first
- Ask user to confirm
- Create session summary to preserve context
- Then continue work

---

**This guide ensures no work is ever lost, even after crashes.**
