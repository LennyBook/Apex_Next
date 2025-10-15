#!/usr/bin/env python3
"""
Standalone Invoice Generator - No AI Required
Reads client task file, generates invoice automatically
"""

import re
import sys
from pathlib import Path
from datetime import datetime

# Add Scripts directory to path
sys.path.append(str(Path(__file__).parent))
from generate_invoice import InvoiceGenerator


def extract_client_info_from_task_file(task_file_path):
    """Extract client contact information from task file header"""
    
    with open(task_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    client_info = {
        'name': '',
        'address': [],
        'email': '',
        'phone': '',
        'mobile': '',
        'invoice_prefix': ''
    }
    
    # Extract name from title (handles both "# Name" and "# 👤 Name" formats)
    name_match = re.search(r'^#\s+(?:👤\s+)?([A-Za-z]+\s+[A-Za-z]+)', content, re.MULTILINE)
    if name_match:
        client_info['name'] = name_match.group(1).strip()
    
    # Extract from Client Card section (new compact format)
    client_section = re.search(r'## 👤 Client (?:Card|Information)(.*?)(?=\n##|\Z)', content, re.DOTALL)
    if client_section:
        section_text = client_section.group(1)
        
        # New format: email and phone on one line with emojis
        # Format: 📧 email@example.com | 📱 0409 600 701
        compact_match = re.search(r'📧\s+([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})\s+\|\s+📱\s+([\d\s]+)', section_text)
        if compact_match:
            client_info['email'] = compact_match.group(1).strip()
            client_info['mobile'] = compact_match.group(2).strip()
        else:
            # Old format: separate lines with **bold**
            # Extract address
            address_match = re.search(r'\*\*Address:\*\* (.+)', section_text)
            if address_match:
                address_parts = [p.strip() for p in address_match.group(1).split(',')]
                client_info['address'] = address_parts
            
            # Extract mobile
            mobile_match = re.search(r'\*\*Mobile:\*\* (.+)', section_text)
            if mobile_match:
                client_info['mobile'] = mobile_match.group(1).strip()
            
            # Extract home phone
            home_match = re.search(r'\*\*Home:\*\* (.+)', section_text)
            if home_match:
                client_info['phone'] = home_match.group(1).strip()
            
            # Extract email
            email_match = re.search(r'\*\*Email:\*\* ([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', section_text)
            if email_match:
                client_info['email'] = email_match.group(1)
    
    # If no address found in client file, try to load from profile
    if not client_info['address']:
        profile_path = Path(task_file_path).parent / "👤 Bronwyn_Profile.md"
        if profile_path.exists():
            with open(profile_path, 'r', encoding='utf-8') as f:
                profile_content = f.read()
            
            # Extract address from profile
            address_match = re.search(r'\*\*Address:\*\*\s+(.+?)(?:\n|$)', profile_content)
            if address_match:
                address_text = address_match.group(1).strip()
                # Handle multi-line addresses
                if '\n' in address_text:
                    client_info['address'] = [line.strip() for line in address_text.split('\n') if line.strip()]
                else:
                    client_info['address'] = [address_text]
    
    # Hardcode Bronwyn's address if still not found (fallback)
    if not client_info['address'] and 'Bronwyn' in client_info['name']:
        client_info['address'] = [
            'The Manners of Mosman (Kanangra)',
            'Unit 28, 6 Hale Road',
            'Mosman, NSW 2088'
        ]
    
    # Extract invoice prefix from client name
    name_parts = client_info['name'].split()
    if len(name_parts) >= 2:
        client_info['invoice_prefix'] = ''.join([p[0].upper() for p in name_parts[:2]])
    
    return client_info


def extract_unbilled_sessions(task_file_path):
    """Extract sessions with 'Invoice Status: Not Created' from task file"""
    
    with open(task_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    unbilled_sessions = []
    
    # New format: ### Session: Monday 13/10/2025
    # Old format: ### Week of 13/10/2025 followed by **Session:** 13/10/2025
    
    # Try new format first (handles both "### Session:" and "### 📆 Session:")
    new_pattern = r'###\s+(?:📆\s+)?Session:?\s+(?:[A-Za-z]+\s+)?(\d{2}/\d{2}/\d{4})\s*.*?\n\*\*Time:\*\*\s*(.+?)\n.*?\*\*Invoice:\*\*\s*(Not Created|Created|Sent|Paid)'
    matches = list(re.finditer(new_pattern, content, re.DOTALL | re.MULTILINE))
    
    if not matches:
        # Fall back to old format
        old_pattern = r'###\s+(?:Week of |Monday |Friday |Tuesday |Wednesday |Thursday |)\s*(\d{2}/\d{2}/\d{4})\s*\n\*\*Session:\*\*\s*(\d{2}/\d{2}/\d{4})\s*\n\*\*Time:\*\*\s*(.+?)\n.*?\*\*Invoice Status:\*\*\s*(Not Created|Created|Sent|Paid)'
        matches = re.finditer(old_pattern, content, re.DOTALL | re.MULTILINE)
        
        for match in matches:
            session_date = match.group(2)
            time_info = match.group(3)
            status = match.group(4)
            
            if status == 'Not Created':
                # Extract total hours
                hours_match = re.search(r'Total\s*=\s*([\d.]+)\s*hours', time_info)
                if hours_match:
                    hours = float(hours_match.group(1))
                    
                    unbilled_sessions.append({
                        'date': session_date,
                        'hours': hours,
                        'description': 'Technical Support Session'
                    })
    else:
        # Process new format matches
        for match in matches:
            session_date = match.group(1)
            time_info = match.group(2)
            status = match.group(3)
            
            if status == 'Not Created':
                # Extract total hours
                hours_match = re.search(r'Total\s*=\s*([\d.]+)\s*hours', time_info)
                if hours_match:
                    hours = float(hours_match.group(1))
                    
                    unbilled_sessions.append({
                        'date': session_date,
                        'hours': hours,
                        'description': 'Technical Support Session'
                    })
    
    return unbilled_sessions


def determine_invoice_date(sessions):
    """Determine invoice date (last session date)"""
    if not sessions:
        return datetime.now().strftime('%d/%m/%Y')
    
    # Parse dates and find the latest
    dates = []
    for session in sessions:
        dt = datetime.strptime(session['date'], '%d/%m/%Y')
        dates.append(dt)
    
    latest_date = max(dates)
    return latest_date.strftime('%d/%m/%Y')


def update_task_file_with_invoice(task_file_path, invoice_number, sessions):
    """Update task file to mark sessions as invoiced"""
    
    with open(task_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # For each session, update status
    for session in sessions:
        session_date = session['date']
        
        # Find the session block and update status
        pattern = rf'(\*\*Session:\*\*\s*{re.escape(session_date)}\s*\n.*?\*\*Invoice Status:\*\*\s*)Not Created'
        replacement = rf'\1Created\n**Invoice Number:** {invoice_number}'
        
        content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    
    # Write back
    with open(task_file_path, 'w', encoding='utf-8') as f:
        f.write(content)


def main():
    """Main function"""
    
    if len(sys.argv) < 2:
        print("Usage: python3 generate_invoice_auto.py <task_file_path>")
        print("\nExample:")
        print("  python3 generate_invoice_auto.py ../Clients/Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025.md")
        sys.exit(1)
    
    task_file_path = sys.argv[1]
    
    if not Path(task_file_path).exists():
        print(f"Error: Task file not found: {task_file_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("AUTOMATIC INVOICE GENERATION")
    print("=" * 60)
    print()
    
    # Extract client info
    print("📋 Extracting client information...")
    client_info = extract_client_info_from_task_file(task_file_path)
    print(f"   Client: {client_info['name']}")
    print(f"   Email: {client_info['email']}")
    print(f"   Address: {', '.join(client_info['address'])}")
    print()
    
    # Extract unbilled sessions
    print("🔍 Finding unbilled sessions...")
    sessions = extract_unbilled_sessions(task_file_path)
    
    if not sessions:
        print("   ⚠️  No unbilled sessions found.")
        print("   All sessions are already invoiced or paid.")
        sys.exit(0)
    
    print(f"   Found {len(sessions)} unbilled session(s):")
    total_hours = 0
    for session in sessions:
        print(f"   - {session['date']}: {session['hours']} hours")
        total_hours += session['hours']
    print(f"   Total: {total_hours} hours")
    print()
    
    # Determine invoice date
    invoice_date = determine_invoice_date(sessions)
    print(f"📅 Invoice date: {invoice_date}")
    print()
    
    # Generate invoice
    print("💰 Generating invoice...")
    generator = InvoiceGenerator()
    
    line_items = [
        {
            'date': session['date'],
            'description': session['description'],
            'hours': session['hours']
        }
        for session in sessions
    ]
    
    html = generator.create_invoice(client_info, line_items, invoice_date=invoice_date)
    
    # Generate invoice number
    invoice_number = generator.generate_invoice_number(
        client_info['name'],
        invoice_date,
        client_info['invoice_prefix']
    )
    
    # Save invoice
    invoice_dir = Path(__file__).parent.parent / 'Invoices'
    invoice_dir.mkdir(exist_ok=True)
    invoice_file = invoice_dir / f'{invoice_number}.html'
    
    with open(invoice_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"   ✅ Invoice saved: {invoice_file}")
    print()
    
    # Update task file
    print("📝 Updating task file...")
    update_task_file_with_invoice(task_file_path, invoice_number, sessions)
    print("   ✅ Task file updated (Invoice Status: Created)")
    print()
    
    # Calculate total
    rate = 110
    total_amount = total_hours * rate
    print("=" * 60)
    print(f"Invoice {invoice_number}")
    print(f"Total: {total_hours} hours × ${rate} AUD = ${total_amount:.2f} AUD")
    print("=" * 60)
    print()
    print("✅ Invoice generation complete!")
    print()
    print("Next steps:")
    print("1. Open invoice in browser to review")
    print("2. Print to PDF (⌘+P, Margins: None)")
    print("3. Email PDF to client")
    print("4. Update task file with 'Invoice Sent' date")
    print()
    
    # Open in browser
    import subprocess
    subprocess.run(['open', str(invoice_file)])


if __name__ == '__main__':
    main()
