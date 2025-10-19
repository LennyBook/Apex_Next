#!/usr/bin/env python3
"""
Move Completed Tasks to Current Session

When tasks in the Ongoing Tasks section are marked as completed (checked),
this script moves them to the most recent session's Completed section.

This creates a link between when a task was completed and the session it was done in.
"""

import re
import sys
from pathlib import Path
from datetime import datetime

def find_most_recent_session(content):
    """Find the most recent session in month sections (October 2025, November 2025, etc.)"""
    
    # Look for month sections (## 📅 October 2025, ## 📅 November 2025, etc.)
    # Find all session headers with dates
    # Format: ### 📆 Session: Monday 13/10/2025 or ### 📆 Session Monday 13/10/2025
    session_pattern = r'###\s+📆\s+Session:?\s+(?:[A-Za-z]+\s+)?(\d{2}/\d{2}/\d{4})'
    matches = list(re.finditer(session_pattern, content))
    
    print(f"DEBUG: Found {len(matches)} session(s)")
    
    if not matches:
        print("DEBUG: No sessions found with pattern")
        return None
    
    # Find the most recent PAST session (not future)
    from datetime import datetime
    today = datetime.now()
    
    for match in matches:
        date_str = match.group(1)
        session_date = datetime.strptime(date_str, '%d/%m/%Y')
        print(f"  Checking session: {date_str} (past: {session_date <= today})")
        if session_date <= today:
            print(f"  → Using session: {date_str}")
            return date_str
    
    print("DEBUG: No past sessions found")
    return None

def extract_completed_tasks(content):
    """Extract completed tasks from Ongoing Tasks section"""
    
    # Find Ongoing Tasks section - ends at next ## or ---
    tasks_section = re.search(r'## 📋 Ongoing Tasks(.*?)(?=##|---)', content, re.DOTALL)
    if not tasks_section:
        print("DEBUG: Could not find Ongoing Tasks section")
        return []
    
    section_text = tasks_section.group(1)
    print(f"DEBUG: Found Ongoing Tasks section ({len(section_text)} chars)")
    
    # Find all completed tasks (checked boxes with ✅)
    completed_pattern = r'- \[x\] (.+?) ✅ (\d{4}-\d{2}-\d{2})'
    matches = re.finditer(completed_pattern, section_text, re.MULTILINE)
    
    completed_tasks = []
    for match in matches:
        task_text = match.group(1).strip()
        completion_date = match.group(2)
        full_line = match.group(0)
        completed_tasks.append({
            'text': task_text,
            'date': completion_date,
            'full_line': full_line
        })
    
    return completed_tasks

def move_tasks_to_session(file_path, dry_run=False):
    """Move completed tasks from Ongoing Tasks to the most recent session"""
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find most recent session
    recent_session_date = find_most_recent_session(content)
    if not recent_session_date:
        print("❌ Could not find recent session")
        return False
    
    print(f"📅 Most recent session: {recent_session_date}")
    
    # Extract completed tasks
    completed_tasks = extract_completed_tasks(content)
    if not completed_tasks:
        print("✅ No completed tasks to move")
        return True
    
    print(f"\n📋 Found {len(completed_tasks)} completed task(s):")
    for task in completed_tasks:
        print(f"  - {task['text']} (completed {task['date']})")
    
    if dry_run:
        print("\n🔍 DRY RUN - No changes made")
        return True
    
    # Remove tasks from Ongoing Tasks section
    modified_content = content
    for task in completed_tasks:
        # Remove the entire line including newline
        modified_content = modified_content.replace(task['full_line'] + '\n', '')
    
    # Find the session and add tasks to its Completed section
    # Format: ### 📆 Session: Monday 13/10/2025
    session_pattern = rf'(###\s+📆\s+Session:?\s+(?:[A-Za-z]+\s+)?{re.escape(recent_session_date)}.*?\*\*Completed:\*\*\n)'
    
    print(f"DEBUG: Looking for session pattern with date: {recent_session_date}")
    match = re.search(session_pattern, modified_content, re.DOTALL)
    
    if not match:
        # Try simpler pattern
        print("DEBUG: Trying simpler pattern...")
        session_pattern = rf'###\s+📆\s+Session:.*?{re.escape(recent_session_date)}.*?\*\*Completed:\*\*'
        match = re.search(session_pattern, modified_content, re.DOTALL)
    
    if match:
        insert_pos = match.end()
        
        # Build the tasks to insert
        tasks_to_insert = '\n'.join([task['full_line'] for task in completed_tasks]) + '\n'
        
        # Insert tasks
        modified_content = modified_content[:insert_pos] + tasks_to_insert + modified_content[insert_pos:]
        
        # Write back to file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(modified_content)
        
        print(f"\n✅ Moved {len(completed_tasks)} task(s) to session {recent_session_date}")
        return True
    else:
        print(f"\n❌ Could not find session {recent_session_date} to insert tasks")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python move_completed_tasks.py <client_file_path> [--dry-run]")
        print("\nExample:")
        print("  python move_completed_tasks.py '/path/to/Bronwyn_Client_File.md'")
        print("  python move_completed_tasks.py '/path/to/Bronwyn_Client_File.md' --dry-run")
        sys.exit(1)
    
    file_path = sys.argv[1]
    dry_run = '--dry-run' in sys.argv
    
    if not Path(file_path).exists():
        print(f"❌ File not found: {file_path}")
        sys.exit(1)
    
    success = move_tasks_to_session(file_path, dry_run)
    sys.exit(0 if success else 1)
