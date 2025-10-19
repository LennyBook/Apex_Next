#!/bin/bash
# Sync Obsidian client tasks to Apple Calendar
# Reads tasks with 📅 dates and creates/updates calendar events

CLIENT_FILE="$1"
CALENDAR_NAME="Obsidian Clients"

if [ -z "$CLIENT_FILE" ]; then
    echo "Usage: $0 <client_dashboard_file>"
    exit 1
fi

if [ ! -f "$CLIENT_FILE" ]; then
    echo "Error: File not found: $CLIENT_FILE"
    exit 1
fi

echo "🔄 Syncing tasks to Apple Calendar..."
echo "📁 File: $(basename "$CLIENT_FILE")"
echo "📅 Calendar: $CALENDAR_NAME"
echo ""

# Extract tasks with dates
# Format: - [ ] Bronwyn Session 20-10-2025 ⏰ 06:00 (15:00 SYD)
grep -E "^- \[ \].*[0-9]{2}-[0-9]{2}-[0-9]{4}.*⏰" "$CLIENT_FILE" | while read -r line; do
    # Extract components
    DESCRIPTION=$(echo "$line" | sed 's/^- \[ \] //' | sed 's/ ⏰.*//')
    DATE_DD_MM_YYYY=$(echo "$line" | grep -oE '[0-9]{2}-[0-9]{2}-[0-9]{4}')
    TIME=$(echo "$line" | grep -oE '⏰ [0-9]{2}:[0-9]{2}' | sed 's/⏰ //')
    SYDNEY_TIME=$(echo "$line" | grep -oE '\([0-9]{2}:[0-9]{2} SYD\)' | sed 's/[()]//g')
    
    # Convert DD-MM-YYYY to ISO format for date calculations
    DAY=$(echo "$DATE_DD_MM_YYYY" | cut -d- -f1)
    MONTH=$(echo "$DATE_DD_MM_YYYY" | cut -d- -f2)
    YEAR=$(echo "$DATE_DD_MM_YYYY" | cut -d- -f3)
    DATE="$YEAR-$MONTH-$DAY"
    
    if [ -z "$DATE" ] || [ -z "$TIME" ]; then
        continue
    fi
    
    # Convert to Apple Calendar format
    # YYYY-MM-DD HH:MM → "20 October 2025 at 6:00 AM"
    APPLE_DATE=$(date -j -f "%Y-%m-%d %H:%M" "$DATE $TIME" "+%d %B %Y at %I:%M %p" 2>/dev/null)
    
    if [ -z "$APPLE_DATE" ]; then
        echo "⚠️  Skipping invalid date: $DATE $TIME"
        continue
    fi
    
    # Build notes with DST info matching manual format
    # Extract Slovakia time (HH:MM format from TIME variable)
    SLOVAKIA_TIME_12H=$(date -j -f "%H:%M" "$TIME" "+%I:%M%p" 2>/dev/null | sed 's/^0//')
    
    # Add DST information based on date
    if [[ "$DATE" < "2025-10-26" ]]; then
        # Summer period: 9-hour difference
        NOTES="${SYDNEY_TIME} Sydney Time is ${SLOVAKIA_TIME_12H} Bratislava Time during Summer."
    else
        # Winter period: 10-hour difference  
        NOTES="${SYDNEY_TIME} Sydney Time is ${SLOVAKIA_TIME_12H} Bratislava Time during Winter."
    fi
    
    # Extract tasks from session section if it exists
    # Find the session section with this date
    SESSION_SECTION=$(awk "/^#### 📆 $DATE_DD_MM_YYYY/,/^---/" "$CLIENT_FILE" 2>/dev/null)
    
    if [ -n "$SESSION_SECTION" ]; then
        # Extract tasks (lines starting with - [ ])
        SESSION_TASKS=$(echo "$SESSION_SECTION" | grep "^- \[ \]" | sed 's/^- \[ \] /• /')
        
        if [ -n "$SESSION_TASKS" ] && [ "$SESSION_TASKS" != "• TBA" ]; then
            # Add tasks to notes
            NOTES="${NOTES}\\n\\nSession Tasks:\\n${SESSION_TASKS}"
        fi
    fi
    
    echo "➕ Adding: $DESCRIPTION on $APPLE_DATE"
    
    # AppleScript to create event
    osascript <<EOF
tell application "Calendar"
    -- Create calendar if it doesn't exist
    if not (exists calendar "$CALENDAR_NAME") then
        make new calendar with properties {name:"$CALENDAR_NAME"}
    end if
    
    set theCalendar to calendar "$CALENDAR_NAME"
    
    -- Check if event already exists
    set eventExists to false
    set allEvents to every event of theCalendar whose summary is "$DESCRIPTION"
    repeat with anEvent in allEvents
        set eventDate to start date of anEvent
        if (eventDate as string) contains "$APPLE_DATE" then
            set eventExists to true
            exit repeat
        end if
    end repeat
    
    -- Create event if it doesn't exist
    if not eventExists then
        tell theCalendar
            set newEvent to make new event with properties {summary:"$DESCRIPTION", start date:date "$APPLE_DATE", end date:date "$APPLE_DATE" + 1 * hours, description:"$NOTES"}
            
            -- Add reminder: 1 day before at 9:00 AM
            tell newEvent
                make new display alarm at end with properties {trigger interval:-1440} -- 1440 minutes = 1 day
            end tell
        end tell
    end if
end tell
EOF
    
done

echo ""
echo "✅ Sync complete!"
echo ""
echo "📱 Check Apple Calendar → '$CALENDAR_NAME' calendar"
