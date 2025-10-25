#!/usr/bin/env python3
"""
Add underscores to invoice filenames.
Convert: BF17022025.pdf → BF_17022025.pdf
"""

import re
from pathlib import Path

BASE_PATH = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Invoices')

# Current 5 clients
CLIENT_INITIALS = ['BF', 'TB', 'AH', 'EC', 'JH']

def needs_underscore(filename):
    """Check if filename needs an underscore added."""
    # Pattern: ClientInitials + 8 digits (no underscore)
    pattern = r'^(' + '|'.join(CLIENT_INITIALS) + r')(\d{8})\.(pdf|html)$'
    return re.match(pattern, filename) is not None

def add_underscore(filename):
    """Add underscore between initials and date."""
    # Extract parts
    pattern = r'^(' + '|'.join(CLIENT_INITIALS) + r')(\d{8})\.(.+)$'
    match = re.match(pattern, filename)
    if match:
        initials, date, ext = match.groups()
        return f"{initials}_{date}.{ext}"
    return filename

def scan_and_rename():
    """Scan all invoice files and add underscores where needed."""
    changes = []
    
    for file_path in BASE_PATH.rglob('*'):
        if not file_path.is_file():
            continue
        
        filename = file_path.name
        
        if needs_underscore(filename):
            new_filename = add_underscore(filename)
            new_path = file_path.parent / new_filename
            changes.append((file_path, new_path))
    
    return changes

def main():
    print("🔍 Scanning for invoice files to add underscores...")
    print(f"📁 Location: {BASE_PATH}\n")
    
    changes = scan_and_rename()
    
    if not changes:
        print("✅ No files need underscores!")
        return
    
    print(f"📋 Found {len(changes)} files to rename:\n")
    
    # Show first 20 examples
    for old_path, new_path in changes[:20]:
        print(f"   {old_path.name} → {new_path.name}")
    
    if len(changes) > 20:
        print(f"   ... and {len(changes) - 20} more")
    
    print()
    response = input("⚠️  Proceed with renaming? (yes/no): ").strip().lower()
    
    if response != 'yes':
        print("❌ Cancelled.")
        return
    
    print("\n🔄 Renaming files...")
    success_count = 0
    
    for old_path, new_path in changes:
        try:
            old_path.rename(new_path)
            success_count += 1
        except Exception as e:
            print(f"❌ Error: {old_path.name}: {e}")
    
    print(f"\n✅ Complete! Renamed {success_count} files.")

if __name__ == '__main__':
    main()
