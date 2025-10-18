#!/usr/bin/env python3
"""
Remove duplicate future session entries from Bronwyn's dashboard.
Keeps only the first occurrence of each session.
"""

import re
from pathlib import Path

def remove_duplicate_sessions(filepath):
    """Remove duplicate session entries, keeping only the first occurrence."""
    
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Track which sessions we've seen
    seen_sessions = set()
    lines = content.split('\n')
    output_lines = []
    skip_until_next_section = False
    current_session = None
    
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Check if this is a session header
        if line.startswith('#### 📆'):
            # Extract the date
            match = re.search(r'📆 (Monday \d{2}/\d{2}/\d{4})', line)
            if match:
                session_date = match.group(1)
                
                if session_date in seen_sessions:
                    # This is a duplicate - skip this entire session block
                    print(f"Removing duplicate: {session_date}")
                    skip_until_next_section = True
                    current_session = session_date
                else:
                    # First occurrence - keep it
                    seen_sessions.add(session_date)
                    output_lines.append(line)
                    skip_until_next_section = False
                    current_session = session_date
            else:
                output_lines.append(line)
        elif skip_until_next_section:
            # Check if we've reached the next section or session
            if line.startswith('##') or (line.startswith('####') and '📆' in line):
                # End of duplicate block
                skip_until_next_section = False
                output_lines.append(line)
            # Otherwise skip this line (it's part of the duplicate)
        else:
            output_lines.append(line)
        
        i += 1
    
    # Write back
    with open(filepath, 'w') as f:
        f.write('\n'.join(output_lines))
    
    print(f"\n✅ Cleaned up duplicate sessions")
    print(f"   Kept {len(seen_sessions)} unique sessions")
    print(f"   Sessions: {', '.join(sorted(seen_sessions))}")

if __name__ == '__main__':
    filepath = Path('/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md')
    
    if not filepath.exists():
        print(f"❌ File not found: {filepath}")
        exit(1)
    
    # Backup first
    backup_path = filepath.with_suffix('.md.backup')
    import shutil
    shutil.copy(filepath, backup_path)
    print(f"📦 Backup created: {backup_path}")
    
    remove_duplicate_sessions(filepath)
