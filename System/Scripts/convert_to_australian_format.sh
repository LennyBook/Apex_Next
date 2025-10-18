#!/bin/bash
# Convert existing task entries to Australian date format
# FROM: [[#📆 Monday 03/11/2025|Bronwyn Session]] - 6:00 AM SK / 4:00 PM SYD 📅 2025-11-03 ⏰ 06:00
# TO:   Bronwyn Session - 6:00 AM (4:00 PM Sydney) Mon 03 Nov 2025 📅 2025-11-03 ⏰ 06:00 [[#📆 Monday 03 Nov 2025|→]]

CLIENT_DASHBOARD="/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"

echo "🔄 Converting to Australian date format..."

# Backup
cp "$CLIENT_DASHBOARD" "${CLIENT_DASHBOARD}.backup-format"
echo "📦 Backup created"

# Convert the three existing entries manually
# 20/10/2025 = Mon 20 Oct 2025
sed -i '' 's/\[\[#📆 Monday 20\/10\/2025|Bronwyn Session\]\] - 6:00 AM SK \/ 3:00 PM SYD 📅 2025-10-20 ⏰ 06:00/Bronwyn Session - 6:00 AM (3:00 PM Sydney) Mon 20 Oct 2025 📅 2025-10-20 ⏰ 06:00 [[#📆 Monday 20 Oct 2025|→]]/' "$CLIENT_DASHBOARD"

# 27/10/2025 = Mon 27 Oct 2025
sed -i '' 's/\[\[#📆 Monday 27\/10\/2025|Bronwyn Session\]\] - 6:00 AM SK \/ 4:00 PM SYD 📅 2025-10-27 ⏰ 06:00/Bronwyn Session - 6:00 AM (4:00 PM Sydney) Mon 27 Oct 2025 📅 2025-10-27 ⏰ 06:00 [[#📆 Monday 27 Oct 2025|→]]/' "$CLIENT_DASHBOARD"

# 03/11/2025 = Mon 03 Nov 2025
sed -i '' 's/\[\[#📆 Monday 03\/11\/2025|Bronwyn Session\]\] - 6:00 AM SK \/ 4:00 PM SYD 📅 2025-11-03 ⏰ 06:00/Bronwyn Session - 6:00 AM (4:00 PM Sydney) Mon 03 Nov 2025 📅 2025-11-03 ⏰ 06:00 [[#📆 Monday 03 Nov 2025|→]]/' "$CLIENT_DASHBOARD"

# DST reminder
sed -i '' 's/⏰ On 26\/10\/2025 Slovakia clocks go back 1 hour - Bronwyn'\''s time shifts to 4:00 PM SYD (you stay 6:00 AM SK) 📅 2025-10-25 ⏰ 18:00/DST Change - Slovakia clocks back 1 hour (Bronwyn shifts to 4:00 PM Sydney) Fri 25 Oct 2025 📅 2025-10-25 ⏰ 18:00/' "$CLIENT_DASHBOARD"

# Update section headers
sed -i '' 's/#### 📆 Monday 20\/10\/2025/#### 📆 Monday 20 Oct 2025/' "$CLIENT_DASHBOARD"
sed -i '' 's/#### 📆 Monday 27\/10\/2025/#### 📆 Monday 27 Oct 2025/' "$CLIENT_DASHBOARD"
sed -i '' 's/#### 📆 Monday 03\/11\/2025/#### 📆 Monday 03 Nov 2025/' "$CLIENT_DASHBOARD"

echo "✅ Conversion complete!"
echo ""
echo "New format:"
echo "  - Bronwyn Session - 6:00 AM (3:00 PM Sydney) Mon 20 Oct 2025"
echo "  - Date format: Day Month Year (Australian)"
echo "  - Sydney time in parentheses (subtle)"
