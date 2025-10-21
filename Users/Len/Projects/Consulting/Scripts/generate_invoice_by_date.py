#!/usr/bin/env python3
"""
Generate invoice for a specific session date
Usage: python3 generate_invoice_by_date.py DD/MM/YYYY
"""

import re
import sys
from pathlib import Path
from generate_invoice import InvoiceGenerator

def extract_session_line_items(dashboard_file, target_date):
    """Extract invoice line items for a specific session date"""
    
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the specific session
    # Pattern: Session with target date -> Invoice Line Items section
    # More flexible pattern to handle various date formats in header
    session_pattern = rf'#### 📆 [^\n]*{target_date.replace("/", "/")}[^\n]*\n.*?\*\*Invoice Line Items:\*\*\n(.*?)(?=\n\*\*Tasks:\*\*|\Z)'
    
    session_match = re.search(session_pattern, content, re.DOTALL)
    
    # If not found, try simpler pattern
    if not session_match:
        # Just look for the date in format "DD Oct YYYY" or "DD/10/YYYY"
        day, month, year = target_date.split('/')
        month_name = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][int(month)-1]
        alt_pattern = rf'#### 📆 [^\n]*{day}[^\n]*{month_name}[^\n]*{year}[^\n]*\n.*?\*\*Invoice Line Items:\*\*\n(.*?)(?=\n\*\*Tasks:\*\*|\Z)'
        session_match = re.search(alt_pattern, content, re.DOTALL)
    
    if not session_match:
        return None
    
    line_items_text = session_match.group(1)
    line_items = []
    
    # Extract individual line items
    # Format: - DD/MM/YYYY: Description (X.X hours)
    lines = re.finditer(
        r'- (\d{2}/\d{2}/\d{4}): (.+?) \((\d+\.?\d*) hours?\)',
        line_items_text
    )
    
    for line_match in lines:
        date = line_match.group(1)
        description = line_match.group(2)
        hours = float(line_match.group(3))
        
        line_items.append({
            'date': date,
            'description': description,
            'hours': hours
        })
    
    return line_items

def main():
    """Generate invoice for specific session date"""
    
    if len(sys.argv) < 2:
        print("Usage: python3 generate_invoice_by_date.py DD/MM/YYYY")
        print("\nExample:")
        print("  python3 generate_invoice_by_date.py 13/10/2025")
        print("  python3 generate_invoice_by_date.py 20/10/2025")
        sys.exit(1)
    
    target_date = sys.argv[1]
    
    # Path to Bronwyn's dashboard
    dashboard_file = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md'
    
    print(f"🔍 Extracting invoice line items for {target_date}...")
    
    # Extract line items for this session
    line_items = extract_session_line_items(dashboard_file, target_date)
    
    if not line_items:
        print(f"\n❌ No session found for {target_date}")
        print("\nMake sure the session exists with format:")
        print(f"#### 📆 ... {target_date}")
        print("**Invoice Line Items:**")
        print("- DD/MM/YYYY: Description (X.X hours)")
        sys.exit(1)
    
    print(f"✅ Found {len(line_items)} line items for {target_date}")
    for item in line_items:
        print(f"  • {item['date']}: {item['description'][:60]}... ({item['hours']} hours)")
    
    print(f"\nTotal hours: {sum(item['hours'] for item in line_items):.2f}")
    
    # Generate invoice
    print("\n📄 Generating invoice...")
    
    generator = InvoiceGenerator()
    
    # Client info for Bronwyn
    client_info = {
        'name': 'Bronwyn Fitzpatrick',
        'address': [
            '12/1 Milson Road',
            'Cremorne Point NSW 2090'
        ],
        'phone': '9953 7348',
        'mobile': '0411 033 264',
        'email': 'bronwyn.fitzpatrick@optusnet.com.au',
        'invoice_prefix': 'BF'
    }
    
    # Use the latest date from line items as invoice date (for combined invoices)
    from datetime import datetime
    dates = [datetime.strptime(item['date'], '%d/%m/%Y') for item in line_items]
    latest_date = max(dates)
    invoice_date = latest_date.strftime('%d/%m/%Y')
    
    # Generate HTML
    html = generator.create_invoice(
        client_info=client_info,
        line_items=line_items,
        invoice_date=invoice_date
    )
    
    # Save to file (use invoice date, not target date)
    output_file = Path(__file__).parent / f'invoice_BF{invoice_date.replace("/", "")}.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ Invoice generated: {output_file.name}")
    print(f"\n📊 Invoice details:")
    print(f"   Invoice #: BF{invoice_date.replace('/', '')}")
    print(f"   Date: {invoice_date}")
    print(f"   Line items: {len(line_items)}")
    print(f"   Total hours: {sum(item['hours'] for item in line_items):.2f}")
    print(f"   Total amount: ${sum(item['hours'] for item in line_items) * 110:,.2f} AUD")
    print(f"\n🌐 Opening in browser...")
    
    # Open in browser
    import subprocess
    subprocess.run(['open', str(output_file)])

if __name__ == '__main__':
    main()
