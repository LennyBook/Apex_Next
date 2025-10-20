#!/bin/bash
# Git Save Point - Manual commit with timestamp
# Usage: Called from Obsidian button

cd /Users/len/Apex_Next

# Get current timestamp
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

# Add all changes
git add -A

# Commit with save point message
git commit -m "💾 Save Point: $TIMESTAMP

Manual save point created while working on client files.
Auto-backup for independent (non-AI) work."

# Show result
echo "✅ Save point created: $TIMESTAMP"
echo ""
echo "Recent commits:"
git log --oneline -5
