#!/bin/bash
# Fix corrupted reminder dates in Bronwyn's dashboard
# Converts incorrect formats like @2003-11-20 back to correct @2025-11-03

CLIENT_DASHBOARD="/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"

echo "🔧 Fixing corrupted reminder dates..."

# Create backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup"
echo "📦 Backup created"

# Fix the specific corrupted dates we know about:
# @2003-11-20 should be @2025-11-03
# @2020-10-20 should be @2025-10-20

sed -i '' 's/@2003-11-20/@2025-11-03/g' "$CLIENT_DASHBOARD"
sed -i '' 's/@2020-10-20/@2025-10-20/g' "$CLIENT_DASHBOARD"

echo "✅ Fixed corrupted dates"
echo ""
echo "Corrected:"
echo "  @2003-11-20 → @2025-11-03"
echo "  @2020-10-20 → @2025-10-20"
