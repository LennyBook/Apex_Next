#!/usr/bin/env python3
"""
Convert Obsidian Reminders format to Tasks plugin format.

FROM: - [ ] Task description (@YYYY-MM-DD HH:MM)
TO:   - [ ] Task description 📅 YYYY-MM-DD ⏰ HH:MM

Tasks plugin format:
- 📅 YYYY-MM-DD = due date (shows on calendar)
- ⏰ HH:MM = time
- ⏳ YYYY-MM-DD = scheduled date
- ✅ YYYY-MM-DD = completion date
"""

import re
from pathlib import Path
from datetime import datetime

def convert_reminder_to_task(line):
    """Convert a reminder format to Tasks plugin format."""
    
    # Pattern: (@YYYY-MM-DD HH:MM) or (@DD/MM/YYYY HH:MM)
    pattern1 = r'\(@(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2})\)'
    pattern2 = r'\(@(\d{2}/\d{2}/\d{4})\s+(\d{2}:\d{2})\)'
    
    # Try ISO format first
    match = re.search(pattern1, line)
    if match:
        date = match.group(1)
        time = match.group(2)
        # Replace (@YYYY-MM-DD HH:MM) with 📅 YYYY-MM-DD ⏰ HH:MM
        new_format = f'📅 {date} ⏰ {time}'
        line = re.sub(pattern1, new_format, line)
        return line, True
    
    # Try DD/MM/YYYY format
    match = re.search(pattern2, line)
    if match:
        date_str = match.group(1)
        time = match.group(2)
        # Convert DD/MM/YYYY to YYYY-MM-DD
        day, month, year = date_str.split('/')
        date = f'{year}-{month}-{day}'
        new_format = f'📅 {date} ⏰ {time}'
        line = re.sub(pattern2, new_format, line)
        return line, True
    
    return line, False

def convert_file(filepath):
    """Convert all reminders in a file to Tasks format."""
    
    with open(filepath, 'r') as f:
        lines = f.readlines()
    
    converted_count = 0
    new_lines = []
    
    for line in lines:
        new_line, converted = convert_reminder_to_task(line)
        new_lines.append(new_line)
        if converted:
            converted_count += 1
    
    if converted_count > 0:
        with open(filepath, 'w') as f:
            f.writelines(new_lines)
        print(f"✅ {filepath.name}: Converted {converted_count} reminders")
        return converted_count
    else:
        print(f"   {filepath.name}: No reminders found")
        return 0

def main():
    """Convert all reminders in Bronwyn's dashboard."""
    
    # Target file
    dashboard = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md')
    
    if not dashboard.exists():
        print(f"❌ File not found: {dashboard}")
        return
    
    # Backup first
    backup = dashboard.with_suffix('.md.backup-tasks')
    import shutil
    shutil.copy(dashboard, backup)
    print(f"📦 Backup created: {backup.name}")
    print()
    
    # Convert
    total = convert_file(dashboard)
    
    print()
    print("="*60)
    print(f"✅ Conversion complete!")
    print(f"   Total reminders converted: {total}")
    print()
    print("Next steps:")
    print("1. Reload Obsidian")
    print("2. Open Calendar plugin (right sidebar)")
    print("3. Click on dates to see tasks")
    print("4. Disable Reminders plugin in Settings")

if __name__ == '__main__':
    main()
