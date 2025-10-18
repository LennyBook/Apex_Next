#!/bin/bash

# Minimal session start for Apex development work
# Loads only essential context - git provides the rest

CURRENT_TIME=$(date +"%H:%M")
CURRENT_DATE=$(date +"%d/%m/%Y")

PROMPT=$(cat << EOF
/start

Current time: ${CURRENT_TIME} Slovakia time
Current date: ${CURRENT_DATE}
Session type: Apex Development
Focus: System setup and organization
Mode: "Yes, but" (technical - push back when unclear)

Read these files (FULL CONTENT):

SYSTEM CONTEXT (who you are, how to work):
1. /Users/len/Apex_Next/System/Context/AI_Instructions.md
2. /Users/len/Apex_Next/System/Context/Session_Protocol.md

USER CONTEXT (who Len is):
3. /Users/len/Apex_Next/Users/Len/Len_Quick_Context.md

CURRENT WORK (what to do next):
4. /Users/len/Apex_Next/System/Tasks/Active/NEXT_ACTION.md

Then read last 5 git commits for context:
(Run in /Users/len/Apex_Next: git log -5 --oneline)

Then read COMMIT_CONTEXT.md (last 3 entries only):
5. /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Session/COMMIT_CONTEXT.md

Confirm understanding and ready to work.

If you need additional context during session, I will trigger:
- /check-overview -> Load System/Context/Apex_Overview.md
- /check-decisions -> Load DECISIONS.md
- /check-docs -> Load DOCUMENTATION_STRATEGY.md (where to put files)

Do not load these unless explicitly requested.
EOF
)

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display in terminal for verification
echo ""
echo "=== 📋 APEX SESSION START COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat ==="
echo ""
