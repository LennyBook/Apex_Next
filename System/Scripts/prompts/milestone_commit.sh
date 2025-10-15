#!/bin/bash

# Milestone commit - AI documents completed work
# Standalone script - no .zshrc dependency

cd /Users/len/Apex_Next

echo ""
echo "=== 📍 MILESTONE COMMIT ==="
echo ""
echo "/milestone"
echo ""
echo "Recent changes:"
git status --short
echo ""
echo "Recent commits:"
git log -3 --oneline
echo ""
echo "I will now:"
echo "1. Analyze what I just completed (from git diff and recent work)"
echo "2. Update COMMIT_CONTEXT.md with:"
echo "   - What we built"
echo "   - Why this approach"
echo "   - Technical details (e.g., Chrome vs Safari for PDFs)"
echo "   - Key decisions"
echo "   - Nuance for next session"
echo "3. Commit with detailed message (what, why, impact)"
echo "4. Update NEXT_ACTION.md with next step"
echo "5. Update ACTION_LOG.md with this action"
echo ""
echo "User: Review my documentation and add any nuance I'm missing."
echo ""
