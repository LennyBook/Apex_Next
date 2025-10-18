#!/bin/bash
# MacBook Air Setup Script
# Automated setup for Obsidian + Syncthing sync with Mac Mini

set -e  # Exit on error

echo "🚀 MacBook Air Setup for Apex System"
echo "===================================="
echo ""
echo "This script will:"
echo "  1. Install Homebrew (if needed)"
echo "  2. Install Syncthing"
echo "  3. Start Syncthing service"
echo "  4. Create Obsidian folder"
echo "  5. Open Syncthing web UI"
echo ""
read -p "Press Enter to continue or Ctrl+C to cancel..."
echo ""

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Error: This script is for macOS only"
    exit 1
fi

# Step 1: Install Homebrew
echo "📦 Step 1: Checking for Homebrew..."
if ! command -v brew &> /dev/null; then
    echo "   Homebrew not found. Installing..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    
    # Add Homebrew to PATH
    echo "   Adding Homebrew to PATH..."
    if [[ $(uname -m) == "arm64" ]]; then
        # Apple Silicon
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    else
        # Intel
        echo 'eval "$(/usr/local/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/usr/local/bin/brew shellenv)"
    fi
    echo "   ✅ Homebrew installed"
else
    echo "   ✅ Homebrew already installed"
fi

# Step 2: Install Syncthing
echo ""
echo "📦 Step 2: Installing Syncthing..."
if ! command -v syncthing &> /dev/null; then
    brew install syncthing
    echo "   ✅ Syncthing installed"
else
    echo "   ✅ Syncthing already installed"
fi

# Step 3: Start Syncthing
echo ""
echo "🚀 Step 3: Starting Syncthing service..."
brew services start syncthing
echo "   ✅ Syncthing service started"
echo "   Waiting 5 seconds for Syncthing to initialize..."
sleep 5

# Step 4: Create Obsidian folder
echo ""
echo "📁 Step 4: Creating Obsidian folder..."
OBSIDIAN_DIR="$HOME/Obsidian"
CONSULTING_DIR="$OBSIDIAN_DIR/Consulting"

mkdir -p "$CONSULTING_DIR"
echo "   ✅ Created: $CONSULTING_DIR"

# Step 5: Get Syncthing Device ID
echo ""
echo "🔑 Step 5: Getting your Syncthing Device ID..."
sleep 2  # Give Syncthing a moment to fully start

# Try to get device ID from API
DEVICE_ID=$(curl -s http://localhost:8384/rest/system/status | grep -o '"myID":"[^"]*"' | cut -d'"' -f4 2>/dev/null || echo "")

if [ -n "$DEVICE_ID" ]; then
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📋 YOUR MACBOOK DEVICE ID:"
    echo ""
    echo "   $DEVICE_ID"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "Copy this ID - you'll need it on Mac Mini!"
    echo ""
else
    echo "   ⚠️  Could not auto-detect Device ID"
    echo "   You can find it in the Syncthing web UI"
fi

# Step 6: Open Syncthing Web UI
echo ""
echo "🌐 Step 6: Opening Syncthing Web UI..."
sleep 2
open http://localhost:8384

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ SETUP COMPLETE!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 NEXT STEPS:"
echo ""
echo "1. ON THIS MACBOOK (Syncthing Web UI should be open):"
echo "   - Click 'Actions' → 'Show ID'"
echo "   - Copy your Device ID"
echo ""
echo "2. ON MAC MINI (http://localhost:8384):"
echo "   - Click 'Add Remote Device'"
echo "   - Paste MacBook's Device ID"
echo "   - Click 'Save'"
echo ""
echo "3. BACK ON THIS MACBOOK:"
echo "   - Accept the connection request from Mac Mini"
echo "   - Check 'Auto Accept'"
echo "   - Click 'Save'"
echo ""
echo "4. ON MAC MINI:"
echo "   - Click 'Add Folder'"
echo "   - Folder Path: /Users/len/Apex_Next/Users/Len/Projects/Consulting"
echo "   - Folder Label: Consulting"
echo "   - Click 'Sharing' tab"
echo "   - Check 'MacBook Air' (or your device name)"
echo "   - Click 'Save'"
echo ""
echo "5. BACK ON THIS MACBOOK:"
echo "   - Accept the folder share from Mac Mini"
echo "   - Folder Path: $CONSULTING_DIR"
echo "   - Click 'Save'"
echo "   - Wait for sync to complete"
echo ""
echo "6. OPEN IN OBSIDIAN:"
echo "   - Open Obsidian"
echo "   - Click 'Open folder as vault'"
echo "   - Navigate to: $CONSULTING_DIR"
echo "   - Click 'Open'"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📁 Obsidian folder created at:"
echo "   $CONSULTING_DIR"
echo ""
echo "🌐 Syncthing Web UI:"
echo "   http://localhost:8384"
echo ""
echo "🔧 Useful commands:"
echo "   brew services restart syncthing  # Restart Syncthing"
echo "   brew services stop syncthing     # Stop Syncthing"
echo "   open http://localhost:8384       # Open Syncthing UI"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
