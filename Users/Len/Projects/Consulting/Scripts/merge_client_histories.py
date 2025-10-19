#!/usr/bin/env python3
"""
Properly merge client histories:
1. Take individual Dropbox Paper file (Clients/[Name].md)
2. Add that client's section from Computer_Work_2025.md
3. Create comprehensive history file
4. Extract 2025 work as separate working file
"""

import re
from pathlib import Path

# Client mappings
clients = {
    'Bronwyn_Fitzpatrick': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Bronwyn_Fitzpatrick.md',
        'computer_work_start': 66,
        'computer_work_end': 841,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Clients/Bronwyn_Fitzpatrick'
    },
    'Tim_Boyce': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Tim_Boyce.md',
        'computer_work_start': 1993,
        'computer_work_end': 2787,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Clients/Tim_Boyce'
    },
    'Alison_Hickey': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Alison_Hickey.md',
        'computer_work_start': 1169,
        'computer_work_end': 1357,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Clients/Alison_Hickey'
    },
    'Jennifer_Hole': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Jennifer_Hole.md',
        'computer_work_start': 1359,
        'computer_work_end': 1740,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Clients/Jennifer_Hole'
    },
    'Elizabeth_Calnan': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Elizabeth_Calnan.md',
        'computer_work_start': 842,
        'computer_work_end': 1167,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Clients/Elizabeth_Calnan'
    },
    'Rachel_Hole': {
        'dropbox_paper': '/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Clients/Rachel_Hole.md',
        'computer_work_start': 1742,
        'computer_work_end': 1991,
        'output_dir': '/Users/len/Apex_Next/Projects/Consulting/Archives/Rachel_Hole'
    }
}

def merge_client_history(client_name, config):
    """Merge Dropbox Paper + Computer_Work_2025 for one client"""
    
    print(f"\n{'='*60}")
    print(f"Processing: {client_name}")
    print(f"{'='*60}")
    
    # Read Dropbox Paper file
    dropbox_paper_path = Path(config['dropbox_paper'])
    if not dropbox_paper_path.exists():
        print(f"  ✗ Dropbox Paper file not found: {dropbox_paper_path}")
        return
    
    with open(dropbox_paper_path, 'r', encoding='utf-8') as f:
        dropbox_content = f.read()
    
    print(f"  ✓ Read Dropbox Paper file ({len(dropbox_content)} chars)")
    
    # Read Computer_Work_2025.md
    computer_work_path = Path('/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Computer_Work_2025.md')
    with open(computer_work_path, 'r', encoding='utf-8') as f:
        all_lines = f.readlines()
    
    # Extract this client's section (0-indexed, so subtract 1)
    start = config['computer_work_start'] - 1
    end = config['computer_work_end']
    client_section = ''.join(all_lines[start:end])
    
    print(f"  ✓ Extracted Computer_Work_2025 section ({len(client_section)} chars)")
    
    # Extract 2025 work only
    work_2025 = extract_2025_work(client_section)
    
    # Combine: Dropbox Paper + Computer_Work_2025
    complete_history = dropbox_content + "\n\n" + "---\n\n" + "# Additional Work History (2020-2025)\n\n" + client_section
    
    # Save complete history
    output_dir = Path(config['output_dir'])
    output_dir.mkdir(parents=True, exist_ok=True)
    
    history_file = output_dir / 'client_history_complete.md'
    with open(history_file, 'w', encoding='utf-8') as f:
        f.write(complete_history)
    
    print(f"  ✓ Created: client_history_complete.md ({len(complete_history)} chars)")
    
    # Save 2025 working file
    if work_2025:
        work_file = output_dir / 'work_log_2025.md'
        with open(work_file, 'w', encoding='utf-8') as f:
            f.write(work_2025)
        print(f"  ✓ Created: work_log_2025.md ({len(work_2025)} chars)")
    else:
        print(f"  ⚠ No 2025 work found")

def extract_2025_work(content):
    """Extract only 2025 work from content"""
    # Find # 2025 section
    match = re.search(r'(# 2025.*?)(?=# 202[0-4]|# End of Record|\Z)', content, re.DOTALL)
    if match:
        return match.group(1).strip()
    return None

def main():
    print("Merging client histories properly...")
    print("This will create:")
    print("  - client_history_complete.md (full archive)")
    print("  - work_log_2025.md (current year working file)")
    
    for client_name, config in clients.items():
        merge_client_history(client_name, config)
    
    print(f"\n{'='*60}")
    print("✓ Complete!")
    print(f"{'='*60}")

if __name__ == '__main__':
    main()
