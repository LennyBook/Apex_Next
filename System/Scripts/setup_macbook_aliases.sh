#!/bin/bash
# Setup Terminal aliases on MacBook for remote script execution

MACMINI_IP="192.168.68.64"
ZSHRC="$HOME/.zshrc"

echo "🔧 Setting up MacBook Terminal aliases for Mac Mini scripts"
echo ""

# Check if SSH works
echo "Testing SSH connection to Mac Mini..."
if ssh -o ConnectTimeout=5 len@$MACMINI_IP "echo 'Connection successful!'" 2>/dev/null; then
    echo "✅ SSH connection works!"
else
    echo "❌ SSH connection failed!"
    echo ""
    echo "Please set up SSH key first:"
    echo "  ssh-keygen -t ed25519 -C 'macbook-to-macmini'"
    echo "  ssh-copy-id len@$MACMINI_IP"
    echo ""
    exit 1
fi

echo ""
echo "Adding aliases to ~/.zshrc..."

# Backup .zshrc
cp "$ZSHRC" "${ZSHRC}.backup-$(date +%Y%m%d)"

# Check if aliases already exist
if grep -q "# Apex Consulting Scripts" "$ZSHRC" 2>/dev/null; then
    echo "⚠️  Aliases already exist in .zshrc"
    echo "Skipping..."
else
    # Add aliases
    cat >> "$ZSHRC" << 'EOF'

# ============================================================================
# Apex Consulting Scripts - Remote Execution on Mac Mini
# ============================================================================

# Mac Mini IP
export MACMINI_IP="192.168.68.64"

# SSH to Mac Mini
alias macmini="ssh len@$MACMINI_IP"

# Consulting script aliases (run on Mac Mini)
alias apex-sync="ssh len@$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/sync_all_clients_to_calendar.sh'"
alias apex-sessions="ssh len@$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/add_future_sessions_bronwyn.sh'"
alias apex-invoice="ssh len@$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh'"
alias apex-move="ssh len@$MACMINI_IP '/Users/len/Apex_Next/System/Scripts/prompts/move_completed_tasks_bronwyn.sh'"

# Quick help
alias apex-help="echo '
Apex Consulting Commands:
  macmini        - SSH into Mac Mini
  apex-sync      - Sync all clients to Apple Calendar
  apex-sessions  - Add 3 more future sessions (Bronwyn)
  apex-invoice   - Generate invoice (Bronwyn)
  apex-move      - Move completed tasks (Bronwyn)
  apex-help      - Show this help
'"

EOF
    echo "✅ Aliases added to .zshrc"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ SETUP COMPLETE!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 Available Commands:"
echo ""
echo "  macmini        - SSH into Mac Mini"
echo "  apex-sync      - Sync all clients to Apple Calendar"
echo "  apex-sessions  - Add 3 more future sessions"
echo "  apex-invoice   - Generate invoice"
echo "  apex-move      - Move completed tasks"
echo "  apex-help      - Show help"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🔄 To activate aliases in current terminal:"
echo "   source ~/.zshrc"
echo ""
echo "📝 Backup created: ~/.zshrc.backup-$(date +%Y%m%d)"
echo ""
