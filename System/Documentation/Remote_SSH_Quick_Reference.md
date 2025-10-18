# Remote SSH Quick Reference

**Date:** 2025-10-18  
**Purpose:** Run Mac Mini scripts from MacBook Air

---

## Setup (One-Time)

### 1. Enable Remote Login on Mac Mini

1. **System Settings** → **General** → **Sharing**
2. Enable **"Remote Login"**
3. Click **"Info"** button to see your IP address
4. Note: `192.168.1.XXX` (your Mac Mini's local IP)

### 2. Set Up SSH Key (Password-less Login)

**On MacBook:**

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "macbook-to-macmini"

# Press Enter for all prompts (accept defaults)

# Copy key to Mac Mini (replace IP with your Mac Mini's IP)
ssh-copy-id len@192.168.1.XXX

# Enter your Mac Mini password when prompted
```

**Now you can SSH without password!**

---

## Basic SSH Commands

### Connect to Mac Mini:
```bash
ssh len@192.168.1.XXX
```

### Run Single Command:
```bash
ssh len@192.168.1.XXX "ls -la /Users/len/Apex_Next"
```

### Exit SSH Session:
```bash
exit
```

---

## Running Apex Scripts Remotely

### Sync to Apple Calendar:
```bash
ssh len@192.168.1.XXX "/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh"
```

### Add Future Sessions (Bronwyn):
```bash
ssh len@192.168.1.XXX "/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh"
```

### Generate Invoice (Bronwyn):
```bash
ssh len@192.168.1.XXX "/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh"
```

### Move Completed Tasks:
```bash
ssh len@192.168.1.XXX "/Users/len/Apex_Next/System/Scripts/prompts/move_completed_tasks_bronwyn.sh"
```

---

## Create Aliases (Easy Commands)

### Add to `~/.zshrc` on MacBook:

```bash
# Open zshrc
nano ~/.zshrc

# Add these lines at the end:
export MACMINI_IP="192.168.1.XXX"  # Replace with your Mac Mini IP
alias macmini="ssh len@\$MACMINI_IP"
alias apex-sync="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh'"
alias apex-sessions="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh'"
alias apex-invoice="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh'"
alias apex-move="ssh len@\$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/move_completed_tasks_bronwyn.sh'"

# Save: Ctrl+O, Enter, Ctrl+X

# Reload zshrc
source ~/.zshrc
```

### Now You Can Use:

```bash
macmini          # SSH into Mac Mini
apex-sync        # Sync calendar
apex-sessions    # Add future sessions
apex-invoice     # Generate invoice
apex-move        # Move completed tasks
```

---

## Advanced: Run Script and See Output

### Interactive Script Execution:

```bash
ssh -t len@192.168.1.XXX "/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh"
```

The `-t` flag keeps the terminal open so you see all output.

---

## Workflow Examples

### Example 1: After Client Session on MacBook

```bash
# 1. You edited notes in Obsidian on MacBook
# 2. Syncthing already synced to Mac Mini
# 3. Now sync to Apple Calendar:
apex-sync
```

### Example 2: Add Sessions While Traveling

```bash
# 1. SSH into Mac Mini
macmini

# 2. Run script
/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh

# 3. Exit
exit

# 4. Changes sync back to MacBook via Syncthing
# 5. Sync to calendar
apex-sync
```

### Example 3: Generate Invoice from MacBook

```bash
# Run invoice script on Mac Mini
apex-invoice

# Invoice is created on Mac Mini
# Syncthing syncs it back to MacBook
# You can view it in Obsidian on MacBook
```

---

## Troubleshooting

### Can't Connect:

```bash
# Check if Mac Mini is reachable
ping 192.168.1.XXX

# Check if SSH is enabled on Mac Mini
ssh len@192.168.1.XXX "echo 'SSH works!'"
```

### Permission Denied:

```bash
# Re-copy SSH key
ssh-copy-id len@192.168.1.XXX
```

### Script Not Found:

```bash
# Check path exists on Mac Mini
ssh len@192.168.1.XXX "ls -la /Users/len/Apex_Next/System/Scripts"
```

---

## Security Notes

✅ **SSH keys are secure** - No password needed  
✅ **Local network only** - Only works on your home WiFi  
✅ **Firewall friendly** - Mac Mini firewall allows Remote Login  
⚠️ **Don't expose to internet** - Keep Mac Mini behind router  

---

## What You Can Do

### From MacBook Air (anywhere on home network):

✅ Edit client files in Obsidian  
✅ Changes sync to Mac Mini instantly  
✅ Run any Mac Mini script remotely  
✅ Trigger calendar sync  
✅ Generate invoices  
✅ Add future sessions  
✅ Move completed tasks  
✅ Full control of Mac Mini  

### From MacBook Air (outside home network):

✅ Edit client files in Obsidian (offline)  
✅ Changes sync when you get home  
❌ Can't run Mac Mini scripts (not on same network)  
💡 **Solution:** Set up VPN or Tailscale (advanced)  

---

## Next Level: Tailscale (Optional)

**Tailscale = Access Mac Mini from anywhere**

### Install on both Macs:

```bash
brew install tailscale
sudo tailscale up
```

Then you can SSH from anywhere in the world!

```bash
ssh len@macmini.tailscale.net
```

---

## Summary

**Simple workflow:**
1. Edit on MacBook → Syncthing syncs to Mac Mini
2. Run `apex-sync` → Calendar updates
3. Everything stays in sync
4. Work from anywhere on home network

**You now have:**
✅ Real-time sync between Macs  
✅ Remote script execution  
✅ Full Apex system access from MacBook  
✅ Professional consulting workflow  
