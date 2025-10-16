# Git Configuration

**Purpose:** Git hooks and configuration for Apex_Next  
**Location:** System/Config/git/

---

## Pre-Commit Hook

**File:** `pre-commit.sh`  
**Active Location:** `.git/hooks/pre-commit`

### What It Checks

1. **YAML Frontmatter** - Documentation files must have metadata
2. **Task Files** - Task files must have frontmatter with status
3. **Naming Conventions** - Warns on spaces and camelCase
4. **File Locations** - Warns on files in wrong places
5. **Session Handoff** - Ensures NEXT_ACTION.md exists

### Installation

If the hook gets lost or needs reinstalling:

```bash
cp System/Config/git/pre-commit.sh .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

### Why This Matters

The pre-commit hook is our **checks and balances** system:
- Catches mistakes before they're committed
- Enforces naming conventions
- Validates file structure
- Ensures session continuity
- Prevents documentation sprawl

**Without it:** AI can create files anywhere with any name  
**With it:** AI gets immediate feedback on mistakes

---

## Maintenance

**When to update:**
- Adding new file validation rules
- Changing naming conventions
- Adding new required metadata fields
- Improving error messages

**How to update:**
1. Edit `.git/hooks/pre-commit`
2. Test with a commit
3. Copy to `System/Config/git/pre-commit.sh` (for version control)
4. Commit both the hook copy and this README

---

**Last Updated:** 16/10/2025  
**Version:** 2.0 (Comprehensive checks)
