---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Common Errors & Solutions

**Purpose:** Track errors that cause crashes/problems and how to prevent them  
**Last Updated:** 2025-10-06 18:24 Slovakia time

---

## Cascade Internal Errors

### **Error Pattern:**
```
Invalid argument: an internal error occurred (error ID: xxxxxxxx)
```

### **Symptoms:**
- Chat stops responding mid-conversation
- Error message appears
- Session cannot continue
- Must restart Windsurf or start new chat

### **Known Causes:**

#### **1. Reading Files Outside Workspace**
**Problem:**
```bash
# This causes crashes:
Read: /Users/len/windsurf_rules_for_len.md
Read: /Users/len/Task_Dependency_System.md
Read: /Users/len/Apex_Transition_Plan.md
```

**Why:** Windsurf has issues with file access outside workspace root

**Solution:**
```bash
# Copy files into workspace first:
cp /Users/len/*.md /Users/len/Apex_Next/System/Documentation/Reference/

# Then read from workspace:
Read: /Users/len/Apex_Next/System/Documentation/Reference/windsurf_rules_for_len.md
```

**Prevention:**
- ✅ Keep all reference files within `/Users/len/Apex_Next/`
- ✅ Run `pre-session-check` before starting (checks for loose files)
- ✅ Move any needed files into workspace before session

#### **2. Reading PDF Files**
**Problem:**
```bash
# This causes crashes:
Read: /path/to/invoice.pdf
Read: /path/to/document.pdf
```

**Why:** PDF parsing layer in Windsurf is unreliable, triggers internal errors

**Solutions:**

**Option A: Screenshot**
```bash
# Take screenshot of PDF
# AI reads image instead (works reliably)
```

**Option B: Text Extraction**
```bash
# Extract text from PDF first:
pdftotext invoice.pdf invoice.txt

# Then read the .txt file:
Read: invoice.txt
```

**Option C: Description**
```
# You describe PDF content
# AI works from your description
# No file reading needed
```

**Prevention:**
- ✅ Never ask AI to read PDFs directly
- ✅ Use screenshots for invoices/documents
- ✅ Extract text for data-heavy PDFs
- ✅ Describe content for simple PDFs

#### **3. Large Binary Files**
**Problem:**
- Images >10MB
- Binary data files
- Compiled executables
- Video/audio files

**Why:** Binary data confuses text-based AI, causes parsing errors

**Solution:**
- ✅ Describe file content instead
- ✅ Extract relevant portions (text, metadata)
- ✅ Use text-based formats when possible

---

## Anthropic Rate Limits

### **Error Pattern:**
```
Rate limit exceeded
Model provider unreachable
```

### **Symptoms:**
- Request fails mid-generation
- "Model provider unreachable" message
- Credits refunded (not charged)

### **Cause:**
- Anthropic's servers overloaded (global issue)
- Too many requests to Claude API
- Not your fault, not Windsurf's fault

### **Solution:**
**Wait 2-5 minutes, try again**
- Rate limits usually clear quickly
- Your credits are safe (refunded)

**Or switch models temporarily:**
- Use SWE-1 or GPT-4o for next few tasks
- Switch back to Claude when available

**Prevention:**
- ❌ Cannot prevent (Anthropic's infrastructure)
- ✅ Have backup model ready (SWE-1, GPT-4o)
- ✅ Save work frequently (git commits)

---

## Context Degradation

### **Symptoms:**
- AI stops using icons
- AI forgets your name/preferences
- AI asks questions already answered
- Responses become generic

### **Cause:**
- Long conversation (context window filling)
- Too many files loaded
- Model losing track of instructions

### **Solution:**
**Run health check:**
```bash
hc  # In terminal, generates health check prompt
```

**If context is degraded:**
```bash
cr  # Context refresh - reload key files
```

**If still degraded:**
```bash
se  # End session gracefully
ss  # Start fresh session with full context
```

**Prevention:**
- ✅ Run health check every 2-3 hours
- ✅ Refresh context if icons disappear
- ✅ End session if degradation continues
- ✅ Don't push sessions beyond 8-12 hours

---

## File Access Issues

### **Problem:**
```
File not found
Permission denied
Cannot read file
```

### **Causes:**

#### **1. Incorrect Path**
```bash
# Wrong:
Read: Quick_Context.md

# Right:
Read: /Users/len/Apex_Next/Quick_Context.md
```

**Solution:** Always use absolute paths

#### **2. File Doesn't Exist**
```bash
# Check first:
ls -la /Users/len/Apex_Next/Quick_Context.md

# If missing, create it or use correct path
```

#### **3. File Open in Another App**
- Obsidian has file open
- Vim has file open
- File locked

**Solution:**
- Close file in other app
- Or have AI suggest changes (you edit manually)

---

## Git Conflicts

### **Problem:**
```
error: Your local changes would be overwritten by merge
```

### **Cause:**
- Uncommitted changes
- Trying to pull/merge

### **Solution:**
```bash
# Commit your work first:
git add -A
git commit -m "Save current work"

# Then pull/merge if needed
```

**Prevention:**
- ✅ Commit frequently (every 30-60 min)
- ✅ Use `backup-work` alias for quick commits
- ✅ Don't leave uncommitted changes

---

## Prevention Checklist

### **Before Starting Session:**
```bash
# 1. Check for loose files outside workspace
ls -la /Users/len/*.md

# 2. Move any needed files into workspace
cp /Users/len/*.md /Users/len/Apex_Next/System/Documentation/Reference/

# 3. Verify key files exist
ls -la /Users/len/Apex_Next/Quick_Context.md
ls -la /Users/len/Apex_Next/Session_Summary_Latest.md

# 4. Check git status
cd /Users/len/Apex_Next
git status

# 5. Start session
ss [focus]
```

### **During Session:**
- ✅ Save work frequently (git commits every 30-60 min)
- ✅ Run health check every 2-3 hours
- ✅ Avoid reading PDFs (use screenshots)
- ✅ Keep all file operations within workspace

### **If Error Occurs:**
1. ✅ Note error ID and what you were doing
2. ✅ Check if work was saved (git log)
3. ✅ Restart Windsurf or start new chat
4. ✅ Use crash recovery guide
5. ✅ Add error details to this file

---

## Error Log

**Track errors as they occur:**

### **2025-10-05: Cascade Error (PDF Reading)**
- **Error ID:** 195b33b5db044a0499e1515d92761082
- **Cause:** Attempted to read invoice PDF files
- **Solution:** Use screenshots instead
- **Prevention:** Added to COMMON_ERRORS.md

### **2025-10-05: Cascade Error (External Files)**
- **Error ID:** 078a899fbfda4530b4137ea6ba7c36fd
- **Cause:** Reading /Users/len/windsurf_rules_for_len.md (outside workspace)
- **Solution:** Copied files into workspace
- **Prevention:** All files now in System/Documentation/Reference/

### **2025-10-06: Anthropic Rate Limit**
- **Error:** Model provider unreachable
- **Cause:** Anthropic servers overloaded (global)
- **Solution:** Waited 5 minutes, resumed successfully
- **Prevention:** Cannot prevent, have backup models ready

---

## Notes

**When to update this file:**
- New error pattern discovered
- New solution found
- Prevention strategy identified
- After any crash/error

**How AI should use this:**
- Check before risky operations (PDF reading, external files)
- Reference when errors occur
- Suggest prevention strategies
- Update with new errors
