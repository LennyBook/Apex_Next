---
doc_type: apex_system
topics: [historical, archived]
audience: developer
status: archived
---

# How to Start and End Sessions

**Purpose:** Simple instructions for managing AI sessions across any project  
**Works with:** Windsurf, VS Code + Cline, Cursor, or any AI IDE  
**Last Updated:** 2025-10-06

---

## 🚀 Starting a Session

### **Step 1: Choose Your Focus**

**Available focus options:**
- `apex` - Working on Apex_Next system itself
- `dsnnw` - Deep Sea NN Wars game development
- `fpp` - Futures Present Past game development
- `writing-x` - X posts and social media
- `writing-article` - Articles and long-form writing
- `writing-book` - Book projects
- `client-bronwyn` - Bronwyn Fitzpatrick client work
- `client-tim` - Tim Boyce client work
- `client-[name]` - Any other client (lowercase)
- (no focus) - General session

### **Step 2: Generate Session Start Prompt**

**In terminal, run:**
```bash
ss [focus]
```

**Examples:**
```bash
ss apex              # Working on Apex_Next system
ss dsnnw             # DSNNW game development
ss writing-x         # X posts
ss client-bronwyn    # Bronwyn client work
ss                   # General (no specific focus)
```

### **Step 3: Copy and Paste**

**Terminal will output:**
```
=== 📋 COPY THIS BLOCK ===

/start

Current time: 19:05 Slovakia time
Current date: 06/10/2025
Session type: New session
Focus: [Your Focus]

Read these files (FULL CONTENT):
1. /Users/len/Apex_Next/Quick_Context.md
2. /Users/len/Apex_Next/System/Documentation/Reference/AI_COLLABORATION_GUIDE.md
[... etc ...]

Please confirm (context health check):
- My name: [Len]
- Language: [British English]
[... etc ...]

=== END COPY BLOCK ===
```

**Copy everything between the === lines**

**Paste into your AI chat window (Windsurf, Cline, etc.)**

### **Step 4: AI Responds**

AI will:
- ✅ Load all context files
- ✅ Confirm your details (name, language, date format, icons)
- ✅ Summarize what was accomplished last session
- ✅ Ask what you want to work on today
- ✅ Be ready to continue

---

## 🛑 Ending a Session

### **Step 1: Generate Session End Prompt**

**In terminal, run:**
```bash
se [focus]
```

**Examples:**
```bash
se apex              # End Apex_Next session
se dsnnw             # End DSNNW session
se writing-x         # End X posts session
se client-bronwyn    # End Bronwyn session
se                   # End general session
```

### **Step 2: Copy and Paste**

**Terminal will output:**
```
=== 📋 COPY THIS BLOCK ===

/end

Current time: 19:05 Slovakia time
Current date: 06/10/2025
Focus: [Your Focus]

Please:
1. Create session summary: Session_Summary_2025-10-06.md
   Location: System/Session_History/2025-10-06/
2. Summarize what we accomplished today
3. Note any incomplete tasks
4. List files created/modified
5. Suggest what to focus on next session
6. Copy summary to Session_Summary_Latest.md
7. Commit everything to Git with message: "Session 2025-10-06: [description]"
8. Confirm all actions completed

Thank you!

=== END COPY BLOCK ===
```

**Copy everything between the === lines**

**Paste into your AI chat window**

### **Step 3: AI Handles Everything**

AI will:
- ✅ Create comprehensive session summary
- ✅ Copy it to Session_Summary_Latest.md
- ✅ Commit all work to Git
- ✅ Confirm completion

**You don't need to run any manual commands.**

---

## 🔄 During a Session

### **Health Check (Every 2-3 Hours)**

**In terminal, run:**
```bash
hc
```

**Copy and paste the output into chat**

**AI will verify:**
- ✅ Still remembers your name, preferences
- ✅ Still using icons correctly
- ✅ Still knows current focus
- ✅ Context is healthy

**If context is degraded, refresh it:**

### **Context Refresh**

**In terminal, run:**
```bash
cr
```

**Copy and paste the output into chat**

**AI will:**
- ✅ Re-read all context files
- ✅ Restore full context
- ✅ Continue working

---

## 📋 Quick Reference

### **Commands:**

| Command | Purpose | Example |
|---------|---------|---------|
| `ss [focus]` | Start session | `ss dsnnw` |
| `se [focus]` | End session | `se dsnnw` |
| `hc` | Health check | `hc` |
| `cr` | Context refresh | `cr` |

### **Focus Options:**

| Focus | When to Use |
|-------|-------------|
| `apex` | Working on Apex_Next system |
| `dsnnw` | DSNNW game development |
| `fpp` | Futures Present Past game |
| `writing-x` | X posts, social media |
| `writing-article` | Articles, blog posts |
| `writing-book` | Book projects |
| `client-[name]` | Client work (e.g., `client-bronwyn`) |
| (none) | General work, multiple projects |

---

## 🎯 What Each Focus Does

### **When you use a focus, AI automatically loads:**

**All sessions:**
1. Quick_Context.md (who you are, current status)
2. AI_COLLABORATION_GUIDE.md (how to work with you)
3. voice_profile.md (your writing style)
4. how_len_thinks.md (your thinking patterns)
5. Session_Summary_Latest.md (last session's work)
6. PROJECT_STATUS.md (big picture)
7. DECISIONS.md (settled questions)

**Plus focus-specific files:**

**`ss dsnnw`:**
- Mode: game_design_mode.txt
- Hub: Projects/Games/Deep_Sea_NN_Wars/_Hub.md

**`ss writing-x`:**
- Mode: social_media_mode.txt
- Hub: Projects/Writing/Social_Media/_Hub.md

**`ss writing-article`:**
- Mode: writing_mode.txt
- Hub: Projects/Writing/Articles/_Hub.md

**`ss client-bronwyn`:**
- Mode: technical_mode.txt
- Hub: Projects/Clients/Active/Bronwyn_Fitzpatrick/_Hub.md

**This ensures AI has the right context and mode for your work.**

---

## ✅ Best Practices

### **Do:**
- ✅ Use specific focus when working on one project
- ✅ Run health check every 2-3 hours in long sessions
- ✅ End session properly (creates summary, commits work)
- ✅ Start new session next day (loads previous context)

### **Don't:**
- ❌ Switch focus mid-session (loses context)
- ❌ Skip session end (work not summarized/committed)
- ❌ Forget to copy/paste prompts (AI won't have context)
- ❌ Run manual git commands (AI handles this)

---

## 🔧 Troubleshooting

### **"AI doesn't remember last session"**
**Cause:** Session_Summary_Latest.md not updated  
**Solution:** Last session didn't end properly. Run `se [focus]` to create summary.

### **"AI isn't using icons"**
**Cause:** Context degraded  
**Solution:** Run `hc` to check, then `cr` to refresh if needed.

### **"AI doesn't know about my decisions"**
**Cause:** DECISIONS.md not loaded  
**Solution:** Verify you ran `ss [focus]` and pasted the full prompt.

### **"Work not committed to Git"**
**Cause:** Session didn't end properly  
**Solution:** Run `se [focus]`, paste prompt, AI will commit everything.

---

## 📚 Examples

### **Example 1: Working on DSNNW**

**Morning:**
```bash
# In terminal:
ss dsnnw

# Copy output, paste into Windsurf/Cline chat
# AI loads DSNNW context, asks what to work on
# You: "Let's work on combat system"
# AI: Helps with combat system development
```

**After 3 hours:**
```bash
# In terminal:
hc

# Copy output, paste into chat
# AI confirms context is healthy, continues working
```

**Evening:**
```bash
# In terminal:
se dsnnw

# Copy output, paste into chat
# AI creates summary, updates latest, commits to Git
# Done - ready for tomorrow
```

### **Example 2: Writing X Posts**

**Afternoon:**
```bash
# In terminal:
ss writing-x

# Copy output, paste into chat
# AI loads social media mode, voice profile
# You: "Help me write 3 X posts about AI and creativity"
# AI: Writes in your voice, matches your style
```

**Done:**
```bash
# In terminal:
se writing-x

# Copy output, paste into chat
# AI saves work, commits, ready for next session
```

### **Example 3: Client Work**

**Start:**
```bash
# In terminal:
ss client-bronwyn

# Copy output, paste into chat
# AI loads technical mode, Bronwyn's profile
# You: "Log 2 hours of work on email migration"
# AI: Updates work log, calculates billing
```

**End:**
```bash
# In terminal:
se client-bronwyn

# Copy output, paste into chat
# AI saves everything, commits securely
```

---

## 🎓 Learning to Write Good Prompts

### **Instead of:**
```
"Work on combat system"
```

### **Try:**
```
"Work on DSNNW combat system:
1. Review current damage calculation in Code/combat.py
2. Implement critical hit system (2x damage)
3. Add weapon type bonuses (rock/paper/scissors)
4. Test with sample battles
5. Commit when working

Show me the current code first."
```

### **Why This is Better:**
- ✅ Specific (exact file, exact features)
- ✅ Structured (numbered steps)
- ✅ Complete (all requirements)
- ✅ Verifiable (show first, then implement)
- ✅ Safe (commit when working)

### **Pattern:**
1. **What** (specific task)
2. **Where** (exact location/file)
3. **How** (steps to follow)
4. **Verify** (show/confirm before executing)
5. **Save** (commit when done)

**The more specific you are, the better AI performs.**

---

## 🚀 Platform Independence

**These commands work with:**
- ✅ Windsurf (current)
- ✅ VS Code + Cline (future)
- ✅ Cursor
- ✅ Any AI IDE that can read files

**Your session system is portable.**

**If you switch platforms:**
1. Install new IDE (VS Code, Cursor, etc.)
2. Install AI extension (Cline, Continue, etc.)
3. Run `ss [focus]` in terminal
4. Paste into new AI chat
5. Everything works the same

**No lock-in. Your system travels with you.**

---

## ✅ Summary

**To start working:**
```bash
ss [focus]  # Generate prompt
# Copy, paste into AI chat
# AI loads context, ready to work
```

**To end session:**
```bash
se [focus]  # Generate prompt
# Copy, paste into AI chat
# AI saves everything, commits, done
```

**That's it. Simple, portable, reliable.**

---

**For more details, see:**
- `AI_COLLABORATION_GUIDE.md` - How AI should work with you
- `Quick_Context.md` - Your current status
- `PROJECT_STATUS.md` - All projects overview
- `DECISIONS.md` - Key decisions log
