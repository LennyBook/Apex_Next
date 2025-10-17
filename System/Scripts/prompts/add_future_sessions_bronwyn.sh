#!/bin/bash

# Add Future Sessions - Comprehensive automation
# Adds sessions to BOTH Future Sessions section AND month sections
# Handles DST, reverse chronological order, and reminders

set -e

VAULT_PATH="/Users/len/Apex_Next/Projects"
CLIENT_DASHBOARD="$VAULT_PATH/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
NUM_SESSIONS=3
DST_CHANGE_DATE="2025-10-26"  # Slovakia falls back

echo "📅 Adding $NUM_SESSIONS future sessions..."
echo ""

# Create backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup"

# Find the last (newest) future session in the "Upcoming" list (which is in reverse chronological order)
# So we use head -1 to get the first (newest) entry
LAST_FUTURE=$(grep -E "^\- \[ \] \[\[#📆 Session Monday [0-9]{2}/[0-9]{2}/[0-9]{4}" "$CLIENT_DASHBOARD" | head -1)

if [ -z "$LAST_FUTURE" ]; then
    echo "❌ Error: Could not find future sessions"
    exit 1
fi

# Extract date from last future session
LAST_DATE=$(echo "$LAST_FUTURE" | grep -oE '[0-9]{2}/[0-9]{2}/[0-9]{4}' | head -1)
echo "Last future session: $LAST_DATE"

# Convert DD/MM/YYYY to YYYY-MM-DD
DAY=$(echo "$LAST_DATE" | cut -d/ -f1)
MONTH=$(echo "$LAST_DATE" | cut -d/ -f2)
YEAR=$(echo "$LAST_DATE" | cut -d/ -f3)
LAST_DATE_ISO="$YEAR-$MONTH-$DAY"

# Generate new sessions
FUTURE_REMINDERS=""
MONTH_TEMPLATES=""
CURRENT_DATE="$LAST_DATE_ISO"

for i in $(seq 1 $NUM_SESSIONS); do
    # Calculate next Monday (add 7 days)
    NEXT_DATE_ISO=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%Y-%m-%d" 2>/dev/null)
    NEXT_DATE=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%d/%m/%Y" 2>/dev/null)
    NEXT_DATE_DISPLAY=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%A %d/%m/%Y" 2>/dev/null)
    NEXT_MONTH=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%B %Y" 2>/dev/null)
    
    # Determine Sydney time based on DST
    if [[ "$NEXT_DATE_ISO" < "$DST_CHANGE_DATE" ]]; then
        SYDNEY_TIME="3:00 PM"
    else
        SYDNEY_TIME="4:00 PM"
    fi
    
    echo "Adding: $NEXT_DATE_DISPLAY - Slovakia 6:00 AM / Sydney $SYDNEY_TIME"
    
    # Build Future Sessions reminder (these go in REVERSE order, so prepend)
    REMINDER="- [ ] [[#📆 Session $NEXT_DATE_DISPLAY|Session: $NEXT_DATE_DISPLAY]] - 6:00 AM Slovakia / $SYDNEY_TIME Sydney (@$NEXT_DATE_ISO 06:00)"
    
    if [ -z "$FUTURE_REMINDERS" ]; then
        FUTURE_REMINDERS="$REMINDER"
    else
        FUTURE_REMINDERS="$REMINDER
$FUTURE_REMINDERS"
    fi
    
    # Build month section template
    TEMPLATE="
---
#### 📆 Session $NEXT_DATE_DISPLAY
**Time:** [START] to [END]  
**Remote:** [HOURS]  
**Invoice:** Not Created

**Completed:**
- [ ] TBA
"
    MONTH_TEMPLATES="${MONTH_TEMPLATES}${TEMPLATE}"
    
    CURRENT_DATE="$NEXT_DATE_ISO"
done

echo ""
echo "📝 Updating Future Sessions section..."

# Find line number of "**Upcoming (Reverse Chronological):**"
UPCOMING_LINE=$(grep -n "^\*\*Upcoming (Reverse Chronological):\*\*" "$CLIENT_DASHBOARD" | cut -d: -f1)

if [ -z "$UPCOMING_LINE" ]; then
    echo "❌ Error: Could not find Upcoming section"
    exit 1
fi

# Insert new reminders RIGHT AFTER the "Upcoming" line (at the TOP of the list)
# This maintains reverse chronological order with newest at top
INSERT_FUTURE_LINE=$((UPCOMING_LINE + 1))

# Insert new reminders at top of list
{
    head -n $UPCOMING_LINE "$CLIENT_DASHBOARD"
    echo "$FUTURE_REMINDERS"
    tail -n +$INSERT_FUTURE_LINE "$CLIENT_DASHBOARD"
} > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

echo "✅ Added reminders to Future Sessions"
echo ""
echo "📝 Updating month sections..."

# Find the last session template with placeholders in month sections
LAST_TEMPLATE_LINE=$(grep -n "^\#### 📆 Session.*$LAST_DATE" "$CLIENT_DASHBOARD" | tail -1 | cut -d: -f1)

if [ -z "$LAST_TEMPLATE_LINE" ]; then
    echo "❌ Error: Could not find last template session"
    exit 1
fi

# Find the next "[[#Bronwyn Dashboard|↑ Top]]" after that
TOP_LINK_LINE=$(tail -n +$((LAST_TEMPLATE_LINE + 1)) "$CLIENT_DASHBOARD" | grep -n "\[\[#Bronwyn Dashboard|↑ Top\]\]" | head -1 | cut -d: -f1)
INSERT_TEMPLATE_LINE=$((LAST_TEMPLATE_LINE + TOP_LINK_LINE))

# Insert new templates before Top link
{
    head -n $((INSERT_TEMPLATE_LINE - 1)) "$CLIENT_DASHBOARD"
    echo "$MONTH_TEMPLATES"
    tail -n +$INSERT_TEMPLATE_LINE "$CLIENT_DASHBOARD"
} > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

echo "✅ Added templates to month sections"
echo ""
echo "🎉 Successfully added $NUM_SESSIONS future sessions!"
echo ""
echo "Added sessions:"
CURRENT_DATE="$LAST_DATE_ISO"
for i in $(seq 1 $NUM_SESSIONS); do
    NEXT_DATE_ISO=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%Y-%m-%d" 2>/dev/null)
    NEXT_DATE_DISPLAY=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%A %d/%m/%Y" 2>/dev/null)
    echo "  - $NEXT_DATE_DISPLAY"
    CURRENT_DATE="$NEXT_DATE_ISO"
done
echo ""
