#!/bin/bash
# Git Undo Last Commit - Safely undo the last commit (keeps changes)
# Usage: Called from Obsidian button

cd /Users/len/Apex_Next

echo "⚠️  Undoing Last Commit (keeping your changes)"
echo "=============================================="
echo ""

# Show what will be undone
echo "Last commit:"
git log --oneline -1
echo ""

# Undo last commit but keep changes
git reset --soft HEAD~1

echo "✅ Last commit undone (your changes are still there)"
echo ""
echo "Recent commits:"
git log --oneline -5
