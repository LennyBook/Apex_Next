# Apex Next - Git Strategy

**Date:** 2025-10-19  
**Status:** Active  
**Approach:** SIMPLE - One repo for everything

---

## Overview

**Git protects ALL your work with automatic, silent commits.**

### Simple Strategy:

**ONE Git repo for EVERYTHING in Apex_Next:**
- System files (scripts, docs, templates)
- Consulting work (client files, dashboards)
- Projects (games, writing, research)
- Documentation
- Everything!

---

## For Len: One Big Repo

### **What's Tracked:**

```
/Users/len/Apex_Next/
├── System/              ✅ Everything
├── .obsidian/           ✅ Everything
├── Users/Len/           ✅ Everything
│   ├── Projects/        ✅ Consulting, Games, Writing, ALL
│   ├── Archive/         ✅ Everything
│   └── Config/          ✅ Everything
└── (Everything!)        ✅ One repo, simple!
```

### **Why One Repo:**
- You work on system AND use it (overlap)
- Everything is connected
- Simpler = better
- One place to restore from
- No confusion about what's tracked

### **Who Commits:**
- **Obsidian Git:** Auto-commits every 10 minutes (silent)
- **AI (Cascade):** When making system changes
- **You:** Never (all automatic)

---

## For Jana: Separate Repo

### **When Jana gets Apex:**

**She gets her own Apex_Next folder:**
```
/Users/jana/Apex_Next/
├── System/              (synced from Len via Syncthing)
├── .obsidian/           (synced from Len via Syncthing)
├── Users/Jana/          (her own Git repo)
│   ├── Projects/        (her work)
│   └── Archive/         (her archive)
└── .git/                (separate from Len's repo)
```

### **Why Separate:**
- Her work is hers
- System updates come via Syncthing
- No conflicts with Len's repo
- Same simple approach (one repo for everything)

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

### **Example 1: Everything Protected**

**Your work:**
```
/Users/len/Apex_Next/
├── System/Scripts/sync_to_apple_calendar.sh    ✅ Protected
├── Users/Len/Projects/Consulting/Bronwyn.md    ✅ Protected
├── Users/Len/Projects/Games/SpaceGame/story.md ✅ Protected
├── Users/Len/Projects/Writing/Novel/chapter1.md ✅ Protected
└── (Everything else)                            ✅ Protected
```

**All in ONE Git repo:**
- ✅ Auto-committed every 10 minutes
- ✅ Full version history for everything
- ✅ Can restore any file anytime
- ✅ Simple and clean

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

**SIMPLE strategy:**
- ✅ ONE Git repo for EVERYTHING
- ✅ Auto-commits every 10 minutes (silent)
- ✅ No popups, no notifications
- ✅ AI handles rollback/restore
- ✅ You never touch Git

**Result:**
- Full protection for ALL your work
- Zero Git complexity
- Easy rollback when needed
- Clean, silent workflow
- No overthinking!

---

**Questions? Just ask AI to restore/rollback/show changes!**
