# Shell Configuration

**Purpose:** Master shell configuration files for Apex Next

---

## Files

### **zshrc_master.sh**
Master .zshrc configuration for Apex Next system.

**Features:**
- Vi mode key bindings
- Apex Next navigation shortcuts
- Session management aliases
- Git shortcuts
- Project-specific aliases
- Custom prompt with project abbreviations

---

## Installation

### **Fresh Install:**

```bash
# Backup existing .zshrc
cp ~/.zshrc ~/.zshrc.backup.$(date +%Y%m%d)

# Install Apex Next config
cp /Users/len/Apex_Next/Config/shell/zshrc_master.sh ~/.zshrc

# Reload shell
source ~/.zshrc
```

### **Update Existing:**

```bash
# Backup current
cp ~/.zshrc ~/.zshrc.backup.$(date +%Y%m%d)

# Copy new version
cp /Users/len/Apex_Next/Config/shell/zshrc_master.sh ~/.zshrc

# Reload
source ~/.zshrc
```

---

## Quick Commands

### **Navigation:**
```bash
apex          # Go to Apex_Next
mywork        # Go to MyWork
dsnnw         # Go to DSNNW project
social        # Go to social media project
articles      # Go to articles project
```

### **Windsurf:**
```bash
ws            # Open Windsurf in current dir
wsapex        # Open Windsurf in Apex_Next
wswork        # Open Windsurf in MyWork
apex-start    # Start Apex Next session
work-on dsnnw # Start working on DSNNW
```

### **Session Management:**
```bash
start-session     # Show session start prompt
end-session       # Show session end prompt
refresh-context   # Show context refresh prompt
health-check      # Show health check prompt
show-prompts      # List all prompts
```

### **Git:**
```bash
gs                    # git status
ga                    # git add
gc "message"          # git commit -m "message"
quick-commit "msg"    # Add all & commit with timestamp
gl                    # git log (last 10)
gd                    # git diff
```

---

## Customization

### **Add Your Own Projects:**

Edit `~/.zshrc` and add to the aliases section:

```bash
# Your custom project
alias myproject="cd $MYWORK/Projects/MyProject"
```

Then add to `work-on` function:

```bash
work-on() {
    case $1 in
        # ... existing cases ...
        myproject)
            cd $MYWORK/Projects/MyProject
            ;;
    esac
}
```

### **Change Paths:**

If your paths are different, update these variables:

```bash
export APEX_NEXT="/your/path/to/Apex_Next"
export MYWORK="/your/path/to/MyWork"
```

---

## Backup & Restore

### **Backup Current Config:**

```bash
cp ~/.zshrc ~/Apex_Next/Config/shell/zshrc_backup_$(date +%Y%m%d).sh
```

### **Restore from Backup:**

```bash
cp ~/Apex_Next/Config/shell/zshrc_backup_YYYYMMDD.sh ~/.zshrc
source ~/.zshrc
```

---

## Portable Setup

### **On New Machine:**

1. **Copy Apex_Next folder to new machine**
2. **Update paths in zshrc_master.sh** (if different)
3. **Install:**
   ```bash
   cp Apex_Next/Config/shell/zshrc_master.sh ~/.zshrc
   source ~/.zshrc
   ```

4. **Verify:**
   ```bash
   apex          # Should go to Apex_Next
   show-prompts  # Should display prompts
   ```

---

## Troubleshooting

### **Commands not found:**

```bash
# Reload shell config
source ~/.zshrc

# Or restart terminal
```

### **Paths not working:**

Check that paths exist:
```bash
ls /Users/len/Apex_Next
ls /Users/len/MyWork
```

If different, update paths in `~/.zshrc`

### **Windsurf not opening:**

Check Windsurf is installed:
```bash
which windsurf
```

If not in PATH, update in `~/.zshrc`:
```bash
export PATH="/path/to/windsurf/bin:$PATH"
```

---

## Notes

- This config is for **zsh** (default on macOS)
- For **bash**, create bash_master.sh with similar content
- Master copy always in `Apex_Next/Config/shell/`
- Active copy in `~/.zshrc`
- Keep master updated when you make changes
