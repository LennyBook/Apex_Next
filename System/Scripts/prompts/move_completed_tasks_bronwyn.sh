#!/bin/bash

# Move completed tasks from Ongoing Tasks to most recent session
# For Bronwyn Fitzpatrick

cd /Users/len/Apex_Next

echo ""
echo "=== 📋 MOVING COMPLETED TASKS TO SESSION ==="
echo ""

# Run the task mover script with output visible
python3 Projects/Consulting/Scripts/move_completed_tasks.py \
    "Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick_Task_Dashboard.md" 2>&1

# Show the output
echo "Script completed"

echo ""
