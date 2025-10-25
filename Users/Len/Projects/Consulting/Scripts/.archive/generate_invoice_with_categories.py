#!/usr/bin/env python3
"""
Generate Invoice with Auto-Generated Categories

Reads session data from dashboard, auto-generates categories from tasks,
allows manual override, and generates invoice HTML.
"""

import sys
import os
import re
from datetime import datetime
from pathlib import Path

# Import the task categorization module
sys.path.insert(0, str(Path(__file__).parent))
from task_to_category_mapping import extract_tasks_from_text, categorize_tasks, format_categories_for_invoice

def read_session_from_dashboard(dashboard_path: str, session_date: str) -> dict:
    """
    Read a specific session from the dashboard file.
    
    Args:
        dashboard_path: Path to Bronwyn_Fitzpatrick.md
        session_date: Date in format like "03 Oct 2025" or "03/10/2025"
        
    Returns:
        Dict with session data
    """
    with open(dashboard_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Normalize date format for searching
    # Convert "03/10/2025" to "03 Oct 2025" pattern
    if '/' in session_date:
        parts = session_date.split('/')
        month_names = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        search_date = f"{parts[0]} {month_names[int(parts[1])]} {parts[2]}"
    else:
        search_date = session_date
    
    # Find the session section
    pattern = rf'#### 📆.*?{re.escape(search_date)}.*?(?=####|---\n##|\Z)'
    match = re.search(pattern, content, re.DOTALL)
    
    if not match:
        return None
    
    session_text = match.group(0)
    
    # Extract data
    result = {
        'raw_text': session_text,
        'date': session_date,
        'time_start': None,
        'time_end': None,
        'remote_hours': 0.0,
        'facetime_hours': 0.0,
        'total_hours': 0.0,
        'tasks': [],
        'invoice_line_items': [],
        'invoice_status': 'Not Created'
    }
    
    # Extract time
    time_match = re.search(r'\*\*Time:\*\*\s*\[([^\]]+)\]\s*to\s*\[([^\]]+)\]', session_text)
    if time_match:
        result['time_start'] = time_match.group(1)
        result['time_end'] = time_match.group(2)
        
        # Calculate hours (simple version)
        if ':' in result['time_start'] and ':' in result['time_end']:
            start_h, start_m = map(int, result['time_start'].split(':'))
            end_h, end_m = map(int, result['time_end'].split(':'))
            result['facetime_hours'] = (end_h - start_h) + (end_m - start_m) / 60.0
    
    # Extract remote hours
    remote_match = re.search(r'\*\*Remote:\*\*\s*\[([^\]]+)\]', session_text)
    if remote_match:
        try:
            result['remote_hours'] = float(remote_match.group(1))
        except:
            pass
    
    result['total_hours'] = result['facetime_hours'] + result['remote_hours']
    
    # Extract invoice status
    status_match = re.search(r'\*\*Invoice:\*\*\s*(.+)', session_text)
    if status_match:
        result['invoice_status'] = status_match.group(1).strip()
    
    # Extract existing invoice line items (if manually entered)
    line_items_section = re.search(r'\*\*Invoice Line Items:\*\*\s*\n((?:- .+\n?)+)', session_text)
    if line_items_section:
        lines = line_items_section.group(1).strip().split('\n')
        result['invoice_line_items'] = [line.strip('- ').strip() for line in lines if line.strip()]
    
    # Extract tasks
    result['tasks'] = extract_tasks_from_text(session_text)
    
    return result

def generate_categories_from_session(session_data: dict) -> str:
    """
    Generate invoice line item from session data.
    
    Args:
        session_data: Dict from read_session_from_dashboard
        
    Returns:
        Formatted invoice line item string
    """
    # Check if manual line items already exist
    if session_data['invoice_line_items']:
        print("📝 Manual invoice line items found:")
        for item in session_data['invoice_line_items']:
            print(f"   {item}")
        return session_data['invoice_line_items']
    
    # Auto-generate from tasks
    categories = categorize_tasks(session_data['tasks'])
    
    # Format date
    date_str = session_data['date']
    if '/' not in date_str:
        # Convert "03 Oct 2025" to "03/10/2025"
        # This is simplified - you may want more robust date parsing
        pass
    
    line_item = format_categories_for_invoice(categories, session_data['total_hours'])
    
    return [f"{date_str}: {line_item}"]

def main():
    """Main function for testing"""
    if len(sys.argv) < 2:
        print("Usage: python3 generate_invoice_with_categories.py <session_date>")
        print("Example: python3 generate_invoice_with_categories.py '03/10/2025'")
        sys.exit(1)
    
    session_date = sys.argv[1]
    
    # Path to dashboard
    dashboard_path = Path(__file__).parent.parent / "Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md"
    
    if not dashboard_path.exists():
        print(f"❌ Dashboard not found: {dashboard_path}")
        sys.exit(1)
    
    print(f"📂 Reading session: {session_date}")
    print(f"📁 From: {dashboard_path.name}\n")
    
    # Read session
    session = read_session_from_dashboard(str(dashboard_path), session_date)
    
    if not session:
        print(f"❌ Session not found for date: {session_date}")
        sys.exit(1)
    
    # Display session info
    print("📊 Session Data:")
    print(f"   Date: {session['date']}")
    print(f"   Time: {session['time_start']} to {session['time_end']}")
    print(f"   Facetime: {session['facetime_hours']:.2f} hours")
    print(f"   Remote: {session['remote_hours']:.2f} hours")
    print(f"   Total: {session['total_hours']:.2f} hours")
    print(f"   Invoice Status: {session['invoice_status']}")
    print(f"   Tasks Found: {len(session['tasks'])}\n")
    
    if session['tasks']:
        print("📋 Tasks:")
        for task in session['tasks']:
            print(f"   - {task}")
        print()
    
    # Generate categories
    print("🎯 Auto-Generated Invoice Line Items:")
    line_items = generate_categories_from_session(session)
    for item in line_items:
        print(f"   {item}")
    print()
    
    # Show what categories were detected
    if not session['invoice_line_items']:
        categories = categorize_tasks(session['tasks'])
        print("📦 Categories Detected:")
        for cat in sorted(categories):
            print(f"   - {cat}")

if __name__ == '__main__':
    main()
