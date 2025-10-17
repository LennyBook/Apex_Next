#!/bin/bash

# Add Future Sessions - Create placeholder sessions for upcoming Mondays
# Usage: Called from Obsidian dashboard button

set -e

VAULT_PATH="/Users/len/Apex_Next/Projects"
CLIENT_DASHBOARD="$VAULT_PATH/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
NUM_SESSIONS=3  # Number of sessions to add

if [ ! -f "$CLIENT_DASHBOARD" ]; then
    echo "❌ Error: Could not find dashboard"
    exit 1
fi

echo "📅 Adding $NUM_SESSIONS future session placeholders..."
echo ""

# Find the last session date in the file
LAST_SESSION=$(grep -E "^#### 📆 Session.*[0-9]{2}/[0-9]{2}/[0-9]{4}" "$CLIENT_DASHBOARD" | tail -1)

if [ -z "$LAST_SESSION" ]; then
    echo "❌ Error: Could not find any existing sessions"
    exit 1
fi

# Extract the date from the last session
LAST_DATE=$(echo "$LAST_SESSION" | grep -oE '[0-9]{2}/[0-9]{2}/[0-9]{4}')
echo "Last session found: $LAST_DATE"

# Convert DD/MM/YYYY to YYYY-MM-DD for date calculations
DAY=$(echo "$LAST_DATE" | cut -d/ -f1)
MONTH=$(echo "$LAST_DATE" | cut -d/ -f2)
YEAR=$(echo "$LAST_DATE" | cut -d/ -f3)
LAST_DATE_ISO="$YEAR-$MONTH-$DAY"

# Find which month section to add to (November or October)
MONTH_NAME=$(date -j -f "%Y-%m-%d" "$LAST_DATE_ISO" "+%B %Y" 2>/dev/null || echo "Unknown")

# Create backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup"

# Generate new sessions (next 3 Mondays after last session)
NEW_SESSIONS=""
CURRENT_DATE="$LAST_DATE_ISO"

for i in $(seq 1 $NUM_SESSIONS); do
    # Add 7 days to get next Monday
    NEXT_DATE=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%d/%m/%Y" 2>/dev/null)
    NEXT_DATE_DISPLAY=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%A %d/%m/%Y" 2>/dev/null)
    NEXT_MONTH=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%B %Y" 2>/dev/null)
    
    echo "Adding: $NEXT_DATE_DISPLAY"
    
    # Build session template
    SESSION_TEMPLATE="
---
#### 📆 Session $NEXT_DATE_DISPLAY
**Time:** [START] to [END]  
**Remote:** [HOURS]  
**Invoice:** Not Created

**Completed:**
- [ ] TBA
"
    
    NEW_SESSIONS="${NEW_SESSIONS}${SESSION_TEMPLATE}"
    
    # Update current date for next iteration
    CURRENT_DATE=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%Y-%m-%d" 2>/dev/null)
done

# Find the insertion point (after the last session in the appropriate month section)
# We'll insert before the "[[#Bronwyn Dashboard|↑ Top]]" that comes after the last session

# Find line number of last session
LAST_SESSION_LINE=$(grep -n "^#### 📆 Session.*$LAST_DATE" "$CLIENT_DASHBOARD" | tail -1 | cut -d: -f1)

# Find the next "[[#Bronwyn Dashboard|↑ Top]]" after that line
TOP_LINK_LINE=$(awk -v start="$LAST_SESSION_LINE" 'NR > start && /\[\[#Bronwyn Dashboard\|↑ Top\]\]/ {print NR; exit}' "$CLIENT_DASHBOARD")

if [ -z "$TOP_LINK_LINE" ]; then
    echo "❌ Error: Could not find insertion point"
    exit 1
fi

# Insert new sessions before the Top link
awk -v insert_line="$TOP_LINK_LINE" -v new_content="$NEW_SESSIONS" '
    NR == insert_line {
        print new_content
    }
    {print}
' "$CLIENT_DASHBOARD" > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"

echo ""
echo "✅ Added $NUM_SESSIONS new session placeholders!"
echo ""
echo "Sessions added after: $LAST_DATE"
echo ""
