#!/bin/bash
# Git Status - Show what's changed
# Usage: Called from Obsidian button

cd /Users/len/Apex_Next

echo "📊 Git Status"
echo "============="
echo ""

# Show status
git status --short

echo ""
echo "💡 Modified files are marked with 'M'"
echo "💡 New files are marked with '??'"
echo "💡 Deleted files are marked with 'D'"
