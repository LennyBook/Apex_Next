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

# Open in Terminal for interactive input
osascript -e "tell application \"Terminal\"
    activate
    do script \"cd '$USER_PROJECTS/Consulting/Scripts' && echo '' && echo '=== 💰 INVOICE GENERATOR WITH LINE ITEMS ===' && echo '' && python3 generate_invoice_with_line_items.py\"
end tell"
