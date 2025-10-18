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
# Format: - [ ] Bronwyn Session 20-10-2025 📅 2025-10-20 ⏰ 06:00 (15:00 SYD)
grep -E "^- \[ \].*📅.*⏰" "$CLIENT_FILE" | while read -r line; do
    # Extract components
    DESCRIPTION=$(echo "$line" | sed 's/^- \[ \] //' | sed 's/ 📅.*//')
    DATE=$(echo "$line" | grep -oE '📅 [0-9]{4}-[0-9]{2}-[0-9]{2}' | sed 's/📅 //')
    TIME=$(echo "$line" | grep -oE '⏰ [0-9]{2}:[0-9]{2}' | sed 's/⏰ //')
    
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
            make new event with properties {summary:"$DESCRIPTION", start date:date "$APPLE_DATE", end date:date "$APPLE_DATE" + 1 * hours}
        end tell
    end if
end tell
EOF
    
done

echo ""
echo "✅ Sync complete!"
echo ""
echo "📱 Check Apple Calendar → '$CALENDAR_NAME' calendar"
