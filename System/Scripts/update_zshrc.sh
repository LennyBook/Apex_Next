#!/bin/bash
# =============================================
# Update .zshrc from Master
# =============================================
# This script safely updates ~/.zshrc from the master file
# with automatic backup

set -e  # Exit on error

MASTER_FILE="/Users/len/Apex_Next/System/Config/shell/zshrc_master.sh"
TARGET_FILE="$HOME/.zshrc"
BACKUP_DIR="/Users/len/Apex_Next/System/Config/shell/backups"
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
BACKUP_FILE="$BACKUP_DIR/zshrc_backup_$TIMESTAMP"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo ""
echo "=== ZSH Configuration Update ==="
echo ""

# Check if master file exists
if [ ! -f "$MASTER_FILE" ]; then
    echo -e "${RED}❌ Master file not found: $MASTER_FILE${NC}"
    exit 1
fi

# Create backup directory if it doesn't exist
mkdir -p "$BACKUP_DIR"

# Backup current .zshrc if it exists
if [ -f "$TARGET_FILE" ]; then
    echo -e "${YELLOW}📋 Backing up current .zshrc...${NC}"
    cp "$TARGET_FILE" "$BACKUP_FILE"
    echo -e "${GREEN}✅ Backup created: $BACKUP_FILE${NC}"
    echo ""
    
    # Show diff
    echo -e "${YELLOW}📊 Changes to be applied:${NC}"
    if diff -u "$TARGET_FILE" "$MASTER_FILE" > /dev/null 2>&1; then
        echo "   No changes - files are identical"
    else
        diff -u "$TARGET_FILE" "$MASTER_FILE" | head -30 || true
        echo ""
        echo "   (showing first 30 lines of diff)"
    fi
    echo ""
else
    echo -e "${YELLOW}⚠️  No existing .zshrc found - creating new one${NC}"
    echo ""
fi

# Ask for confirmation
read -p "Apply update? (y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Copy master to target
    cp "$MASTER_FILE" "$TARGET_FILE"
    echo -e "${GREEN}✅ Updated .zshrc from master${NC}"
    echo ""
    echo "To apply changes, run:"
    echo "   source ~/.zshrc"
    echo ""
    echo "To restore backup if needed:"
    echo "   cp $BACKUP_FILE ~/.zshrc"
    echo "   source ~/.zshrc"
    echo ""
else
    echo -e "${YELLOW}❌ Update cancelled${NC}"
    echo ""
    if [ -f "$BACKUP_FILE" ]; then
        rm "$BACKUP_FILE"
        echo "Backup removed."
    fi
fi

echo "=== Done ==="
echo ""
