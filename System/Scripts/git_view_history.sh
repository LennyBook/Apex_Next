#!/bin/bash
# Git View History - Show recent commits
# Usage: Called from Obsidian button

cd /Users/len/Apex_Next

echo "📜 Recent Git History (Last 20 commits)"
echo "========================================"
echo ""

# Show last 20 commits with dates
git log --oneline --date=short --format="%C(yellow)%h%C(reset) %C(green)%ad%C(reset) %s" -20

echo ""
echo "========================================"
echo "💡 To restore a file, copy the commit hash (yellow) and ask AI"
