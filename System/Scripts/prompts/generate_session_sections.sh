#!/bin/bash

# Generate AI prompt for creating upcoming session sections
# This creates a prompt to copy to clipboard for AI to generate session entries

PROMPT=$(cat <<'EOF'
Generate upcoming session entries for the next 4 weeks starting from today.

Format each entry as:
- [ ] Session: [DayName] [DD/MM/YYYY] - 6:00 AM / 4:00 PM Sydney (@YYYY-MM-DD 06:00)

Use Mondays only. Start from the next Monday after today.

Example output:
- [ ] Session: Monday 21/10/2025 - 6:00 AM / 4:00 PM Sydney (@2025-10-21 06:00)
- [ ] Session: Monday 28/10/2025 - 6:00 AM / 4:00 PM Sydney (@2025-10-28 06:00)
- [ ] Session: Monday 04/11/2025 - 6:00 AM / 4:00 PM Sydney (@2025-11-04 06:00)
- [ ] Session: Monday 11/11/2025 - 6:00 AM / 4:00 PM Sydney (@2025-11-11 06:00)
EOF
)

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display in terminal
echo "=== AI PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "==================================="
echo "Paste this into your AI assistant to generate upcoming sessions."
