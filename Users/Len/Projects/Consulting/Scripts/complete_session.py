#!/usr/bin/env python3
"""
Complete Session and Move Uncompleted Tasks

When a session is complete, this script:
1. Finds uncompleted tasks in the specified session
2. Moves them to the Ongoing Tasks section with date reference
3. Marks the session as Complete

This ensures no tasks are forgotten and provides a clear session lifecycle.
"""

import re
import sys
from pathlib import Path
from datetime import datetime

def find_session_by_date(content, session_date):
    """Find session section matching a specific date
    
    Args:
        content: File content
        session_date: Date in format "Monday 20 Oct 2025"
    
    Returns:
        Tuple of (session_start_pos, session_end_pos) or (None, None)
    """
    # Find session with format: #### 📆 Monday 20 Oct 2025
    session_pattern = rf'####\s+📆\s+{re.escape(session_date)}'
    match = re.search(session_pattern, content)
    
    if not match:
        return None, None
    
    session_start = match.start()
    
    # Find end of session (next --- or end of file)
    next_separator = content.find('\n---', session_start)
    if next_separator == -1:
        session_end = len(content)
    else:
        session_end = next_separator
    
    return session_start, session_end

def extract_uncompleted_tasks(session_content, session_date_short):
    """Extract uncompleted tasks from a session
    
    Args:
        session_content: The session text content
        session_date_short: Date in DD/MM/YYYY format for reference
    
    Returns:
        List of task strings with date reference added
    """
    # Find Tasks section
    tasks_match = re.search(r'\*\*Tasks:\*\*\n(.*?)(?=\n\*\*|\n---|\Z)', session_content, re.DOTALL)
    if not tasks_match:
        return []
    
    tasks_text = tasks_match.group(1)
    
    # Find all uncompleted tasks (not checked)
    uncompleted_pattern = r'- \[ \] (.+?)(?:\n|$)'
    matches = re.finditer(uncompleted_pattern, tasks_text, re.MULTILINE)
    
    uncompleted_tasks = []
    for match in matches:
        task_text = match.group(1).strip()
        # Add date reference
        task_with_date = f"- [ ] {task_text} (from {session_date_short})"
        uncompleted_tasks.append(task_with_date)
    
    return uncompleted_tasks

def mark_session_complete(content, session_start, session_end):
    """Mark a session as Complete
    
    Args:
        content: File content
        session_start: Start position of session
        session_end: End position of session
    
    Returns:
        Modified content with session marked as Complete
    """
    session_content = content[session_start:session_end]
    
    # Replace **Session:** Open with **Session:** Complete
    modified_session = re.sub(
        r'\*\*Session:\*\* Open',
        '**Session:** Complete',
        session_content
    )
    
    return content[:session_start] + modified_session + content[session_end:]

def add_tasks_to_ongoing(content, tasks):
    """Add tasks to Ongoing Tasks section
    
    Args:
        content: File content
        tasks: List of task strings to add
    
    Returns:
        Modified content with tasks added
    """
    # Find Ongoing Tasks section
    ongoing_match = re.search(r'## 📋 Ongoing Tasks\n\*\*Note:\*\*[^\n]*\n\n', content)
    if not ongoing_match:
        print("ERROR: Could not find Ongoing Tasks section")
        return content
    
    # Insert tasks after the Note line
    insert_pos = ongoing_match.end()
    tasks_text = '\n'.join(tasks) + '\n'
    
    return content[:insert_pos] + tasks_text + content[insert_pos:]

def complete_session(file_path, session_date, dry_run=False):
    """Complete a session and move uncompleted tasks
    
    Args:
        file_path: Path to client dashboard file
        session_date: Date in format "Monday 20 Oct 2025"
        dry_run: If True, show what would happen without making changes
    
    Returns:
        True if successful, False otherwise
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the session
    session_start, session_end = find_session_by_date(content, session_date)
    if session_start is None:
        print(f"❌ Session not found: {session_date}")
        return False
    
    session_content = content[session_start:session_end]
    
    # Check if already complete
    if '**Session:** Complete' in session_content:
        print(f"✅ Session already marked as Complete: {session_date}")
        return True
    
    # Extract session date in DD/MM/YYYY format for reference
    # Parse from "Monday 20 Oct 2025" format
    try:
        dt = datetime.strptime(session_date, '%A %d %b %Y')
        session_date_short = dt.strftime('%d/%m/%Y')
    except ValueError:
        print(f"ERROR: Invalid date format: {session_date}")
        return False
    
    # Extract uncompleted tasks
    uncompleted_tasks = extract_uncompleted_tasks(session_content, session_date_short)
    
    if not uncompleted_tasks:
        print(f"📋 No uncompleted tasks found in session: {session_date}")
        if dry_run:
            print("🔍 DRY RUN - Would mark session as Complete")
        else:
            # Still mark as complete
            modified_content = mark_session_complete(content, session_start, session_end)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(modified_content)
            print(f"✅ Session marked as Complete: {session_date}")
        return True
    
    print(f"\n📋 Found {len(uncompleted_tasks)} uncompleted task(s):")
    for task in uncompleted_tasks:
        print(f"  {task}")
    
    if dry_run:
        print("\n🔍 DRY RUN - Would:")
        print(f"  1. Move {len(uncompleted_tasks)} task(s) to Ongoing Tasks")
        print(f"  2. Mark session as Complete")
        return True
    
    # Add tasks to Ongoing Tasks
    print("\n📝 Moving tasks to Ongoing Tasks...")
    modified_content = add_tasks_to_ongoing(content, uncompleted_tasks)
    
    # Mark session as complete
    print("✅ Marking session as Complete...")
    modified_content = mark_session_complete(modified_content, session_start, session_end)
    
    # Write back to file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(modified_content)
    
    print(f"\n✅ Successfully completed session: {session_date}")
    print(f"   Moved {len(uncompleted_tasks)} task(s) to Ongoing Tasks")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python complete_session.py <client_file_path> <session_date> [--dry-run]")
        print("\nExample:")
        print("  python complete_session.py '/path/to/Bronwyn_Fitzpatrick.md' 'Monday 20 Oct 2025'")
        print("  python complete_session.py '/path/to/Bronwyn_Fitzpatrick.md' 'Monday 20 Oct 2025' --dry-run")
        sys.exit(1)
    
    file_path = sys.argv[1]
    session_date = sys.argv[2]
    dry_run = '--dry-run' in sys.argv
    
    if not Path(file_path).exists():
        print(f"❌ File not found: {file_path}")
        sys.exit(1)
    
    success = complete_session(file_path, session_date, dry_run)
    sys.exit(0 if success else 1)
