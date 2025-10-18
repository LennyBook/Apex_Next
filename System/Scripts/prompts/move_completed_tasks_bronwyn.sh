#!/bin/bash

# Move completed tasks from Ongoing Tasks to most recent session
# For Bronwyn Fitzpatrick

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
echo "=== 📋 MOVING COMPLETED TASKS TO SESSION ==="
echo ""

# Run the task mover script with output visible
python3 "$USER_PROJECTS/Consulting/Scripts/move_completed_tasks.py" \
    "$USER_PROJECTS/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md" 2>&1

# Show the output
echo "Script completed"

echo ""
