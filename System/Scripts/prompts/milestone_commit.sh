#!/bin/bash

# Milestone commit - AI documents completed work
# Standalone script - no .zshrc dependency

cd /Users/len/Apex_Next

PROMPT=$(cat << 'EOF'
/milestone

Recent changes:
EOF
)

PROMPT="$PROMPT
$(git status --short)

Recent commits:
$(git log -3 --oneline)

I will now:
1. Analyze what I just completed (from git diff and recent work)
2. Update COMMIT_CONTEXT.md with:
   - What we built
   - Why this approach
   - Technical details (e.g., Chrome vs Safari for PDFs)
   - Key decisions
   - Nuance for next session
3. Commit with detailed message (what, why, impact)
4. Update NEXT_ACTION.md with next step

File locations:
- COMMIT_CONTEXT.md: /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/COMMIT_CONTEXT.md
- NEXT_ACTION.md: /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/NEXT_ACTION.md

User: Review my documentation and add any nuance I'm missing.
"

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display for verification
echo ""
echo "=== 📍 MILESTONE PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat ==="
echo ""
