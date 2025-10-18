# MacBook Shell Commands Setup

**Date:** 2025-10-18  
**Purpose:** Configure Shell Commands plugin on MacBook to run scripts on Mac Mini via SSH

**Mac Mini IP:** 192.168.68.64

---

## Prerequisites

1. ✅ Shell Commands plugin installed on MacBook
2. ✅ SSH enabled on Mac Mini (System Settings → Sharing → Remote Login)
3. ⏳ SSH key setup (password-less login)

---

## Step 1: Set Up SSH Key (One-Time)

**On MacBook, run in Terminal:**

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "macbook-to-macmini"
# Press Enter for all prompts (accept defaults)

# Copy key to Mac Mini
ssh-copy-id len@192.168.68.64
# Enter your Mac Mini password when prompted

# Test connection (should work without password)
ssh len@192.168.68.64 "echo 'SSH works!'"
```

---

## Step 2: Configure Shell Commands on MacBook

### **Command 1: Sync to Apple Calendar**

**Settings → Community plugins → Shell commands → Add new shell command:**

- **Shell command:**
  ```bash
  ssh len@192.168.68.64 "/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh /Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
  ```
- **Alias:** `sync_calendar_bronwyn`
- **Confirm execution:** No (runs immediately)

---

### **Command 2: Add Future Sessions**

- **Shell command:**
  ```bash
  ssh len@192.168.68.64 "/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh"
  ```
- **Alias:** `add_sessions_bronwyn`
- **Confirm execution:** Yes (shows output)

---

### **Command 3: Generate Invoice**

- **Shell command:**
  ```bash
  ssh len@192.168.68.64 "/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh"
  ```
- **Alias:** `invoice_bronwyn`
- **Confirm execution:** Yes (shows output)

---

### **Command 4: Move Completed Tasks**

- **Shell command:**
  ```bash
  ssh len@192.168.68.64 "/Users/len/Apex_Next/System/Scripts/prompts/move_completed_tasks_bronwyn.sh"
  ```
- **Alias:** `move_tasks_bronwyn`
- **Confirm execution:** Yes (shows output)

---

## Step 3: Update Dashboard Buttons (Optional)

If you want the buttons to work on MacBook, you'll need to update the button links with the new command IDs from MacBook's Shell Commands plugin.

**Current buttons (Mac Mini IDs):**
```markdown
<a href="obsidian://shell-commands/?vault=Projects&execute=5sq304aets">📅 Add Future Sessions</a>
```

**New buttons (MacBook IDs):**
Replace the `execute=XXXXX` part with the new command IDs from MacBook.

**Or:** Keep the buttons as-is and just use Terminal with SSH aliases (simpler).

---

## Step 4: Create Terminal Aliases (Easier Alternative)

Instead of configuring Shell Commands, just use Terminal aliases:

**Add to `~/.zshrc` on MacBook:**

```bash
# Mac Mini IP
export MACMINI_IP="192.168.68.64"

# Consulting script aliases
alias apex-sync="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh'"
alias apex-sessions="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh'"
alias apex-invoice="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh'"
alias apex-move="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/move_completed_tasks_bronwyn.sh'"
alias macmini="ssh len@\$MACMINI_IP"
```

**Then reload:**
```bash
source ~/.zshrc
```

**Now you can just type:**
```bash
apex-sync        # Sync to calendar
apex-sessions    # Add 3 more sessions
apex-invoice     # Generate invoice
apex-move        # Move completed tasks
macmini          # SSH into Mac Mini
```

---

## Recommended Approach

**Use Terminal aliases** (Step 4) instead of Shell Commands buttons on MacBook.

**Why:**
- ✅ Simpler setup
- ✅ No button configuration needed
- ✅ Works from any Terminal
- ✅ Easy to remember commands
- ✅ Can see output directly

**Workflow on MacBook:**
1. Edit client files in Obsidian
2. Save (auto-syncs via Syncthing)
3. Open Terminal
4. Run `apex-sync` (or other commands)
5. Scripts run on Mac Mini
6. Results sync back via Syncthing

---

## Testing

### **Test SSH Connection:**
```bash
ssh len@192.168.68.64 "echo 'Connection works!'"
```

### **Test Script Execution:**
```bash
ssh len@192.168.68.64 "/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh"
```

### **Test Alias (after setup):**
```bash
apex-sync
```

---

## Troubleshooting

### **"Permission denied":**
- Run `ssh-copy-id len@192.168.68.64` again
- Enter Mac Mini password

### **"Connection refused":**
- Check Mac Mini Remote Login is enabled
- Verify IP address: `ipconfig getifaddr en0`

### **"Command not found":**
- Check script path on Mac Mini
- Verify script has execute permissions

---

## Summary

**Two options:**

1. **Shell Commands Plugin** - Buttons work in Obsidian on MacBook
2. **Terminal Aliases** - Simple commands in Terminal (recommended)

**Both work perfectly - choose what you prefer!**
