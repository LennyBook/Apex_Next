# Git Buttons Setup Guide

**Last Updated:** 20/10/2025

## Overview

This guide explains how to set up manual Git buttons in your dashboards for safe, simple Git operations without needing command-line knowledge.

---

## The Three-Tier Git Strategy

### 1. Obsidian Git Plugin (Every 10 minutes)
- **Purpose:** Safety net while working
- **What it does:** Auto-commits with timestamp
- **Your role:** Nothing - fully automatic

### 2. Manual Git Buttons (You control)
- **Purpose:** Save points when working independently
- **What it does:** Create commits, view history, restore files
- **Your role:** Click buttons when you want to save

### 3. AI Git Commits (When working together)
- **Purpose:** Meaningful, validated commits
- **What it does:** Structured commits with context
- **Your role:** Ask AI to commit when work is done

---

## Available Git Buttons

### 💾 Save Point
**What it does:**
- Creates a manual commit with timestamp
- Saves all your current changes
- Adds message: "💾 Save Point: [timestamp]"

**When to use:**
- Before making big changes to client files
- After completing a task independently
- When you want a restore point

**Safe:** Yes - never loses your work

---

### 📜 History
**What it does:**
- Shows last 20 commits
- Displays date and commit message
- Shows commit hash (for restoring)

**When to use:**
- To see what you've changed
- To find a commit to restore from
- To check if auto-commits are working

**Safe:** Yes - read-only, doesn't change anything

---

### 📊 Status
**What it does:**
- Shows what files have changed
- Lists modified, new, and deleted files
- Quick overview of current state

**When to use:**
- Before creating a save point
- To see what you've changed
- To check if files are tracked

**Safe:** Yes - read-only, doesn't change anything

---

### ↩️ Undo Last
**What it does:**
- Undoes the last commit
- **Keeps your changes** (doesn't delete work)
- Moves commit back to "uncommitted"

**When to use:**
- If you accidentally clicked Save Point
- If you want to redo a commit message
- To combine multiple commits

**Safe:** Yes - keeps your changes, just removes commit

**⚠️ Warning:** Only undoes YOUR last commit, not auto-commits

---

## Setup Instructions

### Step 1: Register Commands in Obsidian

1. Open Obsidian Settings (⚙️)
2. Go to **Community Plugins** → **Shell Commands**
3. Click **New shell command**

**Add these 4 commands:**

#### Command 1: Git Save Point
- **Shell command:** `/Users/len/Apex_Next/System/Scripts/git_save_point.sh`
- **Alias:** `git_save`
- **Output:** Notification
- **Confirm execution:** No

#### Command 2: Git History
- **Shell command:** `/Users/len/Apex_Next/System/Scripts/git_view_history.sh`
- **Alias:** `git_history`
- **Output:** Modal (popup window)
- **Confirm execution:** No

#### Command 3: Git Status
- **Shell command:** `/Users/len/Apex_Next/System/Scripts/git_status.sh`
- **Alias:** `git_status`
- **Output:** Modal (popup window)
- **Confirm execution:** No

#### Command 4: Git Undo Last
- **Shell command:** `/Users/len/Apex_Next/System/Scripts/git_undo_last.sh`
- **Alias:** `git_undo`
- **Output:** Modal (popup window)
- **Confirm execution:** Yes (safety check)

### Step 2: Test the Buttons

1. Open Bronwyn's dashboard
2. Scroll to **🏃 Actions** section
3. Click each Git button to test:
   - **💾 Save Point** - Should show success notification
   - **📜 History** - Should show recent commits
   - **📊 Status** - Should show changed files
   - **↩️ Undo Last** - Should ask for confirmation

---

## Usage Examples

### Example 1: Before Making Changes

**Scenario:** You're about to update Bronwyn's task list

1. Click **📊 Status** - See what's currently changed
2. Click **💾 Save Point** - Create restore point
3. Make your changes
4. Click **💾 Save Point** again - Save your work

**Result:** You have two save points - before and after changes

---

### Example 2: Oops, I Broke Something

**Scenario:** You accidentally deleted important text

1. Click **📜 History** - Find the last good commit
2. Copy the commit hash (yellow text)
3. Ask AI: "Restore [filename] from commit [hash]"
4. AI restores the file for you

**Result:** File restored to previous state

---

### Example 3: Working for a While

**Scenario:** You're updating client files for 30 minutes

**What happens automatically:**
- 0 min: Start working
- 10 min: Obsidian Git auto-commits
- 15 min: You click **💾 Save Point** (good stopping point)
- 20 min: Obsidian Git auto-commits
- 30 min: You click **💾 Save Point** (done)

**Result:** You have:
- 2 auto-commits (safety net)
- 2 manual save points (your checkpoints)
- Easy to restore to any point

---

### Example 4: Accidentally Clicked Save Point

**Scenario:** You clicked **💾 Save Point** by mistake

1. Click **↩️ Undo Last** - Removes the commit
2. Your changes are still there
3. Continue working

**Result:** Commit removed, work preserved

---

## When to Use Each Button

### Use 💾 Save Point When:
- ✅ Starting a work session
- ✅ Finishing a task
- ✅ Before making risky changes
- ✅ After completing a section
- ✅ Before taking a break

### Use 📜 History When:
- ✅ Looking for a file to restore
- ✅ Checking what you changed
- ✅ Verifying auto-commits are working
- ✅ Finding a commit hash for AI

### Use 📊 Status When:
- ✅ Before creating a save point
- ✅ Checking what files changed
- ✅ Verifying changes were saved
- ✅ Quick overview of work

### Use ↩️ Undo Last When:
- ✅ Accidentally clicked Save Point
- ✅ Want to redo a commit
- ✅ Combine multiple commits
- ❌ **NOT for restoring old files** (ask AI instead)

---

## Important Notes

### What These Buttons DON'T Do

**They DON'T:**
- ❌ Replace AI commits (AI still makes meaningful commits)
- ❌ Replace auto-commits (Obsidian Git still runs every 10 min)
- ❌ Restore files from history (ask AI for that)
- ❌ Handle complex Git operations (ask AI for that)
- ❌ Sync to other machines (Syncthing handles that)

**They DO:**
- ✅ Give you manual save points
- ✅ Let you view history
- ✅ Show what's changed
- ✅ Undo accidental commits

### When to Ask AI Instead

**Ask AI when you need to:**
- Restore a file from history
- Resolve a conflict
- Understand what changed
- Fix a Git problem
- Do anything complex

**AI has professional Git knowledge and can:**
- Find exactly the right commit
- Restore specific files
- Explain what happened
- Fix problems safely
- Handle edge cases

---

## Troubleshooting

### Button Doesn't Work

**Check:**
1. Script exists: `/Users/len/Apex_Next/System/Scripts/git_[name].sh`
2. Script is executable: `ls -l System/Scripts/git_*.sh`
3. Command registered in Shell Commands plugin
4. Alias matches button link

**Solution:** Ask AI to check and fix

### No Commits Showing in History

**Check:**
1. Obsidian Git plugin is enabled
2. Auto-commit interval is 10 (not 0)
3. You've made changes since last commit

**Solution:** Ask AI to check Git status

### Undo Last Doesn't Work

**Possible reasons:**
1. No commits to undo
2. Last commit was auto-commit (can't undo those)
3. Git is in a special state

**Solution:** Ask AI to check Git state

---

## Adding Buttons to Other Dashboards

**To add Git buttons to another client dashboard:**

1. Copy the Git Actions section from Bronwyn's dashboard
2. Paste into new dashboard's Actions section
3. No other changes needed - scripts are global

**Example dashboards:**
- Tim Smith
- Other consulting clients
- Personal projects
- Game development projects

**The buttons work the same everywhere!**

---

## Advanced: Customizing for Projects

**For project-specific Git operations:**

You can create custom scripts for specific projects:
- `git_export_invoice.sh` - Export and commit invoice
- `git_backup_session.sh` - Backup session notes
- `git_archive_month.sh` - Archive completed month

**Ask AI to create custom scripts for your workflow!**

---

## Summary

**Your Git Workflow:**

1. **Work normally** - Obsidian Git auto-commits every 10 min
2. **Click 💾 Save Point** - When you want a checkpoint
3. **Click 📜 History** - To see what you've done
4. **Ask AI** - For anything complex

**Benefits:**
- ✅ Never lose work (auto-commits)
- ✅ Control save points (manual commits)
- ✅ Easy to use (just click buttons)
- ✅ AI handles complexity (professional Git knowledge)
- ✅ No command-line needed (all GUI)

**Remember:** These buttons are for YOUR independent work. When working with AI, AI will handle Git commits automatically as we work together.

---

## Related Documentation

- [[Git_and_Syncthing_Strategy|Git and Syncthing Strategy]] - Overall strategy
- [[Syncthing_Setup|Syncthing Setup]] - Multi-device sync
- [[Intelligence_System_Plan|Intelligence System Plan]] - Context management

---

**Questions?** Ask AI to help set up or troubleshoot Git buttons!
