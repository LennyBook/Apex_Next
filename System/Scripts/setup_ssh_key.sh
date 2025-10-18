#!/bin/bash
# Setup SSH key for password-less login from MacBook to Mac Mini

MACMINI_IP="192.168.68.64"

echo "🔐 Setting up SSH key for password-less login"
echo "=============================================="
echo ""
echo "This will allow you to run apex commands without entering a password."
echo ""

# Check if SSH key already exists
if [ -f "$HOME/.ssh/id_ed25519" ]; then
    echo "✅ SSH key already exists: ~/.ssh/id_ed25519"
    echo ""
else
    echo "📝 Generating new SSH key..."
    ssh-keygen -t ed25519 -C "macbook-to-macmini" -f "$HOME/.ssh/id_ed25519" -N ""
    echo "✅ SSH key generated"
    echo ""
fi

# Copy key to Mac Mini
echo "📤 Copying SSH key to Mac Mini..."
echo "You will be asked for your Mac Mini password ONE LAST TIME."
echo ""

ssh-copy-id -i "$HOME/.ssh/id_ed25519.pub" len@$MACMINI_IP

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ SSH key copied successfully!"
    echo ""
    
    # Test connection
    echo "🧪 Testing password-less connection..."
    if ssh -o BatchMode=yes len@$MACMINI_IP "echo 'Connection successful!'" 2>/dev/null; then
        echo "✅ Password-less SSH is working!"
        echo ""
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        echo "✅ SETUP COMPLETE!"
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        echo "You can now run apex commands without entering a password:"
        echo ""
        echo "  apex-sync      - Sync to Apple Calendar"
        echo "  apex-sessions  - Add future sessions"
        echo "  apex-invoice   - Generate invoice"
        echo "  apex-move      - Move completed tasks"
        echo "  macmini        - SSH into Mac Mini"
        echo ""
        echo "Try it: apex-sync"
        echo ""
    else
        echo "⚠️  Password-less SSH test failed"
        echo "You may still need to enter password"
    fi
else
    echo ""
    echo "❌ Failed to copy SSH key"
    echo "Please check:"
    echo "  - Mac Mini IP is correct: $MACMINI_IP"
    echo "  - Remote Login is enabled on Mac Mini"
    echo "  - You entered the correct password"
fi
