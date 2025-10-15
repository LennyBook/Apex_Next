#!/bin/bash

# Move completed tasks from Ongoing Tasks to most recent session
# For Bronwyn Fitzpatrick

cd /Users/len/Apex_Next

echo ""
echo "=== 📋 MOVING COMPLETED TASKS TO SESSION ==="
echo ""

# Run the task mover script
python3 Projects/Consulting/Scripts/move_completed_tasks.py \
    "Projects/Consulting/Clients/Bronwyn_Fitzpatrick/📋 Bronwyn_Client_File.md"

echo ""
