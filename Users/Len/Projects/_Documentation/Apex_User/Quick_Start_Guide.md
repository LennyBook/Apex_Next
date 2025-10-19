---
doc_type: apex_user
topics: ['quick-start', 'getting-started', 'guide']
audience: user
status: complete
---

# Apex Next - Quick Start Guide

**Created:** 2025-10-01
**Purpose:** Step-by-step guide to start working in Apex Next

---

## Starting a New Session

### **Step 1: Open Windsurf**

**Option A: From Terminal**
```bash
cd /Users/len/Apex_Next
windsurf .
```

**Option B: From Windsurf UI**
```
File → Open Folder → /Users/len/Apex_Next
```

---

### **Step 2: Start New Chat**

**In Windsurf chat, type:**
```
/start

Read these files:
1. Apex_Next/Session_Summary_2025-10-01.md
2. Apex_Next/README.md
3. /Users/len/windsurf_rules_for_len.md

We're continuing Apex Next implementation.
What should we work on today?
```

**AI will:**
- ✅ Load context from session summary
- ✅ Understand system overview
- ✅ Apply your work style rules
- ✅ Ask what you want to work on

---

### **Step 3: Verify Context**

**AI should respond with:**
```
✅ Context loaded!

Last session: 2025-10-01
Completed: System design, templates, documentation
Status: Ready to implement

What do you want to work on today?
- Set up Obsidian?
- Create more templates?
- Migrate content?
- Test workflow?
```

**Check that AI:**
- ✅ Uses icons (✅ 🔨 📋 ⚠️ 💡)
- ✅ Uses British English
- ✅ Remembers your name (Len)
- ✅ Knows the project (Apex Next)

**If anything wrong:** Type `/health` to check

---

## Common Commands

### **Session Management**
```
/start          - Start new session (load context)
/end            - End session (save work, create summary)
/health         - Check if context is intact
/refresh        - Reload context if degrading
```

### **Task Management**
```
/tasks          - Show all tasks for current project
/next           - Suggest what to work on next
/done [task]    - Mark task as complete
```

### **Content Creation**
```
/article        - Create new article (uses template)
/social         - Create social media posts
/export html    - Export article to website format
/export pdf     - Export article to PDF
/export all     - Export to all formats
```

---

## File Locations

### **Essential Files:**
```
/Users/len/Apex_Next/
├── README.md                           # System overview
├── Quick_Start_Guide.md                # This file
├── Session_Summary_2025-10-01.md       # Last session summary
├── Session_Log_2025-10-01.md           # Detailed session log
│
├── System/                             # System documentation
│   ├── Voice_Profile_System.md
│   ├── Content_Export_System.md
│   └── Task_Dependency_System.md
│
├── Templates/                          # Content templates
│   └── article_template.md
│
├── Prompts/                            # AI prompts
│   ├── context_refresh.md
│   └── health_check.md
│
└── Guides/                             # How-to guides
    └── (to be created)

/Users/len/
├── Apex_Transition_Plan.md             # Transition strategy
└── windsurf_rules_for_len.md           # AI behavior rules
```

---

## Testing the Workflow

### **Test 1: Fresh Session Start**

1. **Open new Windsurf window**
   - File → New Window
   - File → Open Folder → `/Users/len/Apex_Next`

2. **Start chat with:**
   ```
   /start
   
   Read:
   - Apex_Next/Session_Summary_2025-10-01.md
   - Apex_Next/README.md
   - /Users/len/windsurf_rules_for_len.md
   
   Ready to continue Apex Next implementation.
   ```

3. **Verify AI responds correctly:**
   - Uses icons ✅
   - Uses British English ✅
   - Knows your name (Len) ✅
   - Knows the project ✅

4. **If correct:** ✅ Workflow works!
5. **If wrong:** Type `/health` to diagnose

---

### **Test 2: Health Check**

**Type:**
```
/health
```

**AI should answer:**
1. What's my name? (Len)
2. What's my date format? (DD/MM/YYYY)
3. What's my language? (British English)
4. Do I use questions in posts? (No, unless specified)
5. What icons should you use? (✅ 🔨 📋 ⚠️ 💡)
6. What's my tone? (Conversational, direct, thoughtful)

**If all correct:** ✅ Context intact
**If any wrong:** Type `/refresh`

---

### **Test 3: Context Refresh**

**Type:**
```
/refresh
```

**AI should:**
1. Read `Prompts/context_refresh.md`
2. Reload all critical context
3. Confirm restoration
4. Resume work

**Verify:**
- Uses icons again ✅
- Uses British English ✅
- Remembers preferences ✅

---

## Next Steps After Testing

### **Once Workflow Confirmed:**

1. **Set up Git**
   ```bash
   cd /Users/len/Apex_Next
   git init
   git add .
   git commit -m "Initial commit: Apex Next foundation"
   ```

2. **Create more templates**
   - Hub template
   - Task template
   - Session summary template

3. **Set up Obsidian**
   - Download and install
   - Create vault at `/Users/len/MyWork`
   - Install plugins (Tasks, Dataview)

4. **Begin migration**
   - Start with social media content
   - Test with real work
   - Refine based on usage

---

## Troubleshooting

### **Problem: AI doesn't load context**

**Solution:**
```
Manually share files:

"Read these files:
1. /Users/len/Apex_Next/Session_Summary_2025-10-01.md
2. /Users/len/Apex_Next/README.md
3. /Users/len/windsurf_rules_for_len.md

Then tell me what you understand."
```

---

### **Problem: AI uses American English**

**Solution:**
```
/health

If fails, then:
/refresh
```

---

### **Problem: AI stops using icons**

**Solution:**
```
"You stopped using icons. This indicates context degradation.

/refresh"
```

---

### **Problem: Context severely degraded**

**Solution:**
```
Don't try to fix - start fresh:

1. Type: /end (if AI can still function)
2. Or manually save work
3. Close chat
4. Open new chat
5. Start fresh with /start
```

---

## Working Session Example

### **Morning Session (2-3 hours):**

**09:00 - Start**
```
/start
[Load context]
"I want to work on creating hub templates today"
```

**09:00-11:00 - Work**
- Create templates
- Test with examples
- Refine based on feedback

**11:00 - Health Check**
```
/health
[Verify context still good]
```

**11:00-11:30 - Continue or End**

**Option A: Continue**
```
/refresh (preventive)
Continue working
```

**Option B: End Clean**
```
/end
[AI creates summary, updates files]
Take break
```

---

## Key Principles

### **1. Start Clean**
- Load context at session start
- Verify with health check
- Don't assume AI remembers

### **2. Save Incrementally**
- Update files every 30 minutes
- Don't wait until end
- Lose max 30 minutes, not hours

### **3. Monitor Health**
- Check every 2 hours
- Watch for missing icons
- Refresh preventively

### **4. End Properly**
- Use `/end` command
- Let AI create summary
- Don't just close chat

### **5. Prevention > Cure**
- Shorter sessions (2-3 hours)
- Or preventive refreshes
- End after milestones
- Start fresh for new projects

---

## Success Indicators

**Session is going well if:**
- ✅ AI uses icons consistently
- ✅ AI uses British English
- ✅ AI remembers your preferences
- ✅ AI quotes what you said
- ✅ AI asks clarifying questions
- ✅ AI pushes back on bad ideas
- ✅ Work is being saved incrementally

**Session is degrading if:**
- ⚠️ Icons disappear
- ⚠️ American English appears
- ⚠️ AI forgets preferences
- ⚠️ AI makes assumptions
- ⚠️ AI contradicts earlier statements
- ⚠️ Responses become generic

**Take action immediately if degrading.**

---

## Remember

- **Ask questions** - AI should clarify, not assume
- **Save often** - Every 30 minutes
- **Monitor health** - Every 2 hours
- **End cleanly** - Use `/end` command
- **Start fresh** - Load context properly

**The system works if you follow the process.**

---

**Ready to start working!**

Next: Open new Windsurf window and test this workflow.
