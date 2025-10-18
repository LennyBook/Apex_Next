#!/usr/bin/env python3
"""
Remove reminder dates (@DD/MM/YYYY HH:MM) from archived files.
This prevents old reminders from polluting the Reminders sidebar.
"""

import re
from pathlib import Path

def strip_reminders(filepath):
    """Remove all reminder dates from a file."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Pattern matches: (@DD/MM/YYYY HH:MM) or (@YYYY-MM-DD HH:MM)
    reminder_pattern = r'\s*\(@\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}\)'
    reminder_pattern2 = r'\s*\(@\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\)'
    
    original_count = len(re.findall(reminder_pattern, content)) + len(re.findall(reminder_pattern2, content))
    
    if original_count > 0:
        content = re.sub(reminder_pattern, '', content)
        content = re.sub(reminder_pattern2, '', content)
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"✅ {filepath.name}: Removed {original_count} reminders")
        return original_count
    else:
        print(f"   {filepath.name}: No reminders found")
        return 0

def main():
    """Strip reminders from all archived files."""
    base_path = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients')
    
    total_removed = 0
    files_processed = 0
    
    # Find all Archived folders
    for archived_dir in base_path.glob('*/Archived'):
        print(f"\n📁 Processing: {archived_dir.parent.name}/Archived/")
        
        for md_file in archived_dir.glob('*.md'):
            files_processed += 1
            removed = strip_reminders(md_file)
            total_removed += removed
    
    print(f"\n{'='*60}")
    print(f"✅ Complete!")
    print(f"   Files processed: {files_processed}")
    print(f"   Reminders removed: {total_removed}")

if __name__ == '__main__':
    main()
