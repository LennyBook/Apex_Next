#!/bin/bash

# Generate invoice for Bronwyn Fitzpatrick
# AI will parse task file and generate invoice

cd /Users/len/Apex_Next

PROMPT=$(cat << 'EOF'
/generate-invoice-bronwyn

Please generate an invoice for Bronwyn Fitzpatrick:

1. Read task file: /Users/len/Apex_Next/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Tasks_2025.md
2. Find all sessions with "Invoice Status: Not Created"
3. Calculate total hours and amount ($110 AUD/hour)
4. Run: python3 Projects/Consulting/Scripts/generate_invoice.py with extracted data
5. Update task file with invoice number, status, and date
6. Open generated HTML invoice in browser

Ready to generate invoice.
EOF
)

# Copy to clipboard
echo "$PROMPT" | pbcopy

# Display for verification
echo ""
echo "=== 💰 INVOICE PROMPT COPIED TO CLIPBOARD ==="
echo ""
echo "$PROMPT"
echo ""
echo "=== Paste into Windsurf chat ==="
echo ""
