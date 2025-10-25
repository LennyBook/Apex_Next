---
doc_type: configuration
purpose: "Policy for safe use of Windsurf within Apex_Next environment"
last_updated: 2025-10-25
---

# Windsurf Usage Policy - Apex_Next

## ⚠️ CRITICAL: Windsurf Has NO Git Access

Windsurf is available for **coding tasks only** using the free SWE-1 model while subscription is active. It is **explicitly blocked** from any git operations.

## Why Windsurf Is Restricted

**Previous Issues:**
- Windsurf auto-staged 14,138+ files without explicit permission
- Included binary media files, game assets, sensitive personal files
- Bloated git repository beyond usability
- Created merge conflicts with Obsidian's git plugin

**Lesson Learned:**
- AI tools with git access can cause data loss
- Auto-staging is dangerous in multi-tool environments
- Need explicit human control over version control

## ✅ What Windsurf CAN Do

Use Windsurf for:
1. **Coding tasks** - Write/debug Python scripts
2. **File editing** - Create/modify code and documentation files
3. **Testing** - Run tests locally on your machine
4. **Problem solving** - Help with logic, algorithms, debugging
5. **Code review** - Analyze and suggest improvements

**Allowed Model:** SWE-1 (free tier during active subscription)

## ❌ What Windsurf CANNOT Do

Windsurf is **blocked from:**
1. ❌ Git operations (`git add`, `git commit`, `git push`, etc.)
2. ❌ Creating/modifying `.git` folder or git config
3. ❌ Accessing git history or git blame
4. ❌ Auto-staging files
5. ❌ Pre-commit hook interactions

## How Git Control Is Managed

### Single Source of Truth: Obsidian Git Plugin
- **Only auto-committer** in the system
- Commits every 10 minutes when you edit files
- You see what changed in Obsidian before commit
- Fully transparent, predictable behavior

### Manual Commits: Claude in Chat
- Handle when you explicitly request commits
- You control commit messages and content
- Happens only when discussed and approved
- Visible in git log for accountability

### Windsurf: No Git Access
- Local file changes only
- No automatic commits
- No git staging
- Edits appear in git status (you decide to commit or not)

## Configuration Details

**Git Safety Config (Applied 25/10/2025):**
```
core.safecrlf=warn                 # Prevent line ending issues
core.autocrlf=false                # No automatic conversions
core.ignorestat=true               # Ignore file stat changes
status.aheadBehind=false           # Faster status checks
```

**Updated .gitignore:**
- Binary media files (jpg, png, mp4, etc.)
- Game assets (DSNNW, Futures_Present_Past)
- Personal/Financial files
- SMS HTML exports
- TEMP folders
- Archives

## How to Use Windsurf Safely

### Before Starting
1. Check git status: `git status` in terminal
2. Verify Obsidian is open (auto-backup running)
3. Note what files you're about to edit

### During Session
1. Edit code/documentation files
2. Don't run git commands in Windsurf terminal
3. Test locally (Python scripts, etc.)
4. Focus on coding, not version control

### After Session
1. Obsidian will auto-commit changes
2. Check git log to see what was tracked
3. If you need manual commit, ask Claude in chat

## Workflow Example

**Scenario: Fix a bug in send_invoice.py**

```
Step 1: Open send_invoice.py in Windsurf
  └─ Windsurf: Edit code, test locally

Step 2: Make changes
  └─ File shows as "M" (modified) in git status

Step 3: Windsurf finishes
  └─ Don't run git commands in Windsurf

Step 4: Obsidian sees change
  └─ Auto-commits after 10 min (or manually trigger if needed)

Step 5: You verify commit in git log
  └─ Change is tracked with Obsidian timestamp

Step 6: Done
  └─ Rollback available if needed
```

## If Windsurf Tries to Commit

**DO NOT ALLOW IT.**

If you see Windsurf trying to:
- Run `git add`, `git commit`, `git push`
- Modify `.git` folder
- Access git configuration

**Immediately stop and:**
1. Do not approve the action
2. Report to Claude in next chat
3. We'll review and add additional safety guards

## Fallback: Emergency Reset

If git gets corrupted or Windsurf breaks something:

```bash
# Reset to last good commit
git reset --hard HEAD~1

# Or restore specific file from Time Machine
# System will handle this via Claude in chat
```

## Data Safety Layers

1. **Time Machine** (Complete backup)
   - Hourly snapshots of everything
   - Restore any file, any time

2. **Obsidian Git Plugin** (Auto-backup)
   - 10-minute auto-commits of edited files
   - You see changes before they're committed

3. **Claude in Chat** (Manual recovery)
   - Can restore deleted files from git history
   - Can roll back commits
   - Acts as human-in-the-loop for complex operations

4. **This Policy** (Prevention)
   - Windsurf restricted to code editing
   - No git access = no data loss from tools
   - You remain in control

## Questions?

**Before using Windsurf for anything:**
- Ask yourself: "Will this tool touch git?"
- If yes: Don't do it in Windsurf, do it in chat with Claude
- If no: Windsurf is fine

---

**Policy Effective Date:** 2025-10-25
**Last Review:** 2025-10-25
**Next Review:** After Windsurf subscription expires (approx 2025-11-XX)

**Authorized By:** Len (user)
**Implemented By:** Claude Code (Haiku model)
