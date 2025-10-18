#!/usr/bin/env python3
"""
Mark all tasks before September as complete in client work logs.
"""

import sys
import os

def process_file(filepath):
    """Process a single work_log file."""
    print(f"Processing: {filepath}")
    
    try:
        with open(filepath, 'r') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return False
    
    # Process lines
    # Track which months we've seen
    current_section = None
    months_before_sept = ["January", "February", "March", "April", "May", "June", "July", "August", "Jan - June"]
    mark_complete = False
    modified_lines = []
    changes = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Check for month headers
        if stripped.startswith("# ") or stripped.startswith("## "):
            # Extract month name
            for month in months_before_sept:
                if month in stripped:
                    mark_complete = True
                    current_section = month
                    print(f"  Found {month} section - marking tasks complete")
                    break
            
            # Check if we hit September or later
            if "September" in stripped or "October" in stripped or "November" in stripped or "December" in stripped:
                mark_complete = False
                current_section = stripped
                print(f"  Found {current_section} - NOT marking tasks")
        
        # If in a pre-September section and line has [ ], change to [x]
        if mark_complete and "[ ]" in line:
            original = line
            line = line.replace("[ ]", "[x]")
            if line != original:
                changes += 1
        
        modified_lines.append(line)
    
    if changes == 0:
        print(f"  No changes needed")
        return True
    
    # Write back
    try:
        with open(filepath, 'w') as f:
            f.writelines(modified_lines)
        print(f"  ✅ Marked {changes} tasks as complete")
        return True
    except Exception as e:
        print(f"  ❌ Error writing {filepath}: {e}")
        return False

def main():
    """Process all client work logs."""
    base_dir = "/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients"
    
    if not os.path.exists(base_dir):
        print(f"Error: Directory not found: {base_dir}")
        return 1
    
    # Find all work_log_2025.md files
    clients = [d for d in os.listdir(base_dir) 
               if os.path.isdir(os.path.join(base_dir, d)) and not d.startswith('.')]
    
    print(f"Found {len(clients)} client directories")
    print()
    
    success_count = 0
    for client in sorted(clients):
        work_log = os.path.join(base_dir, client, "work_log_2025.md")
        if os.path.exists(work_log):
            if process_file(work_log):
                success_count += 1
            print()
        else:
            print(f"Skipping {client}: no work_log_2025.md")
            print()
    
    print(f"✅ Successfully processed {success_count}/{len(clients)} clients")
    return 0

if __name__ == "__main__":
    sys.exit(main())
