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
NEXT_SESSION=$(grep -n "^### 📆 Session" "$CLIENT_DASHBOARD" | grep -A 5 "\[START\]\|\[END\]\|\[HOURS\]" | head -1)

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
echo "Enter session details (24-hour format):"
echo ""

read -p "Start time (e.g., 07:00): " START_TIME
read -p "End time (e.g., 13:00): " END_TIME
read -p "Remote hours (e.g., 1.0 or 0): " REMOTE_HOURS

echo ""
echo "📝 Session details:"
echo "   Time: $START_TIME to $END_TIME"
echo "   Remote: $REMOTE_HOURS hours"
echo ""

read -p "Update session? (y/n): " CONFIRM

if [ "$CONFIRM" != "y" ]; then
    echo "❌ Cancelled"
    exit 0
fi

# Create backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup"

# Update the session using sed to replace placeholders
# Replace [START] with actual start time
sed -i '' "s/\[START\]/$START_TIME/g" "$CLIENT_DASHBOARD"

# Replace [END] with actual end time  
sed -i '' "s/\[END\]/$END_TIME/g" "$CLIENT_DASHBOARD"

# Replace [HOURS] with remote hours (only first occurrence to avoid replacing future sessions)
sed -i '' "0,/\[HOURS\]/s/\[HOURS\]/$REMOTE_HOURS/" "$CLIENT_DASHBOARD"

echo ""
echo "✅ Session updated!"
echo ""
echo "Next steps:"
echo "1. Add tasks to Completed section"
echo "2. After session, run 'Move Tasks' to archive"
echo "3. Generate invoice when ready"
echo ""
