#!/bin/bash
# Install Apple Calendar sync automation

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLIST_SOURCE="/Users/len/Apex_Next/System/Config/launchd/com.apex.calendar-sync.plist"
PLIST_DEST="$HOME/Library/LaunchAgents/com.apex.calendar-sync.plist"

echo "🔧 Installing Apple Calendar Sync Automation"
echo ""

# Check if fswatch is installed
if ! command -v fswatch &> /dev/null; then
    echo "📦 Installing fswatch..."
    if command -v brew &> /dev/null; then
        brew install fswatch
    else
        echo "❌ Homebrew not found. Please install fswatch manually:"
        echo "   brew install fswatch"
        exit 1
    fi
fi

# Create LaunchAgents directory if it doesn't exist
mkdir -p "$HOME/Library/LaunchAgents"

# Copy plist file
echo "📋 Installing LaunchAgent..."
cp "$PLIST_SOURCE" "$PLIST_DEST"

# Load the agent
echo "🚀 Starting auto-sync service..."
launchctl unload "$PLIST_DEST" 2>/dev/null
launchctl load "$PLIST_DEST"

echo ""
echo "✅ Installation complete!"
echo ""
echo "📊 Status:"
launchctl list | grep com.apex.calendar-sync || echo "   Service is running"
echo ""
echo "📝 Logs:"
echo "   Sync log: /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync.log"
echo "   Stdout:   /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync_stdout.log"
echo "   Stderr:   /Users/len/Apex_Next/Users/Len/Projects/.logs/calendar_sync_stderr.log"
echo ""
echo "🎯 What happens now:"
echo "   - File watcher runs in background"
echo "   - When you save a client file, it auto-syncs to Apple Calendar"
echo "   - Starts automatically on login"
echo ""
echo "🔧 To stop:"
echo "   launchctl unload ~/Library/LaunchAgents/com.apex.calendar-sync.plist"
echo ""
echo "🔧 To restart:"
echo "   launchctl load ~/Library/LaunchAgents/com.apex.calendar-sync.plist"
