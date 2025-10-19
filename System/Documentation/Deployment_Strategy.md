# Apex Next - Deployment Strategy

**Date:** 2025-10-19  
**Version:** 1.0.0  
**Purpose:** Complete guide for deploying Apex to new machines and users

---

## Overview

**Goal:** Make Apex transportable and easy to deploy on any machine (Mac, Windows, Linux) with guided setup that adapts to different use cases.

---

## Deployment Scenarios

### Scenario 1: Len's Multi-Device Setup (Current)

**Devices:**
- ✅ Mac Mini (Primary) - Full Apex, all projects
- ✅ MacBook Air (Travel) - Full Apex, synced via Syncthing
- ⏳ Windows PC (Future) - Full Apex, synced via Syncthing LAN

**Status:** Mac Mini + MacBook working, Windows pending

---

### Scenario 2: Jana's Windows PC

**Requirements:**
- Own user folder: `Users/Jana/`
- Access to shared projects: `Projects/Home/`, `Projects/Household/`
- Can see Len's work (collaborative)
- Same plugins for compatibility

**Approach:**
1. Run installer on Jana's Windows PC
2. Select "Multi-User" setup
3. Sync full Apex_Next via Syncthing
4. Create Jana user folder
5. Configure Obsidian

---

### Scenario 3: Test Setup (Len as Jana on Windows)

**Purpose:** Test multi-user before deploying to Jana's actual PC

**Approach:**
1. Install Apex on Len's Windows PC
2. Create TWO user folders:
   - `Users/Len/` (Len's work)
   - `Users/Jana/` (simulated Jana)
3. Test collaboration workflows
4. Verify plugin compatibility
5. Once working, deploy to Jana's PC

---

### Scenario 4: External Collaborator (Jana's SecondLife Partner)

**Requirements:**
- Access ONLY to specific project
- No access to Len or Jana's private work
- Lightweight setup

**Approach:**
- Option A: Separate Apex instance with only shared project
- Option B: Filtered Syncthing sync (only specific folders)
- Option C: Cloud-based shared folder (Dropbox/OneDrive)

---

## Installer Architecture

### Guided Setup Wizard

**Interactive prompts:**
1. **Use Case Selection** - Full, Consulting, Multi-User, Project-Specific
2. **Platform Detection** - Auto-detect OS, architecture
3. **Dependency Installation** - Homebrew/Chocolatey, Syncthing, Python, Git
4. **Sync Configuration** - LAN, Cloud, Hybrid, VPN
5. **User Setup** - New or existing user
6. **Syncthing Connection** - Connect to primary device
7. **Folder Structure** - Create appropriate folders
8. **Obsidian Installation** - Optional
9. **Shell Configuration** - Add aliases and paths
10. **Summary** - Show what was installed

---

## Deployment Methods

### Method 1: Fresh Install (New Machine)

**Steps:**
1. Download installer script
2. Run: `./install_apex.sh` (Mac) or `.\install_apex.ps1` (Windows)
3. Follow prompts
4. Connect to existing Apex device (if applicable)
5. Wait for sync
6. Open Obsidian

**Time:** 10-15 minutes (depending on sync size)

---

### Method 2: Clone from Existing (Same User)

**Steps:**
1. On new machine, install Syncthing
2. Connect to primary device
3. Sync full Apex_Next folder
4. Install Obsidian
5. Open Apex_Next as vault
6. Done!

**Time:** 5-10 minutes (plus sync time)

---

### Method 3: Bundled Deployment (Pre-configured)

**Concept:** Create a `.apex-bundle` file containing:
- Folder structure
- .obsidian config (plugins)
- System scripts
- Documentation
- User template

**Steps:**
1. Download `.apex-bundle`
2. Extract to `~/Apex_Next` or `C:\Users\[user]\Apex_Next`
3. Run post-install script
4. Configure sync
5. Done!

**Time:** 2-5 minutes

---

## Platform-Specific Considerations

### macOS

**Tools:**
- Homebrew (package manager)
- Syncthing (sync)
- zsh (shell)
- Terminal (command line)

**Scripts:**
- Bash scripts work natively
- Shell Commands plugin fully functional
- Apple Calendar integration available

**Installation:**
```bash
curl -fsSL https://raw.githubusercontent.com/[repo]/install_apex.sh | bash
```

---

### Windows

**Tools:**
- Chocolatey (package manager)
- Syncthing (sync)
- PowerShell (shell)
- Command Prompt or PowerShell (command line)

**Scripts:**
- Bash scripts need WSL or conversion to PowerShell
- Shell Commands plugin works with PowerShell
- Outlook/Google Calendar integration (no Apple Calendar)

**Installation:**
```powershell
Invoke-WebRequest -Uri https://raw.githubusercontent.com/[repo]/install_apex.ps1 -OutFile install_apex.ps1
.\install_apex.ps1
```

**Script Adaptation:**
- Convert bash to PowerShell
- Or use WSL (Windows Subsystem for Linux)
- Or SSH to Mac Mini to run scripts

---

### Linux

**Tools:**
- apt/yum (package manager)
- Syncthing (sync)
- bash/zsh (shell)
- Terminal (command line)

**Scripts:**
- Bash scripts work natively
- Same as macOS

---

## Syncthing Configuration

### Network Topology

**Star Configuration (Recommended):**
```
        Mac Mini (Primary)
       /      |      \
      /       |       \
MacBook    Windows   Jana's PC
  Air        PC
```

**Benefits:**
- Mac Mini is always-on hub
- All devices sync through it
- Consistent source of truth

---

### Sync Strategies

#### 1. Full Apex Sync (Len's Devices)

**What:** Entire Apex_Next folder
**Who:** Len's Mac Mini, MacBook, Windows PC
**Size:** ~100 MB
**Speed:** < 1 second on LAN

---

#### 2. Selective Sync (Multi-User)

**What:** Full Apex, but users work in own folders
**Who:** Jana's PC
**Size:** ~100 MB
**Speed:** < 1 second on LAN

**Folders:**
- `System/` - Shared (read-only for Jana)
- `Projects/Home/` - Shared (both can edit)
- `Projects/Household/` - Shared (both can edit)
- `Users/Len/` - Len's private
- `Users/Jana/` - Jana's private

---

#### 3. Project-Only Sync (External Collaborator)

**What:** Single project folder only
**Who:** Jana's SecondLife partner
**Size:** ~5-10 MB
**Speed:** Instant

**Approach:**
- Create separate Syncthing folder
- Share only specific project
- No access to full Apex

---

### Conflict Resolution

**Problem:** Two users edit same file simultaneously

**Solutions:**
1. **Syncthing auto-merge** - Works for most cases
2. **Manual resolution** - User chooses which version
3. **Git integration** - Version control for important files
4. **File locking** - Prevent simultaneous edits (advanced)

---

## Plugin Management

### Core Plugin Bundle

**Required for all users:**
- Tasks
- Calendar
- Dataview

**Recommended:**
- Iconize
- LanguageTool

**Optional (platform-specific):**
- Shell Commands (Mac/Linux native, Windows needs PowerShell)

---

### Plugin Deployment

**Method 1: Sync .obsidian Folder**

**How:**
- `.obsidian/` folder syncs via Syncthing
- Plugins automatically available on all devices
- Users enable/disable as needed

**Pros:**
- ✅ Automatic
- ✅ Consistent

**Cons:**
- ⚠️ Everyone sees same plugins
- ⚠️ Workspace.json conflicts (machine-specific)

---

**Method 2: Plugin Installation Script**

**How:**
- Script installs plugins from list
- Each user runs script
- Customizable per user

**Pros:**
- ✅ User choice
- ✅ No workspace conflicts

**Cons:**
- ⚠️ Manual process
- ⚠️ Inconsistent versions

---

**Recommended:** Sync `.obsidian/` but exclude `workspace.json`

---

## Testing Strategy

### Phase 1: Len's Multi-Device (Current)

**Status:** ✅ In progress

**Test:**
- Mac Mini + MacBook sync
- Edit files on MacBook
- Verify sync to Mac Mini
- Test scripts via SSH

**Success Criteria:**
- < 1 second sync
- No conflicts
- Scripts work remotely

---

### Phase 2: Len's Windows PC

**Status:** ⏳ Pending

**Test:**
- Install Apex on Len's Windows PC
- Sync via Syncthing LAN
- Test Obsidian on Windows
- Adapt/convert scripts

**Success Criteria:**
- Full Apex available on Windows
- Sync works both ways
- Scripts work (PowerShell or WSL)

---

### Phase 3: Multi-User Simulation (Len as Jana)

**Status:** ⏳ Pending

**Test:**
- Create `Users/Jana/` folder on Len's Windows PC
- Simulate Jana's workflow
- Test shared project editing
- Verify no conflicts

**Success Criteria:**
- Both users can work simultaneously
- Shared projects sync correctly
- Private folders stay private

---

### Phase 4: Deploy to Jana's PC

**Status:** ⏳ Pending

**Test:**
- Run installer on Jana's actual PC
- Sync from Mac Mini
- Train Jana on basic usage
- Monitor for issues

**Success Criteria:**
- Jana can edit shared projects
- No disruption to Len's work
- Sync is transparent

---

## Deployment Checklist

### Pre-Deployment

- [ ] Test installer on clean machine
- [ ] Verify all dependencies install correctly
- [ ] Test Syncthing connection
- [ ] Verify folder structure creation
- [ ] Test Obsidian vault opening
- [ ] Verify plugins work

---

### Deployment

- [ ] Run installer script
- [ ] Follow prompts
- [ ] Connect to primary device
- [ ] Wait for initial sync
- [ ] Open Obsidian
- [ ] Verify files are there
- [ ] Test editing and sync
- [ ] Configure user preferences

---

### Post-Deployment

- [ ] Verify sync is working
- [ ] Test file editing
- [ ] Check for conflicts
- [ ] Train user on basics
- [ ] Document any issues
- [ ] Monitor for problems

---

## Troubleshooting

### Issue: Syncthing Won't Connect

**Symptoms:** Devices don't see each other

**Solutions:**
1. Check firewall settings
2. Verify both devices on same network
3. Check IP address is correct
4. Restart Syncthing service
5. Check Syncthing logs

---

### Issue: Obsidian Plugins Missing

**Symptoms:** Plugins don't appear after sync

**Solutions:**
1. Verify `.obsidian/` folder synced
2. Restart Obsidian
3. Manually enable plugins in settings
4. Re-install plugins if needed

---

### Issue: Sync Conflicts

**Symptoms:** Multiple versions of same file

**Solutions:**
1. Choose correct version
2. Delete conflict file
3. Use Git for version control
4. Implement file locking

---

### Issue: Scripts Don't Work on Windows

**Symptoms:** Bash scripts fail

**Solutions:**
1. Install WSL (Windows Subsystem for Linux)
2. Convert scripts to PowerShell
3. SSH to Mac Mini to run scripts
4. Use Git Bash

---

## Security Considerations

### Network Security

**LAN Sync:**
- Syncthing uses TLS encryption
- Device authentication required
- No internet needed

**Cloud Sync:**
- Use encrypted cloud storage
- Enable 2FA on cloud accounts
- Consider zero-knowledge encryption

---

### Access Control

**File Permissions:**
- macOS/Linux: Use standard Unix permissions
- Windows: Use NTFS permissions
- Syncthing: Device-level access only

**User Isolation:**
- Each user has own folder
- Shared projects explicitly defined
- No access to other users' private folders

---

## Future Enhancements

### 1. One-Click Installer

**Concept:** Single executable that does everything

**Features:**
- Auto-detect platform
- Install all dependencies
- Configure sync
- Set up Obsidian
- No user interaction needed

---

### 2. Web-Based Setup

**Concept:** Configure via web UI before installing

**Features:**
- Choose options in browser
- Generate custom installer
- Download and run
- Pre-configured for your needs

---

### 3. Docker Container

**Concept:** Apex in a container

**Benefits:**
- Platform-independent
- Isolated environment
- Easy deployment
- Consistent across machines

---

### 4. Mobile App

**Concept:** Apex on iOS/Android

**Features:**
- View/edit files
- Sync via cloud
- Limited functionality
- Good for travel

---

## Timeline

### Immediate (This Week)
- [x] Create installer scripts (Mac, Windows)
- [ ] Test on clean Mac
- [ ] Test on clean Windows
- [ ] Document deployment process

### Short Term (This Month)
- [ ] Deploy to Len's Windows PC
- [ ] Test multi-user simulation
- [ ] Deploy to Jana's PC
- [ ] Gather feedback

### Medium Term (Next Quarter)
- [ ] Create bundled deployment
- [ ] Build web-based configurator
- [ ] Add external collaborator support
- [ ] Improve documentation

### Long Term (Next Year)
- [ ] One-click installer
- [ ] Docker container
- [ ] Mobile app
- [ ] Public release

---

## Summary

**Key Insights:**

1. **Guided installer** makes deployment easy
2. **Syncthing** enables seamless multi-device sync
3. **Platform-agnostic** approach works on Mac, Windows, Linux
4. **Multi-user** support via folder structure
5. **Modular** design allows different use cases

**Next Actions:**

1. Test installers on clean machines
2. Deploy to Len's Windows PC
3. Simulate multi-user (Len as Jana)
4. Deploy to Jana's actual PC
5. Iterate based on feedback

---

**Status:** Ready for testing and deployment
