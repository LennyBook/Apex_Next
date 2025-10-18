#!/bin/bash

# Session end protocol
# Standalone script - no .zshrc dependency

cd /Users/len/Apex_Next

PROMPT=$(cat << 'EOF'
/end

Session end protocol:

1. Final commit (if uncommitted changes exist)
2. Update NEXT_ACTION.md with:
   - What we completed today
   - What to do next session
   - Any context needed to resume
3. Confirm completion

File location:
- NEXT_ACTION.md: /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/NEXT_ACTION.md

Current status:
EOF
)

PROMPT="$PROMPT
$(git status --short)

Proceeding with end protocol...
"

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display for verification
echo ""
echo "=== ✅ END SESSION PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat ==="
echo ""
