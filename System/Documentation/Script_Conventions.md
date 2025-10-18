# Apex Script Conventions

**Last Updated:** 18/10/2025

## Overview

This document defines the standard conventions for all Apex scripts to ensure portability, maintainability, and AI-assisted development.

---

## Directory Structure

```
System/Scripts/
├── core/              # Core utilities (called by other scripts)
│   ├── path_utils.sh
│   ├── backup_utils.sh
│   └── logging.sh
├── templates/         # Script templates for new scripts
│   ├── basic_script.sh
│   └── client_script.sh
└── prompts/           # User-facing scripts (run directly)
    ├── add_future_sessions_bronwyn.sh
    └── generate_invoice.sh
```

---

## Path Resolution

### Standard Approach (All Scripts)

```bash
#!/bin/bash
set -e

# 1. Determine script location
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 2. Calculate Apex root (relative to script location)
# For scripts in System/Scripts/prompts/
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

# 3. Define standard paths
SYSTEM_DIR="$APEX_ROOT/System"
USERS_DIR="$APEX_ROOT/Users"

# 4. Get current user (or specify)
CURRENT_USER="${APEX_USER:-len}"  # Default to 'len', override with env var
USER_WORKSPACE="$USERS_DIR/$CURRENT_USER"

# 5. Define user paths
USER_PROJECTS="$USER_WORKSPACE/Projects"
USER_ARCHIVE="$USER_WORKSPACE/Archive"
USER_CONFIG="$USER_WORKSPACE/Config"
USER_BACKUPS="$USER_PROJECTS/.backups"
```

### Path Hierarchy

**Priority order:**
1. **Environment variable** - `$APEX_ROOT`, `$APEX_USER`
2. **Relative path** - Calculate from script location
3. **Config file** - `$USER_WORKSPACE/Config/preferences.json` (future)

---

## Cross-Platform Compatibility

### Line Endings

**All scripts must use LF (Unix) line endings:**
```bash
# .gitattributes
*.sh text eol=lf
*.bash text eol=lf
```

**Windows users:** Git will auto-convert on checkout

### Path Separators

**Always use forward slashes in scripts:**
```bash
# ✅ Good (works on both)
FILE_PATH="$USER_PROJECTS/Consulting/Clients/client.md"

# ❌ Bad (Windows-specific)
FILE_PATH="$USER_PROJECTS\Consulting\Clients\client.md"
```

**Bash handles forward slashes on Windows correctly.**

### Commands

**Use portable commands:**
```bash
# ✅ Good (portable)
find "$DIR" -name "*.md"
grep -r "pattern" "$DIR"
date "+%Y-%m-%d"

# ❌ Bad (macOS-specific)
gfind "$DIR" -name "*.md"  # GNU find
date -j -f "%Y-%m-%d"      # BSD date
```

**For macOS-specific commands, check platform:**
```bash
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS-specific
    DATE_CMD="date -j"
else
    # Linux/Windows (Git Bash)
    DATE_CMD="date"
fi
```

---

## Script Template

### Basic Script Structure

```bash
#!/bin/bash
#
# Script Name: example_script.sh
# Description: Brief description of what this script does
# Author: Len
# Created: YYYY-MM-DD
# Last Modified: YYYY-MM-DD
#
# Usage: ./example_script.sh [options]
#

set -e  # Exit on error
set -u  # Exit on undefined variable
set -o pipefail  # Exit on pipe failure

# ============================================================================
# CONFIGURATION
# ============================================================================

# Determine script location and Apex root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

# Standard paths
SYSTEM_DIR="$APEX_ROOT/System"
USERS_DIR="$APEX_ROOT/Users"
CURRENT_USER="${APEX_USER:-len}"
USER_WORKSPACE="$USERS_DIR/$CURRENT_USER"
USER_PROJECTS="$USER_WORKSPACE/Projects"
USER_BACKUPS="$USER_PROJECTS/.backups"

# Script-specific configuration
SCRIPT_NAME="$(basename "$0")"
LOG_FILE="$USER_WORKSPACE/Config/logs/${SCRIPT_NAME%.sh}.log"

# ============================================================================
# FUNCTIONS
# ============================================================================

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

error() {
    echo "❌ ERROR: $*" >&2
    exit 1
}

create_backup() {
    local file="$1"
    local backup_dir="$USER_BACKUPS"
    local timestamp=$(date "+%Y%m%d_%H%M%S")
    local filename=$(basename "$file")
    local backup_file="$backup_dir/${filename%.md}_${timestamp}.md"
    
    mkdir -p "$backup_dir"
    cp "$file" "$backup_file"
    log "📦 Backup created: $(basename "$backup_file")"
    
    # Cleanup old backups (keep last 7 days)
    find "$backup_dir" -name "${filename%.md}_*.md" -mtime +7 -delete
}

# ============================================================================
# MAIN SCRIPT
# ============================================================================

main() {
    log "🚀 Starting $SCRIPT_NAME"
    
    # Your script logic here
    
    log "✅ $SCRIPT_NAME completed successfully"
}

# Run main function
main "$@"
```

---

## Logging

### Standard Log Levels

```bash
log_info() {
    echo "ℹ️  INFO: $*"
}

log_success() {
    echo "✅ SUCCESS: $*"
}

log_warning() {
    echo "⚠️  WARNING: $*"
}

log_error() {
    echo "❌ ERROR: $*" >&2
}

log_debug() {
    if [ "${DEBUG:-0}" = "1" ]; then
        echo "🔍 DEBUG: $*"
    fi
}
```

### Usage

```bash
log_info "Processing file: $filename"
log_success "File processed successfully"
log_warning "File already exists, skipping"
log_error "File not found: $filename"
log_debug "Variable value: $var"
```

---

## Backup Strategy

### Before Modifying Files

```bash
# Always create backup before modifications
TARGET_FILE="$USER_PROJECTS/Consulting/Clients/client.md"

if [ -f "$TARGET_FILE" ]; then
    create_backup "$TARGET_FILE"
fi

# Now safe to modify
echo "New content" >> "$TARGET_FILE"
```

### Backup Location

**All backups go to:**
```
Users/{username}/Projects/.backups/
```

**Naming convention:**
```
{original_filename}_{YYYYMMDD_HHMMSS}.md
```

**Retention:**
- Auto-delete after 7 days
- Implemented in each script

---

## Error Handling

### Standard Approach

```bash
set -e  # Exit on error

# For commands that might fail
if ! command_that_might_fail; then
    log_error "Command failed"
    exit 1
fi

# For optional commands
command_that_might_fail || log_warning "Command failed but continuing"

# For critical sections
if [ ! -f "$REQUIRED_FILE" ]; then
    error "Required file not found: $REQUIRED_FILE"
fi
```

---

## User Input

### Prompts

```bash
read -p "Enter client name: " CLIENT_NAME

# With default
read -p "Number of sessions [3]: " NUM_SESSIONS
NUM_SESSIONS=${NUM_SESSIONS:-3}

# Yes/No confirmation
read -p "Continue? (y/n): " CONFIRM
if [[ ! "$CONFIRM" =~ ^[Yy]$ ]]; then
    echo "Cancelled"
    exit 0
fi
```

### Command-Line Arguments

```bash
# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -u|--user)
            CURRENT_USER="$2"
            shift 2
            ;;
        -n|--num-sessions)
            NUM_SESSIONS="$2"
            shift 2
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        *)
            error "Unknown option: $1"
            ;;
    esac
done
```

---

## Testing

### Test Script Paths

```bash
# Test path resolution
echo "APEX_ROOT: $APEX_ROOT"
echo "USER_WORKSPACE: $USER_WORKSPACE"
echo "USER_PROJECTS: $USER_PROJECTS"

# Verify directories exist
[ -d "$APEX_ROOT" ] || error "APEX_ROOT not found"
[ -d "$USER_WORKSPACE" ] || error "USER_WORKSPACE not found"
```

### Dry Run Mode

```bash
DRY_RUN="${DRY_RUN:-0}"

if [ "$DRY_RUN" = "1" ]; then
    echo "DRY RUN: Would execute: $command"
else
    eval "$command"
fi
```

**Usage:**
```bash
DRY_RUN=1 ./script.sh  # Test without changes
./script.sh            # Actually run
```

---

## AI-Assisted Development

### What AI Knows

**AI (Cascade) automatically knows:**
- Standard directory structure
- Path resolution conventions
- Script template format
- Logging conventions
- Backup strategy

**When generating scripts, AI will:**
- Use relative paths automatically
- Follow naming conventions
- Include proper error handling
- Add logging
- Create backups before modifications

### Script Location Matters

**AI determines paths based on script location:**

```
System/Scripts/prompts/script.sh
→ APEX_ROOT is ../../../

System/Scripts/core/util.sh
→ APEX_ROOT is ../../../

System/Scripts/templates/template.sh
→ APEX_ROOT is ../../../
```

**All scripts at same depth = same relative path**

---

## Maintenance

### Regular Tasks

**Weekly:**
- Review script logs
- Check backup folder sizes
- Test critical scripts

**Monthly:**
- Update script documentation
- Review and refactor old scripts
- Check for deprecated commands

**Yearly:**
- Major version updates
- Architecture review
- Performance optimization

---

## Migration Guide

### Moving Scripts

**If moving a script to different location:**

1. Update `APEX_ROOT` calculation
2. Test path resolution
3. Update documentation

**Example:**
```bash
# Before (in prompts/):
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

# After (in core/):
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"  # Same depth, no change

# After (in root/):
APEX_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"  # Different depth
```

---

## Quick Reference

### Standard Variables

```bash
APEX_ROOT           # /Users/len/Apex_Next
SYSTEM_DIR          # $APEX_ROOT/System
USERS_DIR           # $APEX_ROOT/Users
CURRENT_USER        # len (or from $APEX_USER)
USER_WORKSPACE      # $USERS_DIR/$CURRENT_USER
USER_PROJECTS       # $USER_WORKSPACE/Projects
USER_ARCHIVE        # $USER_WORKSPACE/Archive
USER_CONFIG         # $USER_WORKSPACE/Config
USER_BACKUPS        # $USER_PROJECTS/.backups
```

### Standard Functions

```bash
log()               # Log message
error()             # Log error and exit
create_backup()     # Create timestamped backup
log_info()          # Info message
log_success()       # Success message
log_warning()       # Warning message
log_error()         # Error message
log_debug()         # Debug message (if DEBUG=1)
```

---

**Questions or improvements?** Update this document and commit changes.
