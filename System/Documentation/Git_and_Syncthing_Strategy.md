# Git and Syncthing Strategy

**Last Updated:** 20/10/2025

## Overview

This document clarifies how Git and Syncthing work together in Apex_Next to provide backup, version control, and multi-device sync.

---

## The Three-Tier Git Strategy

### 1. Obsidian Git Plugin (Auto-Commits)

**Purpose:** Safety net for all work (AI and independent)

**How it works:**
- Auto-commits every 10 minutes
- Simple message: `vault backup: 2025-10-20 16:34:52`
- Does NOT trigger pre-commit hooks (bypasses validation)
- Backs up ALL Apex_Next content (entire vault)

**User role:** Nothing - fully automatic

---

### 2. Manual Git Buttons (User Control)

**Purpose:** Save points for independent work

**How it works:**
- Click buttons in dashboard
- Creates commits with timestamps
- View history, check status, undo commits
- No command-line knowledge needed

**Available buttons:**
- **💾 Save Point** - Create manual checkpoint
- **📜 History** - View last 20 commits
- **📊 Status** - Show what's changed
- **↩️ Undo Last** - Remove last commit (keeps changes)

**User role:** Click when you want a save point

**See:** [[Git_Buttons_Setup|Git Buttons Setup Guide]] for full details

---

### 3. Windsurf (AI) Git Commits

**Purpose:** Meaningful, structured commits for AI-driven work

**How it works:**
- AI (Cascade) runs `git add` and `git commit` via terminal
- Triggers pre-commit hooks (validators, checks, linters)
- Blocks commit if validation fails
- Creates detailed commit messages with context

**Example commit:**
```
Add DST reminders and session info UNDER Session Configuration heading

Changes made WITHIN the Session Configuration section (collapsible):
- Added Next Session and Last Session info
- Added 4 permanent DST reminders for Apple Calendar sync
- Removed Oct 20 session from Future Sessions (already happened)

Headings remain fully collapsible - all content is UNDER headings, not between them.
```

**User role:** 
- You don't run git commands
- You ask AI to commit or restore
- AI knows exactly where to look and what to do

---

### 2. Obsidian Git Plugin Auto-Commits

**Purpose:** Automatic backup of user-created content

**How it works:**
- Auto-commits every 10 minutes
- Simple message: `vault backup: 2025-10-20 16:34:52`
- Does NOT trigger pre-commit hooks (bypasses validation)
- Backs up ALL Apex_Next content (entire vault)

**Configuration:**
```json
{
  "autoSaveInterval": 10,          // Every 10 minutes
  "autoPushInterval": 0,            // No auto-push
  "autoPullInterval": 0,            // No auto-pull
  "disablePopups": true,            // No notifications
  "disableRemote": true,            // Local only (no GitHub)
  "showStatusBar": true             // Show git status
}
```

**User role:**
- Nothing - it's fully automatic
- Protects your work between AI commits
- Safety net for user-created content

---

## Why Two Workflows?

**Obsidian Git Plugin:**
- ✅ Automatic - no thinking required
- ✅ Frequent - every 10 minutes
- ✅ Catches everything - user edits, task checks, notes
- ❌ Generic messages - hard to find specific changes
- ❌ No validation - could commit broken state

**AI Git Commits:**
- ✅ Meaningful messages - easy to find changes
- ✅ Validated - pre-commit hooks ensure quality
- ✅ Contextual - explains WHY changes were made
- ❌ Manual - requires AI to run
- ❌ Less frequent - only when work is done

**Together:**
- Never lose work (10-min auto-backups)
- Easy to find important changes (AI commits)
- Quality control (pre-commit validation)
- Fast recovery (AI knows git history)

---

## Git Repository Scope

**What's in the Git repo:**
```
Apex_Next/                    # ENTIRE vault is in Git
├── .git/                     # Git repository
├── System/                   # ✅ Tracked
├── Users/                    # ✅ Tracked
└── .obsidian/                # ✅ Tracked (settings)
```

**What's ignored (.gitignore):**
```
.obsidian/workspace*          # Machine-specific
.DS_Store                     # macOS metadata
*.tmp, *.log                  # Temporary files
node_modules/                 # Dependencies
```

**Key point:** The entire Apex_Next vault is ONE Git repository.

---

## Syncthing Setup

**Purpose:** Sync Apex projects between devices (Mac Mini ↔ MacBook ↔ Windows PC)

**What gets synced:**
```
Apex_Next/
└── Users/
    └── len/
        ├── Projects/          # ✅ SYNC (active work)
        ├── Archive/           # ✅ SYNC (permanent records)
        └── Config/            # ✅ SYNC (user settings)
```

**What does NOT get synced:**
```
System/                        # Optional (Git is primary)
.git/                          # Git handles this separately
.obsidian/workspace*           # Machine-specific
.backups/                      # Local only
```

**How it works:**
1. Syncthing runs on all devices
2. Watches for file changes
3. Syncs changes in real-time (~60 seconds)
4. Creates `.sync-conflict` files if both machines edit same file

**Configuration:**
- Local network only (most secure)
- Send & Receive mode (both can edit)
- Ignores Git repo, backups, temp files

**See:** [[Syncthing_Setup|Syncthing Setup Guide]] for full details

---

## How Git and Syncthing Work Together

### Scenario 1: Working on Mac Mini (Master)

1. You edit files in Obsidian
2. Obsidian Git auto-commits every 10 minutes
3. Syncthing syncs changes to MacBook/Windows
4. When work is done, AI makes meaningful commit
5. Git history preserved on all devices

### Scenario 2: Working on MacBook (Remote)

1. You edit files in Obsidian
2. Obsidian Git auto-commits every 10 minutes (local)
3. Syncthing syncs changes back to Mac Mini
4. Mac Mini's Obsidian Git sees changes, auto-commits
5. Both machines have full Git history

### Scenario 3: Conflict (Both Editing Same File)

**Syncthing conflict:**
1. Both machines edit same file
2. Syncthing creates: `file.sync-conflict-20251020-163452.md`
3. You review both versions
4. Keep correct one, delete conflict file
5. AI commits the resolved version

**Git conflict:**
- Unlikely - Obsidian Git auto-commits frequently
- If happens, AI resolves using `git merge` or `git rebase`

---

## Master Machine (Mac Mini)

**Why Mac Mini is "master":**
- Always on
- Primary workspace
- Most up-to-date
- Runs all automation scripts

**Other machines:**
- Sync TO Mac Mini
- Can work independently
- Changes flow back to master
- Full Git history on all

---

## Backup Strategy (Layered)

### Layer 1: Obsidian Git (Every 10 minutes)
- **What:** All Apex_Next content
- **Purpose:** Immediate recovery
- **Frequency:** 10 minutes
- **Retention:** Forever (Git history)

### Layer 2: Syncthing (Real-time)
- **What:** User projects, archive, config
- **Purpose:** Multi-device redundancy
- **Frequency:** ~60 seconds
- **Retention:** Current state only

### Layer 3: Time Machine (Hourly)
- **What:** Full Mac Mini system
- **Purpose:** Disaster recovery
- **Frequency:** Hourly
- **Retention:** 30 days (configurable)

### Layer 4: Offsite Backup (Optional)
- **What:** Critical data
- **Purpose:** Ultimate safety
- **Frequency:** Your schedule
- **Retention:** Your choice

---

## Recovery Scenarios

### Scenario 1: Accidentally Deleted File (5 minutes ago)

**Solution:** Ask AI to restore from Git
```bash
# AI runs:
git log --all --full-history -- path/to/file.md
git checkout <commit-hash> -- path/to/file.md
```

### Scenario 2: Need to Undo Changes (Today)

**Solution:** Ask AI to show recent commits and restore
```bash
# AI runs:
git log --oneline -20
git revert <commit-hash>
# Or: git reset --hard <commit-hash>
```

### Scenario 3: File Corrupted (Unknown When)

**Solution:** Ask AI to find last good version
```bash
# AI runs:
git log --all -- path/to/file.md
git show <commit-hash>:path/to/file.md
```

### Scenario 4: Entire Vault Corrupted

**Solution:** 
1. Check Syncthing on other device (might have good copy)
2. Ask AI to restore from Time Machine
3. Ask AI to restore from Git (nuclear option)

---

## Best Practices

### For You (User)

**DO:**
- ✅ Work normally in Obsidian
- ✅ Let Obsidian Git auto-commit
- ✅ Ask AI to commit when work is done
- ✅ Ask AI to restore if needed
- ✅ Communicate before editing shared files

**DON'T:**
- ❌ Run git commands manually
- ❌ Disable Obsidian Git plugin
- ❌ Delete `.git` folder
- ❌ Edit files on multiple machines simultaneously

### For AI (Cascade)

**DO:**
- ✅ Make meaningful commits with context
- ✅ Run pre-commit hooks (validation)
- ✅ Check git status before committing
- ✅ Explain what changed and why
- ✅ Never remove user content without permission

**DON'T:**
- ❌ Make commits without validation
- ❌ Remove user content
- ❌ Commit broken state
- ❌ Use generic commit messages

---

## Troubleshooting

### Obsidian Git Plugin Not Committing

**Check:**
1. Plugin enabled in Obsidian settings
2. `autoSaveInterval` set to 10 (not 0)
3. No Git errors in Obsidian console
4. Git repository exists (`.git` folder)

**Solution:** Ask AI to check Git status and fix

### Syncthing Not Syncing

**Check:**
1. Syncthing running on both machines
2. Both machines on same network
3. Folder paths exist
4. No firewall blocking

**Solution:** See [[Syncthing_Setup#Troubleshooting|Syncthing Troubleshooting]]

### Git History Too Large

**Check:**
```bash
du -sh .git
```

**Solution:** Ask AI to:
1. Clean up old backups
2. Run `git gc` (garbage collection)
3. Consider shallow clone for remote machines

---

## Future Enhancements

### Planned

1. **Remote Git backup** (GitHub/GitLab)
   - Push meaningful commits to remote
   - Keep auto-commits local only
   - Requires remote setup

2. **Multi-user Git** (Jana)
   - Separate branches per user
   - Merge strategies
   - Conflict resolution workflow

3. **Automated cleanup**
   - Archive old auto-commits
   - Keep meaningful commits forever
   - Reduce repo size

### Under Consideration

1. **Git LFS** (Large File Storage)
   - For game assets, videos
   - Keep repo size manageable

2. **Syncthing versioning**
   - Keep old versions of files
   - Additional safety layer

---

## Quick Reference

### Check Git Status
**Ask AI:** "What's the current git status?"

### Restore File
**Ask AI:** "Restore [filename] from [time/commit]"

### View Recent Changes
**Ask AI:** "Show me recent commits" or "What changed today?"

### Resolve Conflict
**Ask AI:** "I have a sync conflict in [filename], help me resolve it"

### Check Syncthing
**macOS:** Open http://127.0.0.1:8384
**Windows:** Check SyncTrayzor system tray

---

## Related Documentation

- [[Syncthing_Setup|Syncthing Setup Guide]] - Full Syncthing configuration
- [[Intelligence_System_Plan|Intelligence System Plan]] - Context management
- [[Deployment_Strategy|Deployment Strategy]] - Overall Apex architecture

---

**Remember:** You don't need to understand Git or Syncthing deeply. Just ask AI when you need something restored or fixed. AI knows exactly where to look and what to do.
