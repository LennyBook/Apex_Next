#!/usr/bin/env python3
"""
Integrated Invoice Generator with Line Items

Complete workflow:
1. Analyzes completed tasks from session(s)
2. Generates invoice line items automatically
3. Updates dashboard with line items
4. Creates invoice HTML
5. Opens in browser

This combines the functionality of:
- generate_line_items.py
- generate_invoice_interactive.py
"""

import sys
import re
from pathlib import Path
from datetime import datetime
import subprocess
import time

from task_to_category_mapping import extract_tasks_from_text, categorize_tasks, format_categories_for_invoice
from generate_invoice import InvoiceGenerator
from read_client_profile import get_bronwyn_profile

def extract_session_data(dashboard_file: str, session_date: str):
    """
    Extract session data including tasks, hours, and existing line items.
    
    Returns:
        dict with session info or None if not found
    """
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the session section (match date only, ignore day of week)
    dt = datetime.strptime(session_date, '%d/%m/%Y')
    # Match: #### 📆 [any day name] DD Mon YYYY
    session_header_pattern = rf'####\s*📆\s*\w+\s+{dt.strftime("%d %b %Y")}'
    
    session_match = re.search(session_header_pattern, content)
    if not session_match:
        return None
    
    session_start = session_match.start()
    
    # Find next session
    next_session = re.search(r'\n---\n####\s*📆', content[session_start + 10:])
    if next_session:
        session_end = session_start + 10 + next_session.start()
    else:
        session_end = len(content)
    
    session_text = content[session_start:session_end]
    
    # Extract hours
    facetime_hours = 0.0
    remote_hours = 0.0
    
    # Look for Together: [START] to [END] (or old variations)
    time_line_match = re.search(r'\*\*(Together|Facetime|Client Time|Session Time):\*\*.*?\n', session_text)
    if time_line_match:
        time_line = time_line_match.group(0)
        # Find all time patterns (HH:MM)
        times = re.findall(r'(\d{1,2}:\d{2})', time_line)
        if len(times) >= 2:
            start_time = times[0]
            end_time = times[1]
            
            # Calculate hours
            try:
                start_h, start_m = map(int, start_time.split(':'))
                end_h, end_m = map(int, end_time.split(':'))
                facetime_hours = (end_h * 60 + end_m - start_h * 60 - start_m) / 60
            except:
                pass
    
    # Look for Standalone: [START] to [END] or [HOURS] (or old variations)
    remote_line_match = re.search(r'\*\*(Standalone|Remote|Remote Time|Remote work):\*\*.*?\n', session_text)
    if remote_line_match:
        remote_line = remote_line_match.group(0)
        # Check if it's a time range format [HH:MM] to [HH:MM]
        times = re.findall(r'(\d{1,2}:\d{2})', remote_line)
        if len(times) >= 2:
            # Time range format - calculate hours
            start_time = times[0]
            end_time = times[1]
            try:
                start_h, start_m = map(int, start_time.split(':'))
                end_h, end_m = map(int, end_time.split(':'))
                remote_hours = (end_h * 60 + end_m - start_h * 60 - start_m) / 60
            except:
                pass
        else:
            # Old format - just hours in brackets [X.X]
            remote_num = re.search(r'\[(.*?)\]', remote_line)
            if remote_num:
                remote_content = remote_num.group(1)
                # Find decimal number pattern
                hours_match = re.search(r'(\d+\.?\d*)', remote_content)
                if hours_match:
                    try:
                        remote_hours = float(hours_match.group(1))
                    except:
                        pass
    
    # Extract completed tasks
    tasks = extract_tasks_from_text(session_text)
    
    # Check if line items already exist (real line items, not placeholders)
    line_items_match = re.search(r'\*\*Invoice Line Items:\*\*\s*\n((?:- .+\n)+)', session_text)
    has_line_items = False
    if line_items_match:
        line_items_text = line_items_match.group(1).strip()
        # Check if it's a placeholder (contains [Auto-generated from tasks] or X.X hours)
        is_placeholder = bool(re.search(r'\[Auto-generated from tasks\]|\(X\.X hours\)', line_items_text))
        # Check if it's a real line item (has date and actual hours)
        if not is_placeholder and re.search(r'\d{2}/\d{2}/\d{4}:.*\([0-9.]+\s*hours?\)', line_items_text):
            has_line_items = True
    
    return {
        'tasks': tasks,
        'facetime_hours': facetime_hours,
        'remote_hours': remote_hours,
        'session_text': session_text,
        'session_start': session_start,
        'session_end': session_end,
        'has_line_items': has_line_items,
        'date': session_date
    }

def generate_line_items_for_session(session_date: str, tasks: list, facetime_hours: float, remote_hours: float) -> list:
    """
    Generate line items from tasks and hours.
    
    Returns:
        List of dicts with 'date', 'description', 'hours'
    """
    line_items = []
    
    # Generate Facetime line item if hours > 0
    if facetime_hours > 0:
        categories = categorize_tasks(tasks, max_categories=4)
        categories.discard('Remote Support')
        if not categories:
            categories = {'End-user Support'}
        
        description = format_categories_for_invoice(categories, facetime_hours)
        # Remove the hours part as we'll add it separately
        description = description.rsplit('(', 1)[0].strip()
        
        line_items.append({
            'date': session_date,
            'description': description,
            'hours': facetime_hours
        })
    
    # Generate Remote line item if hours > 0
    if remote_hours > 0:
        remote_categories = categorize_tasks(tasks, max_categories=3)
        # Replace End-user Support with Remote Support
        remote_categories.discard('End-user Support')
        remote_categories.add('Remote Support')
        
        description = format_categories_for_invoice(remote_categories, remote_hours)
        description = description.rsplit('(', 1)[0].strip()
        
        line_items.append({
            'date': session_date,
            'description': description,
            'hours': remote_hours
        })
    
    return line_items

def update_dashboard_line_items(dashboard_file: str, session_date: str, line_items: list):
    """
    Update the dashboard with generated line items.
    """
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the session (match date only, ignore day of week)
    dt = datetime.strptime(session_date, '%d/%m/%Y')
    # Match: #### 📆 [any day name] DD Mon YYYY
    session_header_pattern = rf'####\s*📆\s*\w+\s+{dt.strftime("%d %b %Y")}'
    
    session_match = re.search(session_header_pattern, content)
    if not session_match:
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
        return False
    
    # Build new line items text
    new_line_items_text = '\n'.join([
        f"- {item['date']}: {item['description']} ({item['hours']:.2f} hours)"
        for item in line_items
    ]) + '\n'
    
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
    print("💰 Invoice Generator with Line Items")
    print("=" * 50)
    
    dashboard_file = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md'
    
    while True:
        # Ask for first date
        primary_date = input("\n📅 Enter session date (DD/MM/YYYY or DD/MM or D/MM) or 'q' to quit: ").strip()
        
        # Check for quit
        if primary_date.lower() in ['q', 'quit', 'c', 'close', 'exit']:
            print("\n👋 Cancelled")
            sys.exit(0)
        
        # Normalize date format (handle D/MM or DD/MM)
        if len(primary_date.split('/')) == 2:
            current_year = datetime.now().year
            parts = primary_date.split('/')
            day = parts[0].zfill(2)  # Pad day with leading zero if needed
            month = parts[1].zfill(2)  # Pad month with leading zero if needed
            primary_date = f"{day}/{month}/{current_year}"
            print(f"   → Using: {primary_date}")
        elif len(primary_date.split('/')) == 3:
            # Ensure DD/MM/YYYY format
            parts = primary_date.split('/')
            day = parts[0].zfill(2)
            month = parts[1].zfill(2)
            year = parts[2]
            primary_date = f"{day}/{month}/{year}"
        
        # Validate date format
        try:
            datetime.strptime(primary_date, '%d/%m/%Y')
        except ValueError:
            print("❌ Invalid date format. Please use DD/MM/YYYY or DD/MM")
            continue
        
        # Ask for additional dates
        print("\n🔗 Additional session dates to combine? (press Enter for single invoice)")
        additional_dates = []
        
        while True:
            date = input("   Date (DD/MM/YYYY or DD/MM or D/MM) or Enter to finish: ").strip()
            if not date:
                break
            
            # Check for quit
            if date.lower() in ['q', 'quit', 'c', 'close', 'exit']:
                print("\n👋 Cancelled")
                sys.exit(0)
            
            # Normalize date format
            if len(date.split('/')) == 2:
                current_year = datetime.now().year
                parts = date.split('/')
                day = parts[0].zfill(2)
                month = parts[1].zfill(2)
                date = f"{day}/{month}/{current_year}"
            elif len(date.split('/')) == 3:
                parts = date.split('/')
                day = parts[0].zfill(2)
                month = parts[1].zfill(2)
                year = parts[2]
                date = f"{day}/{month}/{year}"
            
            try:
                datetime.strptime(date, '%d/%m/%Y')
                additional_dates.append(date)
                print(f"   ✅ Added {date}")
            except ValueError:
                print("   ⚠️  Invalid format, try again or press Enter to finish")
        
        # Process all dates (sort chronologically for processing)
        all_dates = [primary_date] + additional_dates
        # Sort dates chronologically (oldest first)
        all_dates_sorted = sorted(all_dates, key=lambda d: datetime.strptime(d, '%d/%m/%Y'))
        all_session_data = []
        all_line_items = []
        
        print(f"\n🔍 Processing sessions...")
        
        # Process sessions in chronological order
        for date in all_dates_sorted:
            session_data = extract_session_data(str(dashboard_file), date)
            
            if not session_data:
                print(f"   ❌ Session not found for {date}")
                continue
            
            all_session_data.append(session_data)
            
            # Check if line items need to be generated
            if not session_data['has_line_items']:
                print(f"   📋 Generating line items for {date}...")
                print(f"      Tasks: {len(session_data['tasks'])}, Facetime: {session_data['facetime_hours']:.2f}h, Remote: {session_data['remote_hours']:.2f}h")
                
                line_items = generate_line_items_for_session(
                    date,
                    session_data['tasks'],
                    session_data['facetime_hours'],
                    session_data['remote_hours']
                )
                
                if line_items:
                    # Show generated line items (preview)
                    for item in line_items:
                        print(f"      • {item['description']} ({item['hours']:.2f}h)")
                    
                    # Update dashboard
                    if update_dashboard_line_items(str(dashboard_file), date, line_items):
                        print(f"      ✅ Dashboard updated")
                        all_line_items.extend(line_items)
                    else:
                        print(f"      ❌ Failed to update dashboard")
                else:
                    print(f"      ⚠️  No line items generated (no hours?)")
            else:
                print(f"   ✅ Line items already exist for {date}")
                # Extract existing line items for invoice
                line_items_match = re.search(r'\*\*Invoice Line Items:\*\*\s*\n((?:- .+\n)+)', session_data['session_text'])
                if line_items_match:
                    for line in line_items_match.group(1).strip().split('\n'):
                        # Parse: - DD/MM/YYYY: Description (X.XX hours)
                        match = re.match(r'-\s*(\d{2}/\d{2}/\d{4}):\s*(.+?)\s*\(([0-9.]+)\s*hours?\)', line)
                        if match:
                            all_line_items.append({
                                'date': match.group(1),
                                'description': match.group(2).strip(),
                                'hours': float(match.group(3))
                            })
        
        if not all_line_items:
            print("\n❌ No invoice line items available")
            continue
        
        # Sort line items by date (oldest to newest)
        all_line_items.sort(key=lambda x: datetime.strptime(x['date'], '%d/%m/%Y'))
        
        # Show invoice summary
        total_hours = sum(item['hours'] for item in all_line_items)
        print(f"\n📊 Invoice Summary:")
        for item in all_line_items:
            print(f"   {item['date']}: {item['description']} ({item['hours']:.2f}h)")
        print(f"   \n   Total hours: {total_hours:.2f}")
        print(f"   Total amount: ${total_hours * 110:,.2f} AUD")
        
        # Confirm invoice generation
        confirm = input("\n✅ Generate invoice? (Enter to continue, c to cancel): ").strip().lower()
        if confirm in ['c', 'cancel', 'n', 'no', 'q', 'quit']:
            print("❌ Cancelled")
            continue
        
        # Generate invoice
        print("\n📄 Generating invoice...")
        
        generator = InvoiceGenerator()
        client_info = get_bronwyn_profile()
        
        # Use the latest (most recent) date as invoice date
        dates = [datetime.strptime(item['date'], '%d/%m/%Y') for item in all_line_items]
        latest_date = max(dates)
        invoice_date = latest_date.strftime('%d/%m/%Y')
        
        # Generate HTML
        html = generator.create_invoice(
            client_info=client_info,
            line_items=all_line_items,
            invoice_date=invoice_date
        )
        
        # Save to file in "To Send" folder
        invoices_dir = Path(__file__).parent.parent / 'Invoices' / 'Outstanding Invoices' / 'To Send'
        invoices_dir.mkdir(parents=True, exist_ok=True)
        
        # Use client name in filename
        client_name = client_info['name'].replace(' ', '_')
        output_file = invoices_dir / f'{client_name}_{invoice_date.replace("/", "")}.html'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"\n✅ Invoice generated: {output_file.name}")
        print(f"   Invoice #: BF{invoice_date.replace('/', '')}")
        print(f"   Date: {invoice_date}")
        
        # Generate PDF filename
        pdf_file = output_file.with_suffix('.pdf')
        
        # Open in Safari for preview
        subprocess.Popen(['open', '-a', 'Safari', str(output_file)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"\n🌐 Opening in Safari for preview...")
        
        # Wait for Safari to load, then print to PDF
        time.sleep(1.5)
        
        # AppleScript to print Safari page to PDF
        applescript = f'''
        tell application "Safari"
            activate
            delay 0.5
        end tell
        
        tell application "System Events"
            keystroke "p" using command down
            delay 1
            keystroke "p" using {{command down, shift down}}
            delay 0.5
            keystroke "g" using {{command down, shift down}}
            delay 0.5
            keystroke "{pdf_file.parent}"
            delay 0.3
            keystroke return
            delay 0.3
            keystroke "{pdf_file.name}"
            delay 0.3
            keystroke return
            delay 0.5
            keystroke return
        end tell
        '''
        
        try:
            subprocess.run(['osascript', '-e', applescript], 
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
            print(f"📄 PDF saved: {pdf_file.name}")
        except:
            print(f"⚠️  Could not auto-generate PDF. Print manually from Safari: Cmd+P")
        
        # Bring Terminal back to focus
        time.sleep(0.5)
        subprocess.run(['osascript', '-e', 'tell application "Terminal" to activate'], 
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Ask to continue
        next_action = input("\n📋 (N)ew invoice, (C)lose, or Enter to close? ").strip().lower()
        if next_action in ['c', 'q', 'close', 'quit', '']:
            print("\n👋 Done!")
            sys.exit(0)

if __name__ == '__main__':
    main()
