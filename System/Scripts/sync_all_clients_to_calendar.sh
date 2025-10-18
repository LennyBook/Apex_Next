#!/bin/bash
# Sync all client tasks to Apple Calendar

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SYNC_SCRIPT="$SCRIPT_DIR/sync_to_apple_calendar.sh"
CLIENTS_DIR="/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients"

echo "🔄 Syncing all client tasks to Apple Calendar..."
echo ""

# Find all client dashboard files
find "$CLIENTS_DIR" -maxdepth 2 -name "*_*.md" -type f | while read -r client_file; do
    CLIENT_NAME=$(basename "$client_file" .md)
    echo "📋 Processing: $CLIENT_NAME"
    "$SYNC_SCRIPT" "$client_file"
    echo ""
done

echo "✅ All clients synced!"
echo ""
echo "📱 Open Apple Calendar to see events in 'Obsidian Clients' calendar"
