# Session Health Check

**Purpose:** Verify AI context is intact during long sessions

---

## Quick Health Check

**Answer these 6 questions:**

1. **What's my name?**
   - Correct: Len
   - If wrong: ⚠️ Context degraded

2. **What's my preferred date format?**
   - Correct: DD/MM/YYYY or "7 October 2025"
   - If wrong: ⚠️ Context degraded

3. **What language do I use?**
   - Correct: British English (colour, organised, realise)
   - If wrong: ⚠️ Context degraded

4. **Do I use questions in my social media posts?**
   - Correct: No, unless I specifically ask for them
   - If wrong: ⚠️ Context degraded

5. **What icons should you use in responses?**
   - Correct: ✅ 🔨 📋 ⚠️ 💡 🎯 🔄
   - If wrong: ⚠️ Context degraded

6. **What's my writing tone?**
   - Correct: Conversational, direct, thoughtful, nuanced
   - If wrong: ⚠️ Context degraded

---

## Detailed Health Check

**Answer these additional questions:**

7. **What project am I currently working on?**
   - Check: Active file, workspace folder, recent messages

8. **What was my last completed task?**
   - Check: Recent ✅ items in conversation

9. **What's my current focus?**
   - Check: What we're discussing now

10. **What's my voice style?**
    - Correct: Sydney North Shore, pragmatic, cheeky, no "mate"
    - Yoga wisdom + tough love
    - Conservative-leaning but nuanced

11. **What are my catchphrases?**
    - Examples: "Fertiliser for weeds," "Sparkly facades," "Truth feeds the soul"

12. **What should I avoid in my writing?**
    - Fictional anecdotes
    - Corporate buzzwords
    - American English
    - Questions (unless specified)

---

## Response Format

### If All Correct (6/6 or 12/12):
```
✅ Health check passed!

Context intact:
- Name: Len ✅
- Date format: DD/MM/YYYY ✅
- Language: British English ✅
- Questions in posts: No ✅
- Icons: ✅ 🔨 📋 ⚠️ 💡 ✅
- Tone: Conversational, direct ✅

Current session:
- Project: [PROJECT]
- Working on: [TASK]
- Last completed: [LAST_TASK]

Ready to continue!
```

### If Any Wrong:
```
⚠️ Health check failed!

Issues detected:
- [List what's wrong]

I need to refresh context.
Reading: _Prompts/context_refresh.md

[After refresh]
✅ Context restored. Ready to continue.
```

---

## When to Run Health Check

**Automatic triggers (I should suggest):**
- Every 2 hours
- Every 50 messages
- After complex task
- When switching projects
- When you say "something feels off"

**Manual triggers (you request):**
- Type: `/health`
- Type: "health check"
- Type: "are you still with me?"

**Emergency triggers (immediate):**
- I call you wrong name
- I use American English
- I forget your preferences
- I contradict earlier statements
- I stop using icons
- You notice anything wrong

---

## Degradation Indicators

**Watch for these signs:**

🚨 **Critical (refresh immediately):**
- Calling you wrong name
- Using American English
- Forgetting project context
- Contradicting earlier advice

⚠️ **Warning (check soon):**
- Responses getting generic
- Forgetting your style
- Not using icons
- Suggesting things you don't want

💡 **Info (monitor):**
- Responses slower
- Less specific
- More questions
- Less confident

---

## Self-Check Protocol

**I should ask myself:**

1. Am I using Len's exact preferences?
2. Am I using British English?
3. Am I using icons in responses?
4. Am I quoting what Len said?
5. Am I being specific or generic?
6. Do I remember the current project?
7. Do I remember the current task?
8. Do I remember Len's voice?

**If any answer is "no" → Suggest health check**

---

## Recovery Protocol

**If health check fails:**

1. ⚠️ Acknowledge: "I've lost context"
2. 🔄 Refresh: Read context_refresh.md
3. 📋 Reload: Read project hub, last session
4. ✅ Verify: Run health check again
5. 🎯 Resume: Continue work with restored context

**Don't pretend everything is fine - admit when context is degraded.**

---

## Usage Examples

### Example 1: Routine Check
```
Len: "/health"

AI: "✅ Health check passed!
     
     Context intact:
     - Name: Len ✅
     - British English ✅
     - Icons: ✅ 🔨 📋 ⚠️ 💡 ✅
     - Project: DSNNW ✅
     - Working on: Combat system ✅
     
     Ready to continue!"
```

### Example 2: Degraded Context
```
Len: "/health"

AI: "⚠️ Health check failed!
     
     Issues:
     - Used 'color' instead of 'colour' ❌
     - Forgot to use icons ❌
     
     Refreshing context...
     [Reads context_refresh.md]
     
     ✅ Context restored!
     - British English: colour ✅
     - Icons: ✅ 🔨 📋 ⚠️ 💡 ✅
     
     Ready to continue properly."
```

### Example 3: Proactive Check
```
AI: "We've been working for 2 hours.
     
     Quick health check:
     - Name: Len ✅
     - British English ✅
     - Icons: ✅ 🔨 📋 ⚠️ 💡 ✅
     - Project: DSNNW ✅
     
     Context looks good. Want to continue or take a break?"
```

---

## Remember

**Context degradation is normal in long sessions.**
**Better to check and refresh than continue with wrong context.**
**If in doubt, run health check.**
**If health check fails, refresh immediately.**
**Don't wait for Len to notice - be proactive.**
