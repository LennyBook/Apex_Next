#!/bin/bash

# Add nuance to COMMIT_CONTEXT.md
# Standalone script - no .zshrc dependency

PROMPT=$(cat << 'EOF'
/add-nuance

User will provide nuance to add to COMMIT_CONTEXT.md

Example nuances:
- Technical details I might have missed
- Why a decision was made (context I don't have)
- Corrections to my understanding
- Important details for next session

I will add this to the most recent entry in COMMIT_CONTEXT.md
under the appropriate section (Technical Details, Nuance, etc.)

User: What nuance should I add?
EOF
)

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display for verification
echo ""
echo "=== 🔄 ADD NUANCE PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat, then add your nuance ==="
echo ""
