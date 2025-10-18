#!/bin/bash

# Context refresh - Reload key files when AI forgets
# Standalone script - no .zshrc dependency

cd /Users/len/Apex_Next

PROMPT=$(cat << 'EOF'
/refresh-context

Context refresh triggered. Reloading key files...

Please reload (FULL CONTENT):
1. /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/DOCUMENTATION_STRATEGY.md
2. /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/NEXT_ACTION.md

Recent work (last 3 commits):
EOF
)

PROMPT="$PROMPT
$(git log -3 --oneline)

Confirm you understand:
- Where to create docs (decision matrix from DOCUMENTATION_STRATEGY)
- What metadata to add (doc_type + topics minimum)
- Current task (from NEXT_ACTION)
- Recent work (from commits above)

Ready to continue.
"

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display for verification
echo ""
echo "=== 🔄 CONTEXT REFRESH PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat ==="
echo ""
