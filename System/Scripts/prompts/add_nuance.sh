#!/bin/bash

# Add nuance to COMMIT_CONTEXT.md
# Standalone script - no .zshrc dependency

PROMPT="/add-nuance

User will provide nuance to add to COMMIT_CONTEXT.md

File location: /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/COMMIT_CONTEXT.md

Example nuances:
- Technical details I might have missed
- User preferences that influenced decisions
- Corrections to my understanding
- Important details for next session

I will add this to the most recent entry in COMMIT_CONTEXT.md
under the appropriate section (Technical Details, Nuance, etc.)

User: What nuance should I add?"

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
