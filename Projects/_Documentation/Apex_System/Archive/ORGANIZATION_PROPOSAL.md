---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Apex Next - File Organization Proposal

**Created:** 2025-10-02 12:51  
**Purpose:** Organize root directory files into logical locations

---

## 📂 Current State (Root Directory)

**Too many files in root:**
- 15 markdown files
- Mix of guides, summaries, references, and temporary files
- Hard to find what you need
- No clear organization

---

## 🎯 Proposed Organization

### **Keep in Root (Essential Files Only):**
```
Apex_Next/
├── README.md                    ← Main entry point
├── Quick_Context.md             ← Essential for session start
├── STRUCTURE.md                 ← Folder structure reference
├── Session_Summary_Latest.md    ← Current session link
└── .gitignore                   ← Git configuration
```

### **Move to Documentation/:**
```
Documentation/
├── Guides/
│   ├── Quick_Start_Guide.md
│   ├── TASK_MANAGEMENT_GUIDE.md
│   ├── SESSION_MANAGEMENT_EXPLAINED.md
│   ├── BASES_QUICK_START.md
│   └── QUICK_COMMANDS.md
│
├── Strategy/
│   ├── OBSIDIAN_BASES_STRATEGY.md
│   └── README_NEXT_STEPS.md
│
└── Reference/
    └── ANSWERS_2025-10-02.md (or archive)
```

### **Move to Sessions/:**
```
Sessions/
├── 2025-10-01/
│   ├── Session_Summary_2025-10-01.md
│   └── Session_Log_2025-10-01.md
│
└── 2025-10-02/
    └── Session_Summary_2025-10-02.md
```

---

## 📋 Detailed Reorganization Plan

### **1. Create Documentation Structure**
```bash
mkdir -p Documentation/Guides
mkdir -p Documentation/Strategy
mkdir -p Documentation/Reference
```

### **2. Move Guides**
```bash
mv TASK_MANAGEMENT_GUIDE.md Documentation/Guides/
mv SESSION_MANAGEMENT_EXPLAINED.md Documentation/Guides/
mv BASES_QUICK_START.md Documentation/Guides/
mv QUICK_COMMANDS.md Documentation/Guides/
mv Quick_Start_Guide.md Documentation/Guides/
```

### **3. Move Strategy Documents**
```bash
mv OBSIDIAN_BASES_STRATEGY.md Documentation/Strategy/
mv README_NEXT_STEPS.md Documentation/Strategy/
```

### **4. Move/Archive Reference Documents**
```bash
mv ANSWERS_2025-10-02.md Documentation/Reference/
# Or move to Sessions/2025-10-02/ if it's session-specific
```

### **5. Organize Session Files**
```bash
mkdir -p Sessions/2025-10-01
mkdir -p Sessions/2025-10-02

mv Session_Summary_2025-10-01.md Sessions/2025-10-01/
mv Session_Log_2025-10-01.md Sessions/2025-10-01/
mv Session_Summary_2025-10-02.md Sessions/2025-10-02/
```

### **6. Update Session_Summary_Latest.md**
```bash
# Update to point to new location
cp Sessions/2025-10-02/Session_Summary_2025-10-02.md Session_Summary_Latest.md
```

---

## 🔄 Files That Need Path Updates

**After moving files, update references in:**

### **1. Session Start/End Commands**
- `ss` command references `Session_Summary_Latest.md` ✅ (stays in root)
- `Prompts/session_start.md` references `Session_Summary_Latest.md` ✅ (stays in root)

### **2. Quick_Context.md**
Update any references to moved documentation files.

### **3. README.md**
Update links to documentation:
```markdown
## 📚 Documentation

**Guides:**
- [Quick Start Guide](Documentation/Guides/Quick_Start_Guide.md)
- [Task Management](Documentation/Guides/TASK_MANAGEMENT_GUIDE.md)
- [Session Management](Documentation/Guides/SESSION_MANAGEMENT_EXPLAINED.md)
- [Obsidian Bases Quick Start](Documentation/Guides/BASES_QUICK_START.md)
- [Shell Commands](Documentation/Guides/QUICK_COMMANDS.md)

**Strategy:**
- [Obsidian Bases Strategy](Documentation/Strategy/OBSIDIAN_BASES_STRATEGY.md)
- [Next Steps](Documentation/Strategy/README_NEXT_STEPS.md)

**Sessions:**
- [Latest Session Summary](Session_Summary_Latest.md)
- [All Sessions](Sessions/)
```

---

## 🎯 Benefits

**Cleaner Root:**
- Only 5 essential files in root
- Easy to find what you need
- Clear purpose for each file

**Logical Organization:**
- Guides together
- Strategy documents together
- Sessions archived by date
- Reference materials separate

**Easier Navigation:**
- Know where to look for guides
- Session history organized
- Documentation discoverable

**Better Maintenance:**
- Add new guides to Guides/
- Add new sessions to Sessions/YYYY-MM-DD/
- Archive old reference docs

---

## ⚠️ Considerations

### **Session_Summary_Latest.md Must Stay in Root**
- Referenced by `ss` command
- Referenced by session start prompt
- Symlink or copy, not move

### **Quick_Context.md Must Stay in Root**
- Referenced by session start prompt
- Essential for AI context loading

### **Git History Preserved**
- `git mv` preserves file history
- Use `git mv` instead of `mv` for tracked files

---

## 🚀 Implementation Steps

### **Phase 1: Create Structure (Safe)**
```bash
cd /Users/len/Apex_Next
mkdir -p Documentation/Guides
mkdir -p Documentation/Strategy
mkdir -p Documentation/Reference
mkdir -p Sessions/2025-10-01
mkdir -p Sessions/2025-10-02
```

### **Phase 2: Move Files (Use Git)**
```bash
# Guides
git mv TASK_MANAGEMENT_GUIDE.md Documentation/Guides/
git mv SESSION_MANAGEMENT_EXPLAINED.md Documentation/Guides/
git mv BASES_QUICK_START.md Documentation/Guides/
git mv QUICK_COMMANDS.md Documentation/Guides/
git mv Quick_Start_Guide.md Documentation/Guides/

# Strategy
git mv OBSIDIAN_BASES_STRATEGY.md Documentation/Strategy/
git mv README_NEXT_STEPS.md Documentation/Strategy/

# Reference
git mv ANSWERS_2025-10-02.md Documentation/Reference/

# Sessions
git mv Session_Summary_2025-10-01.md Sessions/2025-10-01/
git mv Session_Log_2025-10-01.md Sessions/2025-10-01/
git mv Session_Summary_2025-10-02.md Sessions/2025-10-02/
```

### **Phase 3: Update Session_Summary_Latest.md**
```bash
cp Sessions/2025-10-02/Session_Summary_2025-10-02.md Session_Summary_Latest.md
```

### **Phase 4: Update README.md**
Add documentation links (see above).

### **Phase 5: Commit**
```bash
git add -A
git commit -m "Reorganize: Move documentation to Documentation/, sessions to Sessions/"
```

---

## 📊 Before vs After

### **Before (Root Directory):**
```
Apex_Next/
├── 15 markdown files (cluttered)
├── Config/
├── Projects/
├── Prompts/
├── System/
├── Tasks/
└── Templates/
```

### **After (Root Directory):**
```
Apex_Next/
├── README.md                    ← Entry point
├── Quick_Context.md             ← Session start
├── STRUCTURE.md                 ← Reference
├── Session_Summary_Latest.md    ← Current session
├── .gitignore
├── Config/
├── Documentation/               ← NEW: All guides
├── Projects/
├── Prompts/
├── Sessions/                    ← NEW: Session history
├── System/
├── Tasks/
└── Templates/
```

---

## ✅ Recommendation

**Implement this organization now:**
1. Clean root directory
2. Logical structure
3. Easy to maintain
4. Scalable for future

**Or wait until next session:**
- Start fresh with clean structure
- Test session start still works
- Verify all references

---

## 🤔 Your Decision

**Option A: Do it now (10 minutes)**
- I'll execute the moves
- Update references
- Commit everything
- Clean for next session

**Option B: Do it next session**
- Start with this as first task
- Fresh context
- Can test thoroughly

**Option C: Modify the proposal**
- Different organization?
- Keep some files in root?
- Different folder names?

---

**What would you like to do?**
