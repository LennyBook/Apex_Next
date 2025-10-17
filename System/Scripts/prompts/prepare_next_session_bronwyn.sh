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

# Find client dashboard (try new naming first, then fall back to old)
CLIENT_DASHBOARD=$(find "$VAULT_PATH/Consulting/Clients" -name "*${CLIENT_NAME}*.md" | head -1)

if [ -z "$CLIENT_DASHBOARD" ]; then
    echo "❌ Error: Could not find dashboard for $CLIENT_NAME"
    exit 1
fi

echo "📋 Preparing next session for $CLIENT_NAME"
echo ""

# Find next session with template placeholders
# First get all session line numbers, then check if file has placeholders after that line
NEXT_SESSION=$(grep -n "^### 📆 Session" "$CLIENT_DASHBOARD" | while read line; do
    LINE_NUM=$(echo "$line" | cut -d: -f1)
    # Check next 5 lines for placeholders
    if sed -n "${LINE_NUM},$((LINE_NUM + 5))p" "$CLIENT_DASHBOARD" | grep -q "\[START\]\|\[END\]\|\[HOURS\]"; then
        echo "$line"
        break
    fi
done | head -1)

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

# Update the session using awk for reliable first-occurrence replacement
# Replace [START] with actual start time (first occurrence only)
awk -v time="$START_TIME" '{if (!done && /\[START\]/) {sub(/\[START\]/, time); done=1} print}' "$CLIENT_DASHBOARD" > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

# Replace [END] with actual end time (first occurrence only)
awk -v time="$END_TIME" '{if (!done && /\[END\]/) {sub(/\[END\]/, time); done=1} print}' "$CLIENT_DASHBOARD" > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

# Replace [HOURS] with remote hours (first occurrence only)
awk -v hours="$REMOTE_HOURS" '{if (!done && /\[HOURS\]/) {sub(/\[HOURS\]/, hours); done=1} print}' "$CLIENT_DASHBOARD" > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

echo ""
echo "✅ Session updated!"
echo ""
echo "Next steps:"
echo "1. Add tasks to Completed section"
echo "2. After session, run 'Move Tasks' to archive"
echo "3. Generate invoice when ready"
echo ""
