#!/bin/bash

# Prepare Next Session - Fill in template for upcoming client session
# Usage: Called from Obsidian dashboard button

set -e

VAULT_PATH="/Users/len/Apex_Next/Projects"
CLIENT_NAME="$1"

if [ -z "$CLIENT_NAME" ]; then
    echo "❌ Error: Client name required"
    echo "Usage: prepare_next_session.sh <client_name>"
    exit 1
fi

# Find client dashboard
CLIENT_DASHBOARD=$(find "$VAULT_PATH/Consulting/Clients" -name "*${CLIENT_NAME}*Dashboard*.md" | head -1)

if [ -z "$CLIENT_DASHBOARD" ]; then
    echo "❌ Error: Could not find dashboard for $CLIENT_NAME"
    exit 1
fi

echo "📋 Preparing next session for $CLIENT_NAME"
echo ""

# Find next session with template placeholders
NEXT_SESSION=$(grep -n "^### 📆 Session" "$CLIENT_DASHBOARD" | grep -A 5 "TBA\|xxx" | head -1)

if [ -z "$NEXT_SESSION" ]; then
    echo "✅ No template sessions found - all sessions filled in!"
    exit 0
fi

# Extract session date from heading
SESSION_LINE=$(echo "$NEXT_SESSION" | cut -d: -f1)
SESSION_HEADING=$(sed -n "${SESSION_LINE}p" "$CLIENT_DASHBOARD")
SESSION_DATE=$(echo "$SESSION_HEADING" | grep -oE '[0-9]{2}/[0-9]{2}/[0-9]{4}' || echo "Unknown")

echo "Found session: $SESSION_DATE"
echo ""

# Prompt for session details
echo "Enter session details:"
echo ""

read -p "Start time (e.g., 7:00 AM): " START_TIME
read -p "End time (e.g., 1:00 PM): " END_TIME
read -p "In-person hours (e.g., 5.75): " HOURS
read -p "Remote hours (e.g., 1.0 or 0): " REMOTE_HOURS

# Calculate total
TOTAL_HOURS=$(echo "$HOURS + $REMOTE_HOURS" | bc)

echo ""
echo "📝 Session details:"
echo "   Time: $START_TIME - $END_TIME"
echo "   In-person: $HOURS hours"
echo "   Remote: $REMOTE_HOURS hours"
echo "   Total: $TOTAL_HOURS hours"
echo ""

read -p "Update session? (y/n): " CONFIRM

if [ "$CONFIRM" != "y" ]; then
    echo "❌ Cancelled"
    exit 0
fi

# Create backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup"

# Update the session
# Find the Time line after this session heading
TIME_LINE=$((SESSION_LINE + 1))

# Build replacement text
if [ "$REMOTE_HOURS" = "0" ] || [ "$REMOTE_HOURS" = "0.0" ]; then
    NEW_TIME="**Time:** $START_TIME - $END_TIME = $HOURS hours. Total = $TOTAL_HOURS hours"
else
    NEW_TIME="**Time:** $START_TIME - $END_TIME = $HOURS hours + Remote $REMOTE_HOURS hours. Total = $TOTAL_HOURS hours"
fi

# Replace the Time line
sed -i '' "${TIME_LINE}s|.*|$NEW_TIME|" "$CLIENT_DASHBOARD"

echo ""
echo "✅ Session updated!"
echo ""
echo "Next steps:"
echo "1. Add tasks to Completed section"
echo "2. After session, run 'Move Tasks' to archive"
echo "3. Generate invoice when ready"
echo ""
