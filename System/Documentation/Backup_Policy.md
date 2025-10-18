# Apex Backup Policy

**Last Updated:** 18/10/2025

## Overview

This document defines the standard backup approach for all Apex projects and systems.

## Backup Tiers

### Tier 1: Automatic Script Backups (Hidden)

**Location:** `/Users/len/Apex_Next/Users/Len/Projects/.backups/`

**Purpose:** 
- Automatic safety net created by scripts before making changes
- Quick rollback for recent changes
- Protection against script errors

**Naming Convention:**
```
{ClientName}_{YYYYMMDD_HHMMSS}.md
Example: Bronwyn_Fitzpatrick_20251018_080000.md
```

**Retention Policy:**
- Keep last 7 days
- Auto-delete older backups
- No manual intervention required

**Visibility:**
- Hidden from Obsidian vault scanning
- Hidden from Finder (unless showing hidden files)
- Visible in Terminal/IDE

**When Created:**
- Before any automated script modifications
- Before bulk operations
- Before potentially destructive changes

---

### Tier 2: Manual Archives (Visible)

**Location:** `/Users/len/Apex_Next/Users/Len/Archive/`

**Structure:**
```
Users/Len/Archive/
├── 2024/
│   ├── Clients/
│   ├── Projects/
│   └── Documentation/
└── 2025/
    ├── Clients/
    ├── Projects/
    └── Documentation/
```

**Purpose:**
- Long-term storage of completed work
- Historical reference
- Compliance and record-keeping

**Retention Policy:**
- Permanent storage
- Manual cleanup only
- Review annually

**Visibility:**
- Visible in all file browsers
- Excluded from Obsidian vault scanning (via settings)
- Clearly marked as archive

**When Created:**
- End of year (move old client files)
- Project completion
- Major milestones
- Manual archiving decisions

---

## Obsidian Configuration

**Settings → Files and links → Excluded files:**
```
Users/*/Archive/**
Users/*/Projects/.backups/**
Users/*/Session_History/**
```

This prevents Obsidian and its plugins from scanning backup/archive folders.

---

## Git Integration

**`.gitignore` should include:**
```
Users/*/Projects/
Users/*/Archive/
Users/*/Config/
*.backup
*_backup.*
```

**User data:**
- NOT committed to Git (privacy and size)
- Synced via Syncthing or backed up via Time Machine
- System folder IS committed (portable Apex core)

---

## Best Practices

### For Scripts
1. Always create backup before modifications
2. Use `.backups/` folder with timestamps
3. Implement auto-cleanup (7-day retention)
4. Log backup creation in script output

### For Manual Work
1. Use Git commits for version control
2. Archive completed work at year-end
3. Don't create manual `.backup` files in project folders
4. Use descriptive archive folder names

### For Cleanup
1. `.backups/` - Automatic (7 days)
2. `Archive/` - Manual review annually
3. Git history - Keep indefinitely

---

## Recovery Procedures

### Recent Changes (< 7 days)
1. Check `Users/Len/Projects/.backups/` folder
2. Find timestamped backup
3. Copy back to original location

### Older Changes (System files only)
1. Check Git history: `git log --all -- System/<filename>`
2. Restore from Git: `git checkout <commit> -- System/<filename>`
3. Note: User data not in Git, use Time Machine or Syncthing

### Archived Files
1. Navigate to `Users/Len/Archive/YYYY/`
2. Copy file back to active location
3. Update as needed

---

## Folder Visibility

### Hidden Folders (Dotfiles)
- `Users/*/Projects/.backups/` - Automatic backups
- `.git/` - Version control
- `.vscode/` - Editor settings
- `Users/*/Projects/.obsidian/` - Obsidian config

**View in Finder:** Press `Cmd+Shift+.`

### Visible Folders
- `System/` - Apex core (portable, in Git)
- `Users/` - User workspaces
- `Users/Len/Projects/` - Active work
- `Users/Len/Archive/` - Long-term storage
- `Users/Len/Config/` - User settings

---

## Implementation Checklist

- [x] Create `.backups/` folder
- [x] Create `Archive/` structure
- [x] Update scripts to use new backup system
- [x] Configure Obsidian exclusions
- [x] Update `.gitignore`
- [ ] Document in team wiki
- [ ] Train team members

---

## Notes

- This policy follows Unix/Linux conventions (dotfiles for system/automatic)
- Balances British/Australian clarity with European organization
- Industry-standard approach used by Git, VS Code, Node.js, etc.
- Designed to work across Obsidian, Git, and file system tools

---

**Questions or suggestions?** Update this document and commit changes.
