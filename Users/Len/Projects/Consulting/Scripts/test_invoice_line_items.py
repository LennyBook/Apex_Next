#!/usr/bin/env python3
"""
Test invoice generation with line items from session
Extracts invoice line items from Bronwyn's dashboard and generates invoice
"""

import re
import sys
from pathlib import Path
from generate_invoice import InvoiceGenerator

def extract_invoice_line_items(dashboard_file):
    """Extract invoice line items from dashboard sessions"""
    
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    line_items = []
    
    # Find all sessions with "Invoice: Not Created"
    # Pattern: Session header -> Invoice Line Items section
    sessions = re.finditer(
        r'#### 📆 ([^\n]+)\n'  # Session date header
        r'.*?'  # Everything until Invoice Line Items
        r'\*\*Invoice Line Items:\*\*\n'  # Invoice Line Items header
        r'(.*?)'  # The actual line items
        r'(?=\n\*\*Tasks:\*\*|\Z)',  # Stop at Tasks section or end
        content,
        re.DOTALL
    )
    
    for session_match in sessions:
        session_date = session_match.group(1)
        line_items_text = session_match.group(2)
        
        print(f"\n📅 Found session: {session_date}")
        print(f"Line items text:\n{line_items_text}")
        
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
            
            print(f"  ✓ {date}: {description} ({hours} hours)")
    
    return line_items

def main():
    """Test invoice generation with line items"""
    
    # Path to Bronwyn's dashboard
    dashboard_file = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md'
    
    print("🔍 Extracting invoice line items from dashboard...")
    print(f"File: {dashboard_file}")
    
    # Extract line items
    line_items = extract_invoice_line_items(dashboard_file)
    
    if not line_items:
        print("\n❌ No invoice line items found!")
        print("\nMake sure sessions have this format:")
        print("**Invoice Line Items:**")
        print("- DD/MM/YYYY: Description (X.X hours)")
        sys.exit(1)
    
    print(f"\n✅ Found {len(line_items)} line items")
    print(f"Total hours: {sum(item['hours'] for item in line_items):.1f}")
    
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
    
    # Use last date from line items as invoice date
    invoice_date = line_items[-1]['date']
    
    # Generate HTML
    html = generator.create_invoice(
        client_info=client_info,
        line_items=line_items,
        invoice_date=invoice_date
    )
    
    # Save to file
    output_file = Path(__file__).parent / f'test_invoice_line_items_{invoice_date.replace("/", "")}.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ Invoice generated: {output_file}")
    print(f"\n📊 Invoice details:")
    print(f"   Invoice #: BF{invoice_date.replace('/', '')}")
    print(f"   Date: {invoice_date}")
    print(f"   Line items: {len(line_items)}")
    print(f"   Total hours: {sum(item['hours'] for item in line_items):.1f}")
    print(f"   Total amount: ${sum(item['hours'] for item in line_items) * 110:,.2f} AUD")
    print(f"\n🌐 Open in browser to view/print to PDF")

if __name__ == '__main__':
    main()
