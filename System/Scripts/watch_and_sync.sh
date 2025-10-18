#!/bin/bash
# Watch client files and auto-sync to Apple Calendar on save
# Lightweight - only syncs when files actually change

CLIENTS_DIR="/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients"
SYNC_SCRIPT="/Users/len/Apex_Next/System/Scripts/sync_to_apple_calendar.sh"
LOG_FILE="/Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync.log"

# Create log directory
mkdir -p "$(dirname "$LOG_FILE")"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "🔄 Starting file watcher for Apple Calendar sync..."
log "📁 Watching: $CLIENTS_DIR"

# Use fswatch (install via: brew install fswatch)
if ! command -v fswatch &> /dev/null; then
    log "❌ fswatch not installed. Install with: brew install fswatch"
    exit 1
fi

# Watch for changes to client dashboard files
fswatch -0 -e ".*" -i ".*_.*\.md$" "$CLIENTS_DIR" | while read -d "" file; do
    # Only sync if file was modified (not just accessed)
    if [ -f "$file" ]; then
        CLIENT_NAME=$(basename "$file" .md)
        log "📝 File changed: $CLIENT_NAME"
        log "🔄 Syncing to Apple Calendar..."
        
        # Run sync in background to avoid blocking
        "$SYNC_SCRIPT" "$file" >> "$LOG_FILE" 2>&1 &
        
        log "✅ Sync triggered for $CLIENT_NAME"
    fi
done
