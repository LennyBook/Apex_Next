#!/usr/bin/env python3
"""
Interactive invoice generator
Prompts for date(s) and generates invoice accordingly
"""

import sys
from pathlib import Path
from generate_invoice_by_date import extract_session_line_items
from generate_invoice import InvoiceGenerator
from read_client_profile import get_bronwyn_profile
from datetime import datetime

def main():
    print("🎯 Interactive Invoice Generator")
    print("=" * 50)
    
    # Ask for primary date
    primary_date = input("\n📅 Enter invoice date (DD/MM/YYYY): ").strip()
    
    # Validate date format
    try:
        datetime.strptime(primary_date, '%d/%m/%Y')
    except ValueError:
        print("❌ Invalid date format. Please use DD/MM/YYYY")
        sys.exit(1)
    
    # Ask if combining with other dates
    combine = input("\n🔗 Combine with other session dates? (y/n): ").strip().lower()
    
    # Default to 'n' if empty
    if not combine:
        combine = 'n'
    
    additional_dates = []
    if combine == 'y':
        print("\n📝 Enter additional dates (one per line, empty line to finish):")
        while True:
            date = input("   Date (DD/MM/YYYY): ").strip()
            if not date:
                break
            try:
                datetime.strptime(date, '%d/%m/%Y')
                additional_dates.append(date)
            except ValueError:
                print("   ⚠️  Invalid format, skipping...")
    
    # Dashboard file
    dashboard_file = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md'
    
    # Extract line items for all dates
    all_dates = [primary_date] + additional_dates
    all_line_items = []
    
    print(f"\n🔍 Extracting invoice line items...")
    for date in all_dates:
        line_items = extract_session_line_items(str(dashboard_file), date)
        if line_items:
            print(f"   ✅ Found {len(line_items)} line item(s) for {date}")
            all_line_items.extend(line_items)
        else:
            print(f"   ⚠️  No line items found for {date}")
    
    if not all_line_items:
        print("\n❌ No invoice line items found for any of the specified dates")
        sys.exit(1)
    
    # Show summary
    total_hours = sum(item['hours'] for item in all_line_items)
    print(f"\n📊 Invoice Summary:")
    print(f"   Total line items: {len(all_line_items)}")
    print(f"   Total hours: {total_hours:.2f}")
    print(f"   Total amount: ${total_hours * 110:,.2f} AUD")
    
    # Confirm
    confirm = input("\n✅ Generate invoice? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ Cancelled")
        sys.exit(0)
    
    # Generate invoice
    print("\n📄 Generating invoice...")
    
    generator = InvoiceGenerator()
    client_info = get_bronwyn_profile()
    
    # Use the latest date from line items as invoice date
    dates = [datetime.strptime(item['date'], '%d/%m/%Y') for item in all_line_items]
    latest_date = max(dates)
    invoice_date = latest_date.strftime('%d/%m/%Y')
    
    # Generate HTML
    html = generator.create_invoice(
        client_info=client_info,
        line_items=all_line_items,
        invoice_date=invoice_date
    )
    
    # Save to file
    output_file = Path(__file__).parent / f'invoice_BF{invoice_date.replace("/", "")}.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ Invoice generated: {output_file.name}")
    print(f"   Invoice #: BF{invoice_date.replace('/', '')}")
    print(f"   Date: {invoice_date}")
    
    # Open in browser
    import subprocess
    subprocess.run(['open', str(output_file)])
    print(f"\n🌐 Opening in browser...")

if __name__ == '__main__':
    main()
