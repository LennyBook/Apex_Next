---
doc_type: setup-guide
status: pending
purpose: "Configure Obsidian Shell Commands buttons for Bronwyn dashboard"
---

# Bronwyn Dashboard: Shell Commands Button Setup

## Current Status

Buttons are defined in Bronwyn_Fitzpatrick.md but **commands are not yet configured** in Obsidian.

Shell Commands plugin IS installed but needs command IDs configured.

## Buttons to Configure

### Project Actions (Line 39-40)

| Button | Title | Command ID | Current | Purpose |
|--------|-------|-----------|---------|---------|
| 📅 Add Future Sessions | Add 3 more future session placeholders | `5sq304aets` | ❌ Not configured | Adds future Monday sessions |
| 📆 Sync Calendar | Sync tasks to Apple Calendar | `2z2lg7bvf0` | ❌ Not configured | Calendar sync |
| 💰 Invoice | Generate invoice from unbilled sessions | `fmrd5w5068` | ❌ Not configured | Invoice generation |
| ✅ Move Tasks | Move completed tasks to current session | `1kzecj3u4d` | ❌ Not configured | Task management |

### Git Actions (Line 42-43)

| Button | Command ID | Purpose |
|--------|-----------|---------|
| 💾 Save Point | `521903c2uy` | Manual git commit |
| 📜 History | `hynkzkqjzx` | View recent commits |
| 📊 Status | `7loe81u668` | Show git status |
| ↩️ Undo Last | `rlbcnx3va8` | Undo last commit |

## What These Commands Should Do

### 📅 Add Future Sessions
**Action:** Add 3 more Monday sessions to the dashboard
**Script location:** `System/Scripts/` (needs to be located/created)
**Input:** Current date
**Output:** New session blocks added to Bronwyn_Fitzpatrick.md

### 💰 Generate Invoice
**Action:** Generate invoice from unbilled sessions
**Script location:** `Users/Len/Projects/Consulting/Scripts/generate_invoice.py`
**Input:** Client code (BF for Bronwyn), sessions to include
**Output:** HTML invoice in `Invoices/Outstanding/To Send/`

### ✅ Move Tasks
**Action:** Move completed tasks from previous session to archive
**Script location:** Needs to exist (move_completed_tasks.py or similar)
**Input:** Previous session date
**Output:** Tasks reorganized, checkboxes cleared

### 📆 Sync Calendar
**Action:** Sync Bronwyn tasks to Apple Calendar
**Script location:** `System/Scripts/sync_to_apple_calendar.sh`
**Input:** Bronwyn calendar entries
**Output:** Events added to Apple Calendar

### Git Actions
**Purpose:** Manual save points and history
**Scripts:** Existing git wrapper scripts

---

## Next Steps

### For You (Manual Configuration in Obsidian):
1. Open Obsidian Settings
2. Go to Shell Commands plugin settings
3. For each button, add command configuration:
   - **Command ID:** (provided above)
   - **Shell command:** (script path + arguments)
   - **Platform:** macOS
   - **Show in command palette:** Yes
   - **Confirm before running:** Yes (for safety)

### For Testing Now:
1. Run invoice generation script directly: `python3 generate_invoice.py BF20102025`
2. Verify it works from command line
3. Then configure the button to call it

---

## Scripts That Exist Now

✅ `Users/Len/Projects/Consulting/Scripts/generate_invoice.py`
✅ `Users/Len/Projects/Consulting/Scripts/send_invoice.py`
✅ `System/Scripts/sync_to_apple_calendar.sh`
❌ `move_completed_tasks.py` - May not exist, needs checking
❌ `add_future_sessions.py` - Needs to be created

---

**Status:** Pending manual Obsidian configuration
**Priority:** After testing invoice generation works
