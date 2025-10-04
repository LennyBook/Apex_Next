# Shell Configuration

This directory contains the master ZSH configuration for Apex Next.

---

## 📁 Files

- **`zshrc_master.sh`** - Master copy (version controlled in Git)
- **`backups/`** - Automatic backups before updates
- **`README.md`** - This file

---

## 🎯 The System

### **Master File (Source of Truth):**
`/Users/len/Apex_Next/System/Config/shell/zshrc_master.sh`

- **Master copy** kept in Git
- All changes made here first
- Then deployed to `~/.zshrc`

### **Active File (What Your Shell Uses):**
`~/.zshrc`

- What your terminal actually uses
- Updated from master file
- Automatically backed up before updates

### **Backups:**
`/Users/len/Apex_Next/System/Config/shell/backups/`

- Automatic backups before each update
- Named with timestamp: `zshrc_backup_2025-10-04_12-11-16`
- Can restore if something breaks

---

## 🚀 Usage

### **Safe Update (Recommended):**

```bash
/Users/len/Apex_Next/System/Scripts/update_zshrc.sh
```

This script will:
1. ✅ Create automatic backup
2. ✅ Show you the changes (diff)
3. ✅ Ask for confirmation
4. ✅ Update ~/.zshrc
5. ✅ Tell you how to apply and restore

### **Manual Update (Advanced):**

```bash
# Backup first!
cp ~/.zshrc ~/.zshrc.backup

# Copy master to active
cp /Users/len/Apex_Next/System/Config/shell/zshrc_master.sh ~/.zshrc

# Apply changes
source ~/.zshrc
```

### **Restore from Backup:**

```bash
# List backups
ls -lh /Users/len/Apex_Next/System/Config/shell/backups/

# Restore specific backup
cp /Users/len/Apex_Next/System/Config/shell/backups/zshrc_backup_YYYY-MM-DD_HH-MM-SS ~/.zshrc

# Apply
source ~/.zshrc
```

---

## 🔄 Workflow

### **When Making Changes:**

1. **Edit the master file:**
   ```bash
   vim /Users/len/Apex_Next/System/Config/shell/zshrc_master.sh
   ```

2. **Commit to Git:**
   ```bash
   cd /Users/len/Apex_Next
   git add System/Config/shell/zshrc_master.sh
   git commit -m "Update zshrc: [description]"
   ```

3. **Deploy to active shell:**
   ```bash
   /Users/len/Apex_Next/System/Scripts/update_zshrc.sh
   ```

4. **Apply changes:**
   ```bash
   source ~/.zshrc
   ```

### **When Setting Up New Machine:**

1. Clone Apex_Next repository
2. Run: `/Users/len/Apex_Next/System/Scripts/update_zshrc.sh`
3. Run: `source ~/.zshrc`

---

## ⚡ Features

### **Navigation:**
- `apex` - Go to Apex Next
- `projects` - Go to Projects
- `dsnnw` - Go to DSNNW project
- `clients` - Go to Clients
- `writing` - Go to Writing

### **Session Management:**
- `ss` - Session start (auto-filled, copy/paste ready)
- `se` - Session end (auto-filled, copy/paste ready)
- `cr` - Context refresh (auto-filled)
- `hc` - Health check
- `update-latest` - Update Session_Summary_Latest.md

### **Git Shortcuts:**
- `gs` - git status
- `ga` - git add
- `gc` - git commit -m
- `gp` - git push
- `gl` - git log --oneline -10

### **Obsidian:**
- `obs` - Open Obsidian
- `obsdash` - Open Obsidian dashboard
- `obshub` - Open Obsidian projects

### **Custom Prompt:**
- Shows abbreviated paths (ApexNext, DSNNW, FPP)
- Colour-coded for easy navigation
- Vi mode enabled

---

## 🔧 Troubleshooting

### **Changes not applying:**
```bash
source ~/.zshrc
```

### **Something broke:**
```bash
# Restore latest backup
ls -lh /Users/len/Apex_Next/System/Config/shell/backups/
cp /Users/len/Apex_Next/System/Config/shell/backups/[latest] ~/.zshrc
source ~/.zshrc
```

### **Start fresh:**
```bash
cp /Users/len/Apex_Next/System/Config/shell/zshrc_master.sh ~/.zshrc
source ~/.zshrc
```

---

## ⚠️ Important Notes

- ✅ **Always edit master file first** (zshrc_master.sh)
- ✅ **Always commit to Git** before deploying
- ✅ **Use update script** for safe deployment
- ✅ **Backups are automatic** when using update script
- ❌ **Don't edit ~/.zshrc directly** (changes will be lost on next update)

---

## 📝 Summary

**Master File:** `/Users/len/Apex_Next/System/Config/shell/zshrc_master.sh`  
**Active File:** `~/.zshrc`  
**Update Script:** `/Users/len/Apex_Next/System/Scripts/update_zshrc.sh`  
**Backups:** `/Users/len/Apex_Next/System/Config/shell/backups/`

**Workflow:** Edit master → Commit → Deploy → Apply
