#!/bin/bash

# Extract Windsurf Chat - Manual Copy-Paste Method
# Since chat data location is unclear, this provides a simple way to save chats

echo "📋 Windsurf Chat Extractor"
echo ""
echo "INSTRUCTIONS:"
echo "1. In Windsurf, open the chat you want to save"
echo "2. Scroll to the top (load all history)"
echo "3. Select all chat content (Cmd+A in chat panel)"
echo "4. Copy (Cmd+C)"
echo "5. Run this script and paste when prompted"
echo ""
echo "This will save your chat to: System/Archive/raw_chats/windsurf/"
echo ""

# Create directory if it doesn't exist
mkdir -p "$(dirname "$0")/raw_chats/windsurf"

# Get chat name
read -p "Enter a name for this chat (e.g., 'apex_intelligence_system'): " CHAT_NAME

# Generate filename with timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
FILENAME="${CHAT_NAME}_${TIMESTAMP}.txt"
FILEPATH="$(dirname "$0")/raw_chats/windsurf/${FILENAME}"

echo ""
echo "Paste your chat content below."
echo "Press Ctrl+D when done (or Cmd+D on Mac)"
echo "---"
echo ""

# Read multiline input
cat > "$FILEPATH"

echo ""
echo "✅ Chat saved to: $FILEPATH"
echo ""

# Show stats
LINE_COUNT=$(wc -l < "$FILEPATH")
WORD_COUNT=$(wc -w < "$FILEPATH")
CHAR_COUNT=$(wc -c < "$FILEPATH")

echo "📊 Stats:"
echo "  Lines: $LINE_COUNT"
echo "  Words: $WORD_COUNT"
echo "  Characters: $CHAR_COUNT"
echo ""
echo "💡 Next steps:"
echo "  1. Review the saved file"
echo "  2. Run parser when ready: python3 System/Archive/parsers/chat_parser.py"
echo "  3. Or save more chats first"
echo ""
