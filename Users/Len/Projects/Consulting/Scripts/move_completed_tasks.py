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

def find_session_by_date(content, target_date):
    """Find session section matching a specific date
    
    Args:
        content: File content
        target_date: Date in YYYY-MM-DD format (from task completion)
    
    Returns:
        Tuple of (session_pattern_str, session_start_pos) or (None, None)
    """
    # Convert YYYY-MM-DD to "Monday 20 Oct 2025" format
    try:
        dt = datetime.strptime(target_date, '%Y-%m-%d')
        # Format: Monday 20 Oct 2025
        session_date_full = dt.strftime('%A %d %b %Y')
    except ValueError:
        print(f"ERROR: Invalid date format: {target_date}")
        return None, None
    
    # Find session with format: #### 📆 Monday 20 Oct 2025
    session_pattern = rf'####\s+📆\s+{re.escape(session_date_full)}'
    match = re.search(session_pattern, content)
    
    if match:
        print(f"  ✓ Found session for {target_date} → {session_date_full}")
        return session_date_full, match.start()
    else:
        print(f"  ✗ No session found for {target_date} (looking for: {session_date_full})")
        return None, None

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
    """Move completed tasks from Ongoing Tasks to their completion date sessions"""
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract completed tasks
    completed_tasks = extract_completed_tasks(content)
    if not completed_tasks:
        print("✅ No completed tasks to move")
        return True
    
    print(f"\n📋 Found {len(completed_tasks)} completed task(s):")
    for task in completed_tasks:
        print(f"  - {task['text']} (completed {task['date']})")
    
    if dry_run:
        print("\n🔍 DRY RUN - Would process these tasks")
        # Still show what would happen
    else:
        print("\n📝 Processing tasks...")
    
    # Group tasks by completion date
    tasks_by_date = {}
    for task in completed_tasks:
        date = task['date']
        if date not in tasks_by_date:
            tasks_by_date[date] = []
        tasks_by_date[date].append(task)
    
    print(f"\n📅 Tasks span {len(tasks_by_date)} date(s)")
    
    # First, find all insertion points (before modifying content)
    insertions = []  # List of (position, tasks_text, session_date)
    skipped_count = 0
    
    for completion_date, tasks in tasks_by_date.items():
        print(f"\n🗓️  Processing {len(tasks)} task(s) from {completion_date}:")
        
        # Find session for this date
        session_date, session_pos = find_session_by_date(content, completion_date)
        
        if not session_date:
            print(f"  ⚠️  Skipping - no session found for {completion_date}")
            skipped_count += len(tasks)
            continue
        
        # Find the Tasks section in this session
        session_start = rf'####\s+📆\s+{re.escape(session_date)}'
        session_match = re.search(session_start, content)
        
        if not session_match:
            print(f"  ⚠️  Could not find session {session_date}")
            skipped_count += len(tasks)
            continue
        
        # Find **Tasks:** after this session header but before next ---
        session_pos = session_match.start()
        next_separator = content.find('\n---', session_pos)
        if next_separator == -1:
            next_separator = len(content)
        
        session_content = content[session_pos:next_separator]
        tasks_match = re.search(r'\*\*Tasks:\*\*\n', session_content)
        
        if not tasks_match:
            print(f"  ⚠️  Could not find Tasks section in session {session_date}")
            skipped_count += len(tasks)
            continue
        
        # Calculate absolute position in file
        insert_pos = session_pos + tasks_match.end()
        
        # Build tasks to insert
        tasks_to_insert = '\n'.join([task['full_line'] for task in tasks]) + '\n'
        
        insertions.append((insert_pos, tasks_to_insert, session_date, len(tasks)))
        print(f"  ✓ Will move {len(tasks)} task(s) to session {session_date}")
    
    # Sort insertions by position (reverse order so positions don't shift)
    insertions.sort(key=lambda x: x[0], reverse=True)
    
    # STEP 1: Insert tasks into sessions (COPY, don't remove yet)
    modified_content = content
    moved_count = 0
    
    print("\n📝 STEP 1: Inserting tasks into sessions...")
    for insert_pos, tasks_text, session_date, count in insertions:
        print(f"  Inserting {count} task(s) at position {insert_pos} for {session_date}")
        modified_content = modified_content[:insert_pos] + tasks_text + modified_content[insert_pos:]
        moved_count += count
    
    # STEP 2: Verify insertions worked by checking if tasks appear in modified content
    print("\n🔍 STEP 2: Verifying insertions...")
    verification_failed = False
    for task in completed_tasks:
        # Check if task appears in the modified content (should appear twice now - original + copy)
        count_in_modified = modified_content.count(task['full_line'])
        if count_in_modified < 2:
            print(f"  ⚠️  WARNING: Task not properly inserted: {task['text'][:50]}...")
            verification_failed = True
        else:
            print(f"  ✓ Task verified: {task['text'][:50]}...")
    
    if verification_failed:
        print("\n❌ Insertion verification FAILED - aborting without removing tasks")
        return False
    
    # STEP 3: Remove tasks from Ongoing Tasks section (only if verification passed)
    print("\n🗑️  STEP 3: Removing tasks from Ongoing Tasks...")
    for task in completed_tasks:
        # Remove the task line including its newline
        task_line_with_newline = task['full_line'] + '\n'
        if task_line_with_newline in modified_content:
            modified_content = modified_content.replace(task_line_with_newline, '', 1)  # Remove only first occurrence
            print(f"  ✓ Removed: {task['text'][:50]}...")
        else:
            print(f"  ⚠️  Could not find task to remove: {task['text'][:50]}...")
    
    # Write back to file
    if moved_count > 0:
        if not dry_run:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(modified_content)
            print(f"\n✅ Successfully moved {moved_count} task(s)")
        else:
            print(f"\n🔍 DRY RUN - Would move {moved_count} task(s)")
    
    if skipped_count > 0:
        print(f"⚠️  Skipped {skipped_count} task(s) (no matching session)")
    
    return moved_count > 0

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
