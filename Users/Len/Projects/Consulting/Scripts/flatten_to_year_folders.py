#!/usr/bin/env python3
"""
Flatten quarter-based folder structure to year-only.

Before:
/Paid/2025/1st Quarter - January - March 2025/BF_03012025.pdf

After:
/Paid/2025/BF_03012025.pdf
"""

from pathlib import Path
import shutil

BASE_PATH = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Invoices/Paid')

def find_quarter_folders():
    """Find all quarter subfolders."""
    quarter_folders = []
    
    for year_folder in BASE_PATH.iterdir():
        if not year_folder.is_dir():
            continue
        
        # Skip "Previous Years" folder
        if year_folder.name == 'Previous Years':
            continue
        
        # Look for quarter subfolders
        for subfolder in year_folder.iterdir():
            if subfolder.is_dir() and 'Quarter' in subfolder.name:
                quarter_folders.append(subfolder)
    
    return quarter_folders

def flatten_structure():
    """Move all files from quarter folders to year folders."""
    changes = []
    
    quarter_folders = find_quarter_folders()
    
    for quarter_folder in quarter_folders:
        year_folder = quarter_folder.parent
        
        # Find all files in quarter folder
        for file_path in quarter_folder.iterdir():
            if file_path.is_file():
                new_path = year_folder / file_path.name
                changes.append((file_path, new_path, quarter_folder))
    
    return changes

def main():
    print("🔍 Scanning for quarter-based folders...")
    print(f"📁 Location: {BASE_PATH}\n")
    
    changes = flatten_structure()
    
    if not changes:
        print("✅ No quarter folders found - structure already flat!")
        return
    
    # Group by year for display
    by_year = {}
    for old_path, new_path, quarter_folder in changes:
        year = new_path.parent.name
        if year not in by_year:
            by_year[year] = []
        by_year[year].append((old_path, new_path))
    
    print(f"📋 Found {len(changes)} files to move:\n")
    
    for year, files in sorted(by_year.items()):
        print(f"📂 {year}: {len(files)} files")
        # Show first 3 examples
        for old_path, new_path in files[:3]:
            print(f"   {old_path.parent.name}/{old_path.name}")
            print(f"   → {new_path.parent.name}/{new_path.name}")
        if len(files) > 3:
            print(f"   ... and {len(files) - 3} more")
        print()
    
    response = input("⚠️  Proceed with flattening? (yes/no): ").strip().lower()
    
    if response != 'yes':
        print("❌ Cancelled.")
        return
    
    print("\n🔄 Moving files...")
    
    # Track quarter folders to delete
    quarter_folders_to_delete = set()
    success_count = 0
    
    for old_path, new_path, quarter_folder in changes:
        try:
            # Move file to year folder
            shutil.move(str(old_path), str(new_path))
            quarter_folders_to_delete.add(quarter_folder)
            success_count += 1
        except Exception as e:
            print(f"❌ Error moving {old_path.name}: {e}")
    
    print(f"✅ Moved {success_count} files")
    
    # Delete empty quarter folders
    print("\n🗑️  Removing empty quarter folders...")
    deleted_count = 0
    
    for quarter_folder in quarter_folders_to_delete:
        try:
            # Check if empty
            if not any(quarter_folder.iterdir()):
                quarter_folder.rmdir()
                deleted_count += 1
                print(f"   Deleted: {quarter_folder.parent.name}/{quarter_folder.name}")
        except Exception as e:
            print(f"❌ Error deleting {quarter_folder.name}: {e}")
    
    print(f"\n✅ Complete! Moved {success_count} files, deleted {deleted_count} empty folders.")
    print("\n📁 New structure:")
    print("   /Paid/")
    print("   ├── 2025/")
    print("   │   ├── BF_03012025.pdf")
    print("   │   ├── BF_07012025.pdf")
    print("   │   └── ...")
    print("   ├── 2024/")
    print("   └── Previous Years/")

if __name__ == '__main__':
    main()
