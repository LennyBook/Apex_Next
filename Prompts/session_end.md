# Session End Prompt

**Purpose:** Properly end session, save work, create summary

---

## Copy/Paste This to End Session:

```
/end

Current time: [YOUR TIME] Slovakia time
Session duration: [START TIME] - [END TIME]

Please:
1. Create session summary in Sessions/[DATE]-summary.md
2. List what we accomplished today
3. List key decisions made
4. Update any task files with completed items
5. Note what to work on next session
6. Suggest git commit message

Save all work properly.
```

---

## What to Fill In:

**Current time:** e.g., "17:00"
**Session duration:** e.g., "09:00 - 17:00" (8 hours)

---

## Expected Response:

AI should:

```
✅ Ending session properly...

Session Summary:
- Started: 09:00 CET
- Ended: 17:00 CET
- Duration: 8 hours

Accomplished Today:
- [List of completed work]

Key Decisions:
- [Important choices made]

Files Updated:
- [List of files modified]

Next Session:
- [What to work on next]

Git Commit Suggestion:
"Session 2025-10-01: [Brief description of work]"

Everything saved. Session ended cleanly.
```

---

## If You Need to End Quickly:

```
/end

Time: 17:00
Quick summary please, I need to stop now.
```

---

## Emergency End (Context Degraded):

**If AI is not functioning properly:**

1. **Don't trust AI to save properly**
2. **Manually save your work:**
   - Copy important text to files
   - Note what you accomplished
   - Save any code changes

3. **Close chat**

4. **Next session:**
   - Start fresh
   - Manually create summary
   - Continue from there
