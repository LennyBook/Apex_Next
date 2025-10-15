#!/bin/bash

# Generate invoice for Bronwyn Fitzpatrick
# Standalone script - no AI required

cd /Users/len/Apex_Next

echo ""
echo "=== 💰 GENERATING INVOICE FOR BRONWYN ==="
echo ""

# Run the standalone invoice generator
python3 Projects/Consulting/Scripts/generate_invoice_auto.py \
    "Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick_Task_Dashboard.md"

echo ""
