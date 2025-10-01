# Setup & Installation Tasks

**Created:** 2025-10-01
**Purpose:** Track setup, installation, and portability tasks

---

## Planned Tasks

### **SETUP-001: Portable Setup Scripts**
**Status:** 📋 Planned
**Priority:** 🔼 Medium
**Depends on:** System finalized, all extensions identified

**Description:**
Create portable setup scripts for different operating systems.

**Acceptance Criteria:**
- [ ] macOS setup script (install.sh)
- [ ] Windows setup script (install.ps1 or install.bat)
- [ ] Linux setup script (install.sh)
- [ ] Backup script (backup.sh)
- [ ] Restore script (restore.sh)
- [ ] README with instructions

**Notes:**
- Wait until system is finalized
- Need to know all required extensions
- Need to test on each platform
- Should detect OS automatically
- Should backup existing configs

**Related:**
- Config files: `/Users/len/Apex_Next/Config/`
- Current shell config: `Config/shell/zshrc_master.sh`

---

### **SETUP-002: Obsidian Extensions List**
**Status:** 📋 Planned
**Priority:** ⏫ High
**Depends on:** None

**Description:**
Document all required Obsidian extensions and settings.

**Acceptance Criteria:**
- [ ] List required plugins (Tasks, Dataview, etc.)
- [ ] Document settings for each plugin
- [ ] Create installation guide
- [ ] Export Obsidian settings (if possible)
- [ ] Test on fresh Obsidian install

**Notes:**
- Need to finalize which plugins are essential
- Some plugins may be optional
- Settings should be portable

---

### **SETUP-003: Git Configuration**
**Status:** 📋 Planned
**Priority:** ⏫ High
**Depends on:** None

**Description:**
Set up Git for version control.

**Acceptance Criteria:**
- [ ] Initialize Git repository
- [ ] Create .gitignore (master copy)
- [ ] First commit (baseline)
- [ ] Document Git workflow
- [ ] Create commit message templates

**Notes:**
- Local Git only (no GitHub needed)
- Simple workflow for solo work
- Backup and version history

---

### **SETUP-004: Windsurf Extensions**
**Status:** 📋 Planned
**Priority:** 🔼 Medium
**Depends on:** System finalized

**Description:**
Document required Windsurf extensions and settings.

**Acceptance Criteria:**
- [ ] List required extensions
- [ ] Document settings
- [ ] Export configuration
- [ ] Create installation guide

**Notes:**
- May not need many extensions
- Focus on what actually helps workflow

---

### **SETUP-005: Complete Setup Guide**
**Status:** 📋 Planned
**Priority:** 🔼 Medium
**Depends on:** SETUP-001, SETUP-002, SETUP-003, SETUP-004

**Description:**
Create comprehensive setup guide for new machine.

**Acceptance Criteria:**
- [ ] Step-by-step installation
- [ ] All software listed
- [ ] All extensions listed
- [ ] Configuration files included
- [ ] Tested on fresh machine

**Notes:**
- Should be able to set up in < 1 hour
- Minimal manual configuration
- Everything scripted where possible

---

## Completed Tasks

(None yet)

---

## Notes

**Windows Considerations:**
- PowerShell vs Command Prompt
- Different path separators (\ vs /)
- Different home directory (~/ equivalent)
- Different package managers (chocolatey, winget)
- WSL (Windows Subsystem for Linux) option

**Cross-Platform Strategy:**
- Keep core files platform-agnostic (.md, .json)
- Platform-specific only for shell config
- Test on each platform before finalizing
- Document platform differences

**Extension Discovery:**
- Add extensions as we discover need
- Don't install everything upfront
- Test each extension's value
- Keep list minimal
