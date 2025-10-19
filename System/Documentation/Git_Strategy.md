# Apex Next - Git Strategy

**Date:** 2025-10-19  
**Status:** Active

---

## Overview

**Git is used to protect all important work with automatic, silent commits.**

### Two-Tier Strategy:

1. **Main Apex Repo** → System files (scripts, docs, templates)
2. **Per-Project Repos** → Each important project (games, writing, etc.)

---

## Main Apex Repository

### **What's Tracked:**

```
/Users/len/Apex_Next/
├── System/              ✅ Scripts, documentation, templates
├── .obsidian/           ✅ Plugin configs, buttons, settings
├── .gitignore           ✅ Git configuration
└── Users/               ❌ NOT tracked (see per-project repos)
```

### **Purpose:**
- Protect system infrastructure
- Version control for scripts and automation
- Rollback when AI makes mistakes
- Pre-commit validation

### **Who Commits:**
- **AI (Cascade):** When making system changes
- **You:** Never (handled automatically)

---

## Per-Project Repositories

### **What Gets Its Own Repo:**

**Important projects that need version history:**
- Games (code + story + assets)
- Writing projects (novels, articles)
- Research projects
- Any work you want to protect

**Don't need separate repo:**
- Consulting notes (Syncthing + Time Machine sufficient)
- Temporary scratch files
- Quick notes

### **How to Set Up:**

**When starting a new important project:**

```bash
# Navigate to project folder
cd /Users/len/Apex_Next/Users/Len/Projects/Games/MyNewGame

# Initialize Git
git init

# Create initial commit
git add .
git commit -m "Initial commit: MyNewGame"
```

**That's it! Obsidian Git will auto-commit from now on.**

---

## Obsidian Git Configuration

### **Settings (Already Configured):**

```json
{
  "autoSaveInterval": 10,           // Auto-commit every 10 minutes
  "disablePopups": true,             // NO POPUPS ✅
  "showErrorNotices": false,         // Silent operation
  "autoPullInterval": 0,             // No auto-pull (local only)
  "autoPushInterval": 0,             // No auto-push (local only)
  "disablePush": true                // Prevent accidental push
}
```

### **What It Does:**

✅ **Auto-commits every 10 minutes** (if changes exist)  
✅ **Completely silent** (no popups, no notifications)  
✅ **Local only** (no GitHub, no remote)  
✅ **Protects your work** (full version history)  

---

## Workflow

### **Normal Work (You):**

1. **Open Obsidian**
2. **Work on files** (edit, create, delete)
3. **Save** (Cmd+S or auto-save)
4. **Obsidian Git auto-commits** (every 10 min, silently)
5. **Continue working** (no interruption)

**You never think about Git!**

---

### **System Changes (AI):**

1. **AI edits script** (e.g., calendar sync)
2. **AI commits** with detailed message
3. **You see nothing** (silent operation)
4. **System protected** (can rollback if broken)

---

### **Rollback (When Needed):**

**If file gets corrupted or deleted:**

1. **Tell AI:** "File X got corrupted, restore from yesterday"
2. **AI runs Git commands** to find and restore
3. **File restored** (you never touch Git)

**Example:**
```
You: "My game story file got deleted, can you restore it?"
AI: "Checking Git history... Found it from 2 hours ago. Restored!"
```

---

## Protection Layers

### **Layer 1: Obsidian Undo**
- **Scope:** Recent changes (limited)
- **Speed:** Instant
- **Use:** Quick undo of last few edits

### **Layer 2: Git History**
- **Scope:** All changes ever made
- **Speed:** Seconds (via AI)
- **Use:** Restore deleted files, rollback bad changes

### **Layer 3: Syncthing Versioning**
- **Scope:** Files synced across devices
- **Speed:** Minutes
- **Use:** Restore from another device

### **Layer 4: Time Machine**
- **Scope:** Entire system
- **Speed:** Minutes to hours
- **Use:** Last resort, system-level restore

---

## Examples

### **Example 1: Game Project**

**Setup:**
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Games/SpaceAdventure
git init
git add .
git commit -m "Initial commit"
```

**Structure:**
```
SpaceAdventure/
├── .git/                    (Git repo)
├── story/
│   ├── chapter1.md
│   ├── chapter2.md
│   └── characters.md
├── code/
│   └── game.py
└── assets/
    └── images/
```

**Protection:**
- ✅ Every file auto-committed every 10 min
- ✅ Full version history
- ✅ Can restore any file anytime
- ✅ Isolated from other projects

---

### **Example 2: Consulting Work**

**Setup:**
```
Consulting/
├── Clients/
│   └── Bronwyn_Fitzpatrick/
│       └── Bronwyn_Fitzpatrick.md
└── (NO .git folder)
```

**Protection:**
- ✅ Syncthing syncs across devices
- ✅ Time Machine backs up
- ✅ Simple, no Git needed

**Why no Git:**
- Client notes don't need version history
- Syncthing handles sync
- Simpler workflow

---

## Benefits

### **For You:**

✅ **Zero Git knowledge needed** - AI handles everything  
✅ **No popups** - Silent operation  
✅ **Full protection** - All important work versioned  
✅ **Easy restore** - Just ask AI  
✅ **No manual commits** - Automatic  

### **For AI:**

✅ **Can rollback mistakes** - When breaking scripts  
✅ **See change history** - Understand what changed  
✅ **Restore files** - Help you recover work  
✅ **Pre-commit validation** - Catch errors early  

---

## Git Commands (For Reference)

**You don't need these - AI runs them for you!**

### **See Recent Changes:**
```bash
cd /Users/len/Apex_Next
git log --oneline -10
```

### **Restore File:**
```bash
git checkout <commit-hash> path/to/file
```

### **See What Changed:**
```bash
git diff <commit-hash> path/to/file
```

### **List All Commits for File:**
```bash
git log --follow path/to/file
```

---

## Troubleshooting

### **"I deleted a file by accident"**

**Solution:**
1. Tell AI: "I deleted [filename], restore it"
2. AI checks Git history
3. AI restores file

---

### **"File got corrupted"**

**Solution:**
1. Tell AI: "File [filename] is corrupted, restore from [time]"
2. AI finds last good version
3. AI restores it

---

### **"I want to see what changed"**

**Solution:**
1. Tell AI: "Show me what changed in [filename] today"
2. AI shows Git diff
3. You review changes

---

## Summary

**Simple strategy:**
- ✅ System files → Main Apex Git (AI manages)
- ✅ Important projects → Per-project Git (auto-commits)
- ✅ Consulting → Syncthing only (simpler)
- ✅ Everything silent → No popups
- ✅ AI handles Git → You never touch it

**Result:**
- Full protection for all important work
- Zero Git complexity for you
- Easy rollback when needed
- Clean, silent workflow

---

**Questions? Just ask AI to restore/rollback/show changes!**
