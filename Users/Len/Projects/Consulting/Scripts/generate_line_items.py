#!/usr/bin/env python3
"""
Generate Invoice Line Items from Completed Tasks

Reads completed tasks from a session in the dashboard,
analyzes them using task_to_category_mapping.py,
and generates/updates invoice line items automatically.
"""

import sys
import re
from pathlib import Path
from datetime import datetime
from task_to_category_mapping import extract_tasks_from_text, categorize_tasks, format_categories_for_invoice

def extract_session_data(dashboard_file: str, session_date: str):
    """
    Extract session data including tasks and hours.
    
    Args:
        dashboard_file: Path to dashboard markdown file
        session_date: Date in format DD/MM/YYYY
    
    Returns:
        dict with 'tasks', 'facetime_hours', 'remote_hours', 'session_text'
    """
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the session section
    # Format: #### 📆 Monday 13 Oct 2025
    dt = datetime.strptime(session_date, '%d/%m/%Y')
    session_header_pattern = rf'####\s*📆\s*{dt.strftime("%A %d %b %Y")}'
    
    # Find session start
    session_match = re.search(session_header_pattern, content)
    if not session_match:
        return None
    
    session_start = session_match.start()
    
    # Find next session (or end of file)
    next_session = re.search(r'\n---\n####\s*📆', content[session_start + 10:])
    if next_session:
        session_end = session_start + 10 + next_session.start()
    else:
        session_end = len(content)
    
    session_text = content[session_start:session_end]
    
    # Extract hours
    facetime_hours = 0.0
    remote_hours = 0.0
    
    # Look for Time: [START] to [END] or Time: [HH:MM] to [HH:MM]
    time_match = re.search(r'\*\*Time:\*\*\s*\[([^\]]+)\]\s*to\s*\[([^\]]+)\]', session_text)
    if time_match:
        start_time = time_match.group(1)
        end_time = time_match.group(2)
        
        # Calculate hours if actual times provided
        if ':' in start_time and ':' in end_time:
            try:
                start_h, start_m = map(int, start_time.split(':'))
                end_h, end_m = map(int, end_time.split(':'))
                facetime_hours = (end_h * 60 + end_m - start_h * 60 - start_m) / 60
            except:
                pass
    
    # Look for Remote: [HOURS]
    remote_match = re.search(r'\*\*Remote:\*\*\s*\[([^\]]+)\]', session_text)
    if remote_match:
        try:
            remote_hours = float(remote_match.group(1))
        except:
            pass
    
    # Extract completed tasks
    tasks = extract_tasks_from_text(session_text)
    
    return {
        'tasks': tasks,
        'facetime_hours': facetime_hours,
        'remote_hours': remote_hours,
        'session_text': session_text,
        'session_start': session_start,
        'session_end': session_end
    }

def generate_line_items(session_date: str, tasks: list, facetime_hours: float, remote_hours: float) -> list:
    """
    Generate line items from tasks and hours.
    
    Returns:
        List of line item strings
    """
    line_items = []
    
    # Generate Facetime line item if hours > 0
    if facetime_hours > 0:
        categories = categorize_tasks(tasks, max_categories=4)
        # Remove "Remote Support" from Facetime categories
        categories.discard('Remote Support')
        if not categories:
            categories = {'End-user Support'}
        
        line_item = f"- {session_date}: {format_categories_for_invoice(categories, facetime_hours)}"
        line_items.append(line_item)
    
    # Generate Remote line item if hours > 0
    if remote_hours > 0:
        # For remote, use simpler categories
        remote_categories = categorize_tasks(tasks, max_categories=3)
        # Ensure "Remote Support" is included
        remote_categories.add('Remote Support')
        
        line_item = f"- {session_date}: {format_categories_for_invoice(remote_categories, remote_hours)}"
        line_items.append(line_item)
    
    return line_items

def update_dashboard_line_items(dashboard_file: str, session_date: str, line_items: list):
    """
    Update the dashboard with generated line items.
    """
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the session
    dt = datetime.strptime(session_date, '%d/%m/%Y')
    session_header_pattern = rf'####\s*📆\s*{dt.strftime("%A %d %b %Y")}'
    
    session_match = re.search(session_header_pattern, content)
    if not session_match:
        print(f"❌ Session not found for {session_date}")
        return False
    
    session_start = session_match.start()
    
    # Find next session
    next_session = re.search(r'\n---\n####\s*📆', content[session_start + 10:])
    if next_session:
        session_end = session_start + 10 + next_session.start()
    else:
        session_end = len(content)
    
    session_text = content[session_start:session_end]
    
    # Find Invoice Line Items section
    line_items_match = re.search(r'\*\*Invoice Line Items:\*\*\s*\n((?:- .+\n)*)', session_text)
    
    if not line_items_match:
        print(f"❌ Invoice Line Items section not found")
        return False
    
    # Build new line items text
    new_line_items_text = '\n'.join(line_items) + '\n'
    
    # Replace old line items with new ones
    old_line_items_start = session_start + line_items_match.start(1)
    old_line_items_end = session_start + line_items_match.end(1)
    
    new_content = (
        content[:old_line_items_start] +
        new_line_items_text +
        content[old_line_items_end:]
    )
    
    # Write back
    with open(dashboard_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return True

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_line_items.py DD/MM/YYYY")
        print("Example: python3 generate_line_items.py 13/10/2025")
        sys.exit(1)
    
    session_date = sys.argv[1]
    
    # Validate date format
    try:
        datetime.strptime(session_date, '%d/%m/%Y')
    except ValueError:
        print("❌ Invalid date format. Please use DD/MM/YYYY")
        sys.exit(1)
    
    # Dashboard file
    dashboard_file = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md'
    
    print(f"🔍 Analyzing session: {session_date}")
    
    # Extract session data
    session_data = extract_session_data(str(dashboard_file), session_date)
    
    if not session_data:
        print(f"❌ Session not found for {session_date}")
        sys.exit(1)
    
    tasks = session_data['tasks']
    facetime_hours = session_data['facetime_hours']
    remote_hours = session_data['remote_hours']
    
    print(f"\n📋 Found {len(tasks)} completed tasks")
    print(f"⏱️  Facetime hours: {facetime_hours:.2f}")
    print(f"⏱️  Remote hours: {remote_hours:.2f}")
    
    if len(tasks) == 0:
        print("\n⚠️  No completed tasks found. Cannot generate line items.")
        sys.exit(1)
    
    # Generate line items
    line_items = generate_line_items(session_date, tasks, facetime_hours, remote_hours)
    
    print(f"\n✨ Generated line items:")
    for item in line_items:
        print(f"   {item}")
    
    # Confirm
    confirm = input("\n✅ Update dashboard with these line items? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ Cancelled")
        sys.exit(0)
    
    # Update dashboard
    if update_dashboard_line_items(str(dashboard_file), session_date, line_items):
        print(f"\n✅ Dashboard updated successfully!")
    else:
        print(f"\n❌ Failed to update dashboard")
        sys.exit(1)

if __name__ == '__main__':
    main()
