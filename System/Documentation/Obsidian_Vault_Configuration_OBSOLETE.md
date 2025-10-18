# Obsidian Vault Configuration

**Purpose:** Documents how Obsidian vault is configured for Apex multi-user architecture  
**Created:** 18/10/2025  
**Status:** Active configuration

---

## 🎯 Architecture Overview

**Challenge:** Apex has a multi-user architecture with clear separation:
- `System/` = Portable Apex core (Git tracked)
- `Users/Len/` = User-specific data (NOT in Git)
- `Users/Len/Projects/` = Obsidian vault root

**Problem:** Obsidian can only see files within its vault root. System documentation and Intelligence code live outside the vault.

**Solution:** Symlinks provide access to System folders from within the vault.

---

## 📁 Vault Structure

### **Vault Root**
```
/Users/len/Apex_Next/Users/Len/Projects/
```

### **Symlinks Created**
```
Users/Len/Projects/
├── .obsidian/                    # Obsidian config
├── _System -> ../../System/      # SYMLINK to System folder
├── _Intelligence -> ../Intelligence/  # SYMLINK to Intelligence data
├── _Session_History -> ../Session_History/  # SYMLINK to session logs
├── Consulting/                   # Real folder
├── Games/                        # Real folder
├── Writing/                      # Real folder
└── .backups/                     # Real folder (gitignored)
```

### **What This Achieves**
- ✅ All System documentation visible in Obsidian
- ✅ Intelligence system code visible in Obsidian
- ✅ Session history accessible from vault
- ✅ Clean separation maintained (System/ still in Git, Users/ still excluded)
- ✅ Portable (recreate symlinks on new machine)

---

## 🔧 Setup Instructions

### **For Len's Machine (macOS)**

Run these commands from Apex_Next root:

```bash
cd /Users/len/Apex_Next/Users/Len/Projects/

# Create symlink to System folder (3 levels up: Projects -> Len -> Users -> Apex_Next)
ln -s ../../../System _System

# Create symlink to Intelligence data (1 level up: Projects -> Len)
ln -s ../Intelligence _Intelligence

# Create symlink to Session History (1 level up: Projects -> Len)
ln -s ../Session_History _Session_History

# Verify symlinks
ls -la | grep "^l"
```

**Expected output:**
```
lrwxr-xr-x  _Intelligence -> ../Intelligence
lrwxr-xr-x  _Session_History -> ../Session_History
lrwxr-xr-x  _System -> ../../../System
```

### **For Jana's Machine (Future)**

Same process, but in her workspace:

```bash
cd /Users/jana/Apex_Next/Users/Jana/Projects/

ln -s ../../../System _System
ln -s ../Intelligence _Intelligence
ln -s ../Session_History _Session_History
```

### **For Windows Machines**

Use `mklink` instead of `ln -s`:

```cmd
cd C:\Users\Len\Apex_Next\Users\Len\Projects\

mklink /D _System ..\..\..\System
mklink /D _Intelligence ..\Intelligence
mklink /D _Session_History ..\Session_History
```

---

## 🔍 Verification

### **Check Symlinks Exist**
```bash
ls -la /Users/len/Apex_Next/Users/Len/Projects/ | grep "^l"
```

### **Check Symlinks Work**
```bash
# Should show System/Documentation/ contents
ls /Users/len/Apex_Next/Users/Len/Projects/_System/Documentation/

# Should show Intelligence data (when created)
ls /Users/len/Apex_Next/Users/Len/Projects/_Intelligence/
```

### **Check in Obsidian**
1. Open Obsidian
2. File explorer should show `_System`, `_Intelligence`, `_Session_History` folders
3. Click into `_System/Documentation/` - should see system docs
4. Links should work: `[[_System/Documentation/Backup_Policy]]`

---

## 📋 Git Configuration

### **Symlinks in Git**

Symlinks themselves ARE tracked by Git (they're just pointers), but:
- `_System` symlink points to `../../System/` (Git tracked)
- `_Intelligence` symlink points to `../Intelligence/` (gitignored)
- `_Session_History` symlink points to `../Session_History/` (gitignored)

### **.gitignore Rules**

Already configured in `/Users/len/Apex_Next/.gitignore`:

```gitignore
# User data (not tracked)
Users/*/Projects/
Users/*/Archive/
Users/*/Intelligence/
Users/*/Session_History/
Users/*/Config/

# System folder IS tracked
!System/
```

**Result:**
- System documentation remains in Git (portable)
- User data remains excluded (privacy + size)
- Symlinks provide Obsidian access without breaking architecture

---

## 🔄 Maintenance

### **When Setting Up New Machine**

1. Clone Apex_Next repo (gets System/ folder)
2. Create Users/Len/ structure
3. Run symlink setup commands (above)
4. Open Obsidian vault at `Users/Len/Projects/`
5. Verify symlinks work

### **When Adding New User**

1. Create `Users/[Name]/` structure
2. Create their `Projects/` folder
3. Run symlink setup for their workspace
4. They get access to same System/ documentation
5. Their data stays separate

### **If Symlinks Break**

Symptoms:
- Folders show as broken in Obsidian
- Can't access System documentation
- Links to `_System/` files fail

Fix:
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/
rm _System _Intelligence _Session_History  # Remove broken symlinks
# Re-run setup commands from above
```

---

## 📊 Obsidian Bases Integration

### **YAML Frontmatter Strategy**

All files must have YAML frontmatter for Bases queries:

**System Documentation:**
```yaml
---
doc_type: system_documentation
category: [backup, scripts, syncthing]
audience: [developer, user]
status: active
---
```

**User Projects:**
```yaml
---
doc_type: project
project: consulting
client: Bronwyn_Fitzpatrick
status: active
---
```

**Intelligence Data:**
```yaml
---
doc_type: intelligence_metric
metric_type: consulting_earnings
generated: 2025-10-18
---
```

### **Bases Queries Can Now Access**

Via symlinks, Bases can query:
- ✅ System documentation (`_System/Documentation/`)
- ✅ Intelligence metrics (`_Intelligence/metrics/`)
- ✅ Session history (`_Session_History/`)
- ✅ All project data (already in vault)

**Example Query:**
```dataview
TABLE doc_type, status
FROM "_System/Documentation"
WHERE status = "active"
```

---

## ⚠️ Important Notes

### **Symlinks Are Pointers, Not Copies**
- Editing files in `_System/` edits the actual `System/` files
- Changes are immediately reflected in Git
- No duplication, no sync issues

### **Folder Naming Convention**
- Underscore prefix (`_System`) indicates symlink
- Makes it obvious these are special folders
- Prevents confusion with real project folders

### **Cross-Platform Considerations**
- macOS/Linux: Use `ln -s`
- Windows: Use `mklink /D`
- Syncthing: Configure to follow symlinks (or sync System/ separately)

### **Backup Strategy**
- Time Machine backs up symlinks (and targets if on same drive)
- Syncthing can be configured to follow symlinks
- Git tracks System/ regardless of symlinks

---

## 🔗 Related Documentation

- [[Backup_Policy]] - How backups work with this structure
- [[Syncthing_Setup]] - Cross-machine sync configuration
- [[Script_Conventions]] - How scripts access both System/ and Users/
- [[Intelligence_System_Design]] - How Intelligence system uses this structure

---

## 📝 Configuration History

**18/10/2025:** Initial configuration documented
- Symlink strategy chosen over duplication or vault root change
- Three symlinks created: _System, _Intelligence, _Session_History
- Verified compatible with Git, Obsidian, and Bases

---

**This configuration is REQUIRED for Apex to function correctly. Do not modify without updating this documentation.**
