#!/bin/bash

# Generate invoice for Bronwyn Fitzpatrick
# Standalone script - no AI required

set -e

# Determine script location and Apex root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APEX_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

# Standard paths
USERS_DIR="$APEX_ROOT/Users"
CURRENT_USER="${APEX_USER:-Len}"
USER_WORKSPACE="$USERS_DIR/$CURRENT_USER"
USER_PROJECTS="$USER_WORKSPACE/Projects"

echo ""
echo "=== 💰 GENERATING INVOICE FOR BRONWYN ==="
echo ""

# Run the standalone invoice generator
python3 "$USER_PROJECTS/Consulting/Scripts/generate_invoice_auto.py" \
    "$USER_PROJECTS/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick_Task_Dashboard.md"

echo ""
