#!/bin/bash

# Add Future Sessions - Comprehensive automation
# Adds sessions to BOTH Future Sessions section AND month sections
# Handles DST, reverse chronological order, and reminders

set -e

# Determine script location and Apex root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

# Standard paths
USERS_DIR="$APEX_ROOT/Users"
CURRENT_USER="${APEX_USER:-Len}"
USER_WORKSPACE="$USERS_DIR/$CURRENT_USER"
USER_PROJECTS="$USER_WORKSPACE/Projects"

# Script-specific paths
CLIENT_DASHBOARD="$USER_PROJECTS/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
NUM_SESSIONS=3
TIMEZONE_CALCULATOR="$APEX_ROOT/System/Scripts/utils/timezone_calculator.py"

# Timezone configuration (read from dashboard in future)
YOUR_TIMEZONE="Europe/Bratislava"
CLIENT_TIMEZONE="Australia/Sydney"
YOUR_DEFAULT_TIME="06:00"

echo "📅 Adding $NUM_SESSIONS future sessions..."
echo ""

# Create backup in .backups folder with timestamp
BACKUP_DIR="$USER_PROJECTS/.backups"
mkdir -p "$BACKUP_DIR"
TIMESTAMP=$(date "+%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/Bronwyn_Fitzpatrick_${TIMESTAMP}.md"
cp "$CLIENT_DASHBOARD" "$BACKUP_FILE"
echo "📦 Backup created: $(basename "$BACKUP_FILE")"

# Clean up old backups (keep last 7 days)
find "$BACKUP_DIR" -name "Bronwyn_Fitzpatrick_*.md" -mtime +7 -delete
echo "🧹 Cleaned up backups older than 7 days"

# Find the last (newest) future session in the "Upcoming" list (which is in reverse chronological order)
# Format: - [ ] [[#📆 Monday 03 Nov 2025|Bronwyn Session 03-11-2025]] ⏰ 06:00 (16:00 SYD) [[#📆 Monday 03 Nov 2025|→]]
# So we use head -1 to get the first (newest) entry
LAST_FUTURE=$(grep -E "^\- \[ \] \[\[#.*\|Bronwyn Session [0-9]{2}-[0-9]{2}-[0-9]{4}\]\]" "$CLIENT_DASHBOARD" | head -1)

if [ -z "$LAST_FUTURE" ]; then
    echo "⚠️  No existing future sessions found"
    echo "📅 Starting from next Monday..."
    
    # Calculate next Monday from today
    TODAY=$(date "+%Y-%m-%d")
    DAY_OF_WEEK=$(date -j -f "%Y-%m-%d" "$TODAY" "+%u" 2>/dev/null)
    
    # If today is Monday (1), next Monday is in 7 days
    # Otherwise, calculate days until next Monday
    if [ "$DAY_OF_WEEK" -eq 1 ]; then
        DAYS_TO_MONDAY=7
    else
        DAYS_TO_MONDAY=$((8 - DAY_OF_WEEK))
    fi
    
    LAST_DATE_ISO=$(date -j -v+${DAYS_TO_MONDAY}d -f "%Y-%m-%d" "$TODAY" "+%Y-%m-%d" 2>/dev/null)
    # Subtract 7 days because the loop will add 7 days for the first session
    LAST_DATE_ISO=$(date -j -v-7d -f "%Y-%m-%d" "$LAST_DATE_ISO" "+%Y-%m-%d" 2>/dev/null)
else
    # Extract date from last future session (DD-MM-YYYY format)
    LAST_DATE_DISPLAY=$(echo "$LAST_FUTURE" | grep -oE '[0-9]{2}-[0-9]{2}-[0-9]{4}' | head -1)
    echo "Last future session: $LAST_DATE_DISPLAY"
    
    # Convert DD-MM-YYYY to YYYY-MM-DD
    DAY=$(echo "$LAST_DATE_DISPLAY" | cut -d- -f1)
    MONTH=$(echo "$LAST_DATE_DISPLAY" | cut -d- -f2)
    YEAR=$(echo "$LAST_DATE_DISPLAY" | cut -d- -f3)
    LAST_DATE_ISO="$YEAR-$MONTH-$DAY"
fi

# Generate new sessions
FUTURE_REMINDERS=""
MONTH_TEMPLATES=""
CURRENT_DATE="$LAST_DATE_ISO"

for i in $(seq 1 $NUM_SESSIONS); do
    # Calculate next Monday (add 7 days)
    NEXT_DATE_ISO=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%Y-%m-%d" 2>/dev/null)
    NEXT_DATE=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%d/%m/%Y" 2>/dev/null)
    # Australian format: DD-MM-YYYY
    NEXT_DATE_DISPLAY=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%d-%m-%Y" 2>/dev/null)
    # For section headers: Monday 20 Oct 2025
    NEXT_DATE_FULL=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%A %d %b %Y" 2>/dev/null)
    NEXT_MONTH=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%B %Y" 2>/dev/null)
    
    # Calculate client time using timezone calculator (automatic DST handling)
    # Output format: "   Target: 2025-11-10 16:00 AEDT"
    CLIENT_TIME=$(python3 "$TIMEZONE_CALCULATOR" "$NEXT_DATE_ISO" "$YOUR_DEFAULT_TIME" "$YOUR_TIMEZONE" "$CLIENT_TIMEZONE" 2>/dev/null | grep "Target:" | awk '{print $3}')
    
    if [ -z "$CLIENT_TIME" ]; then
        echo "⚠️  Warning: Could not calculate timezone for $NEXT_DATE_ISO, using fallback"
        CLIENT_TIME="16:00"
    fi
    
    echo "Adding: $NEXT_DATE_DISPLAY $YOUR_DEFAULT_TIME ($CLIENT_TIME SYD)"
    
    # Build Future Sessions reminder (these go in REVERSE order, so prepend)
    # Format: Bronwyn Session DD-MM-YYYY (Australian/British format)
    # No ISO date needed - Apple Calendar sync extracts date from description
    REMINDER="- [ ] [[#📆 $NEXT_DATE_FULL|Bronwyn Session $NEXT_DATE_DISPLAY]] ⏰ $YOUR_DEFAULT_TIME ($CLIENT_TIME SYD) [[#📆 $NEXT_DATE_FULL|→]] <a href=\"obsidian://shell-commands?vault=Apex_Next&execute=fmrd5w5068\" title=\"Generate invoice\"><big>💰</big></a>"
    
    if [ -z "$FUTURE_REMINDERS" ]; then
        FUTURE_REMINDERS="$REMINDER"
    else
        FUTURE_REMINDERS="$REMINDER
$FUTURE_REMINDERS"
    fi
    
    # Build month section template with default tasks
    TEMPLATE="
---
#### 📆 $NEXT_DATE_FULL
**Actions:** <a href=\"obsidian://shell-commands?vault=Apex_Next&execute=fmrd5w5068\" title=\"Generate invoice from unbilled sessions\"><big>💰 Generate Invoice</big></a> **·** <a href=\"obsidian://shell-commands?vault=Apex_Next&execute=PLACEHOLDER\" title=\"Move uncompleted tasks and mark session complete\"><big>✅ Complete Session</big></a>

**Session Status:** Open

**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid

**Reminders:**
- Aim to do a Yoga Session During today's Session
- Attend to **Bronwyns Tasks Lists 2025**
- Check [[#📋 Ongoing Tasks|Ongoing Tasks]] Section for WIP

**Together:** [<small><span style=\"color: #9370DB; font-weight: bold;\">START</span></small>] to [<small><span style=\"color: #9370DB; font-weight: bold;\">END</span></small>]
**Standalone:** [<small><span style=\"color: #9370DB; font-weight: bold;\">START</span></small>] to [<small><span style=\"color: #9370DB; font-weight: bold;\">END</span></small>]

**Invoice Line Items:**
- $NEXT_DATE: End-user Support. Training. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)
- $NEXT_DATE: Remote Support. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)

**Tasks:**
- [ ] xxx
- [ ] xxx
- [ ] xxx

**Notes:**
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

# Now add each session template to the appropriate month section
# Sessions need to be added in REVERSE chronological order (newest at top of each month)
CURRENT_DATE="$LAST_DATE_ISO"

for i in $(seq 1 $NUM_SESSIONS); do
    # Calculate next Monday
    NEXT_DATE_ISO=$(date -j -v+7d -f "%Y-%m-%d" "$CURRENT_DATE" "+%Y-%m-%d" 2>/dev/null)
    NEXT_DATE=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%d/%m/%Y" 2>/dev/null)
    # Australian format: DD-MM-YYYY
    NEXT_DATE_DISPLAY=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%d-%m-%Y" 2>/dev/null)
    # Full format for headers: Monday 20 Oct 2025
    NEXT_DATE_FULL=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%A %d %b %Y" 2>/dev/null)
    NEXT_MONTH=$(date -j -f "%Y-%m-%d" "$NEXT_DATE_ISO" "+%B %Y" 2>/dev/null)
    
    echo "Adding template for: $NEXT_DATE_FULL in $NEXT_MONTH section"
    
    # Build session template for this specific session
    # Use full format for headers: Monday 20 Oct 2025
    SESSION_TEMPLATE="#### 📆 $NEXT_DATE_FULL
**Actions:** <a href=\"obsidian://shell-commands?vault=Apex_Next&execute=fmrd5w5068\" title=\"Generate invoice from unbilled sessions\"><big>💰 Generate Invoice</big></a> **·** <a href=\"obsidian://shell-commands?vault=Apex_Next&execute=PLACEHOLDER\" title=\"Move uncompleted tasks and mark session complete\"><big>✅ Complete Session</big></a>

**Session Status:** Open

**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid

**Reminders:**
- Aim to do a Yoga Session During today's Session
- Attend to **Bronwyns Tasks Lists 2025**
- Check [[#📋 Ongoing Tasks|Ongoing Tasks]] Section for WIP

**Together:** [<small><span style=\"color: #9370DB; font-weight: bold;\">START</span></small>] to [<small><span style=\"color: #9370DB; font-weight: bold;\">END</span></small>]
**Standalone:** [<small><span style=\"color: #9370DB; font-weight: bold;\">START</span></small>] to [<small><span style=\"color: #9370DB; font-weight: bold;\">END</span></small>]

**Invoice Line Items:**
- $NEXT_DATE: End-user Support. Training. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)
- $NEXT_DATE: Remote Support. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)

**Tasks:**
- [ ] xxx
- [ ] xxx
- [ ] xxx

**Notes:**

---"
    
    # Find the month section heading
    MONTH_SECTION_LINE=$(grep -n "^## 📅 $NEXT_MONTH" "$CLIENT_DASHBOARD" | cut -d: -f1)
    
    if [ -z "$MONTH_SECTION_LINE" ]; then
        echo "  📝 Creating new month section: $NEXT_MONTH"
        
        # Find where to insert the new month section
        # New months should be inserted AFTER Ongoing Tasks (newest month first)
        ONGOING_TASKS_LINE=$(grep -n "^## 📋 Ongoing Tasks" "$CLIENT_DASHBOARD" | cut -d: -f1)
        
        if [ -z "$ONGOING_TASKS_LINE" ]; then
            echo "  ❌ Error: Could not find Ongoing Tasks section"
            continue
        fi
        
        # Find the Top link after Ongoing Tasks section
        ONGOING_TOP_LINE=$(tail -n +$ONGOING_TASKS_LINE "$CLIENT_DASHBOARD" | grep -n "\[\[#Bronwyn Dashboard|↑ Top\]\]" | head -1 | cut -d: -f1)
        # Insert AFTER the Top link and its blank line (so +2 instead of +1)
        INSERT_MONTH_LINE=$((ONGOING_TASKS_LINE + ONGOING_TOP_LINE + 2))
        
        # Create new month section with the first session
        NEW_MONTH_SECTION="
---
## 📅 $NEXT_MONTH

$SESSION_TEMPLATE
[[#Bronwyn Dashboard|↑ Top]]
"
        
        # Insert new month section
        {
            head -n $((INSERT_MONTH_LINE - 1)) "$CLIENT_DASHBOARD"
            echo "$NEW_MONTH_SECTION"
            tail -n +$INSERT_MONTH_LINE "$CLIENT_DASHBOARD"
        } > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"
        
        echo "  ✅ Created $NEXT_MONTH section with session"
    else
        # Find the first session in this month section (line after the month heading and blank line)
        # Insert our new session RIGHT AFTER the month heading
        INSERT_LINE=$((MONTH_SECTION_LINE + 2))
        
        # Insert the template
        {
            head -n $((INSERT_LINE - 1)) "$CLIENT_DASHBOARD"
            echo "$SESSION_TEMPLATE"
            tail -n +$INSERT_LINE "$CLIENT_DASHBOARD"
        } > "${CLIENT_DASHBOARD}.tmp" && mv "${CLIENT_DASHBOARD}.tmp" "$CLIENT_DASHBOARD"
        
        echo "  ✅ Added to $NEXT_MONTH section"
    fi
    
    CURRENT_DATE="$NEXT_DATE_ISO"
done

echo ""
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
