#!/usr/bin/env python3
"""
Rename invoice files to standardized format.

Rules:
1. Current 5 clients (2020+) → Convert to initials (BF, TB, AH, EC, JH)
2. Remove "Paid into Wise", "Paid into TransferWise" suffixes
3. Format: ClientInitials + DDMMYYYY.pdf (e.g., BF17022025.pdf)
4. Pre-2020 clients → Leave names unchanged
5. Apply to both .html and .pdf files

LIVE LOCATION: /Users/len/Apex_Next/Users/Len/Projects/Consulting/Invoices
"""

import os
import re
from pathlib import Path

# Current 5 clients to convert to initials
CURRENT_CLIENTS = {
    'Bronwyn Fitzpatrick': 'BF',
    'Tim Boyce': 'TB',
    'Alison Hickey': 'AH',
    'Elizabeth Calnan': 'EC',
    'Jennifer Hole': 'JH',
    'Rachel Hole': 'JH'  # Assuming Rachel Hole is Jennifer Hole
}

# Base path - LIVE location
BASE_PATH = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Invoices')

def should_rename_client(year, client_name):
    """
    Determine if a client should be renamed to initials.
    Only rename current clients from 2020 onwards.
    """
    if year < 2020:
        return False
    return client_name in CURRENT_CLIENTS

def extract_year_from_date(date_str):
    """Extract year from DDMMYYYY or DDMMYY format."""
    if len(date_str) == 8:  # DDMMYYYY
        return int(date_str[4:8])
    elif len(date_str) == 6:  # DDMMYY
        year_2digit = int(date_str[4:6])
        # Assume 20xx for years 00-99
        return 2000 + year_2digit if year_2digit < 100 else year_2digit
    return None

def parse_invoice_filename(filename):
    """
    Parse invoice filename and return components.
    
    Examples:
    - "Bronwyn Fitzpatrick 17022025 Paid into Wise.pdf"
    - "Tim Boyce 31012025.pdf"
    - "Richard Mostyn 310513.pdf"
    
    Returns: (client_name, date_str, extension) or None
    """
    # Remove extension
    name_without_ext = filename.rsplit('.', 1)[0]
    extension = filename.rsplit('.', 1)[1] if '.' in filename else ''
    
    # Remove "Paid into Wise" or "Paid into TransferWise" suffix
    name_without_ext = re.sub(r'\s+Paid into (Transfer)?Wise$', '', name_without_ext, flags=re.IGNORECASE)
    
    # Extract date (6 or 8 digits at the end)
    match = re.search(r'^(.+?)\s+(\d{6,8})$', name_without_ext)
    if match:
        client_name = match.group(1).strip()
        date_str = match.group(2)
        return (client_name, date_str, extension)
    
    return None

def generate_new_filename(client_name, date_str, extension, year):
    """Generate new filename based on rules."""
    # Check if client should be renamed to initials
    if should_rename_client(year, client_name):
        initials = CURRENT_CLIENTS[client_name]
        # Normalize date to 8 digits if needed
        if len(date_str) == 6:
            # DDMMYY -> DDMMYYYY
            date_str = date_str[:4] + '20' + date_str[4:]
        return f"{initials}_{date_str}.{extension}"
    else:
        # Keep original client name, just remove "Paid into Wise" suffix
        return f"{client_name} {date_str}.{extension}"

def rename_files_in_directory(directory, dry_run=True):
    """Rename files in a directory according to rules."""
    changes = []
    
    for file_path in directory.rglob('*.pdf'):
        # Also check for .html with same name
        html_path = file_path.with_suffix('.html')
        
        filename = file_path.name
        parsed = parse_invoice_filename(filename)
        
        if not parsed:
            continue
        
        client_name, date_str, extension = parsed
        year = extract_year_from_date(date_str)
        
        if not year:
            continue
        
        new_filename = generate_new_filename(client_name, date_str, extension, year)
        
        if new_filename != filename:
            new_path = file_path.parent / new_filename
            changes.append((file_path, new_path))
            
            # Check for corresponding .html file
            if html_path.exists():
                new_html_filename = generate_new_filename(client_name, date_str, 'html', year)
                new_html_path = file_path.parent / new_html_filename
                changes.append((html_path, new_html_path))
    
    return changes

def main():
    print("🔍 Scanning for invoice files to rename...")
    print(f"📁 Location: {BASE_PATH}")
    print()
    
    # Scan for changes
    changes = rename_files_in_directory(BASE_PATH, dry_run=True)
    
    if not changes:
        print("✅ No files need renaming!")
        return
    
    print(f"📋 Found {len(changes)} files to rename:\n")
    
    # Group by directory for better display
    by_dir = {}
    for old_path, new_path in changes:
        dir_name = old_path.parent.name
        if dir_name not in by_dir:
            by_dir[dir_name] = []
        by_dir[dir_name].append((old_path.name, new_path.name))
    
    for dir_name, files in sorted(by_dir.items()):
        print(f"📂 {dir_name}:")
        for old_name, new_name in files:
            print(f"   {old_name}")
            print(f"   → {new_name}")
        print()
    
    # Ask for confirmation
    response = input("⚠️  Proceed with renaming? (yes/no): ").strip().lower()
    
    if response != 'yes':
        print("❌ Cancelled. No files were renamed.")
        return
    
    # Perform renaming
    print("\n🔄 Renaming files...")
    success_count = 0
    error_count = 0
    
    for old_path, new_path in changes:
        try:
            old_path.rename(new_path)
            success_count += 1
            print(f"✅ {old_path.name} → {new_path.name}")
        except Exception as e:
            error_count += 1
            print(f"❌ Error renaming {old_path.name}: {e}")
    
    print(f"\n✅ Complete! Renamed {success_count} files.")
    if error_count > 0:
        print(f"⚠️  {error_count} errors occurred.")

if __name__ == '__main__':
    main()
