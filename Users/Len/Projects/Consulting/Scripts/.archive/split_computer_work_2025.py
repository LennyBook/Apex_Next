#!/usr/bin/env python3
"""
Split Computer_Work_2025.md into separate client files
Extracts each client's section and organizes by year
"""

import re
from pathlib import Path

def split_computer_work_file(input_file, output_base_dir):
    """Split the Computer_Work_2025.md file into client sections"""
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Define client sections with their line markers
    clients = {
        'Bronwyn_Fitzpatrick': (66, 841),
        'Elizabeth_Calnan': (842, 1167),
        'Alison_Hickey': (1169, 1357),
        'Jennifer_Hole': (1359, 1740),
        'Rachel_Hole': (1742, 1991),
        'Tim_Boyce': (1993, 2787)
    }
    
    lines = content.split('\n')
    
    for client_name, (start, end) in clients.items():
        # Extract client section (0-indexed, so subtract 1)
        client_lines = lines[start-1:end]
        client_content = '\n'.join(client_lines)
        
        # Split into years
        sections = split_by_year(client_content, client_name)
        
        # Write to files
        client_dir = output_base_dir / client_name
        client_dir.mkdir(parents=True, exist_ok=True)
        
        for year, content in sections.items():
            if year == 'archive':
                filename = 'work_history_archive.md'
            else:
                filename = f'work_log_{year}.md'
            
            output_file = client_dir / filename
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"Created: {output_file}")

def split_by_year(content, client_name):
    """Split client content by year"""
    sections = {}
    
    # Find year markers
    year_pattern = r'^# (202[0-5]|Jan - June)$'
    lines = content.split('\n')
    
    current_year = None
    current_section = []
    header_section = []
    in_header = True
    
    for line in lines:
        # Check for year marker
        year_match = re.match(year_pattern, line, re.MULTILINE)
        
        if year_match:
            # Save previous section
            if current_year:
                sections[current_year] = '\n'.join(current_section)
            
            # Start new section
            current_year = year_match.group(1)
            if current_year == 'Jan - June':
                current_year = '2025'  # Treat as 2025
            
            current_section = [line]
            in_header = False
            
        elif in_header:
            # Collect header (contact, equipment, etc.)
            header_section.append(line)
        else:
            # Add to current year section
            if current_section is not None:
                current_section.append(line)
    
    # Save last section
    if current_year and current_section:
        sections[current_year] = '\n'.join(current_section)
    
    # Create archive (everything before 2024)
    archive_years = ['2020', '2021', '2022', '2023']
    archive_content = '\n'.join(header_section)
    
    for year in archive_years:
        if year in sections:
            archive_content += '\n\n' + sections.pop(year)
    
    if archive_content.strip():
        sections['archive'] = archive_content
    
    return sections

if __name__ == '__main__':
    input_file = Path('/Users/len/Downloads/To Bring into Apex Next/Dropbox Paper Files/Computer Work/Computer_Work_2025.md')
    output_dir = Path('/Users/len/Apex_Next/Projects/Consulting/Clients')
    
    print("Splitting Computer_Work_2025.md...")
    split_computer_work_file(input_file, output_dir)
    print("Done!")
