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
import subprocess

def main():
    print("🎯 Interactive Invoice Generator")
    print("=" * 50)
    
    while True:
        # Ask for primary date
        primary_date = input("\n📅 Enter invoice date (DD/MM/YYYY or DD/MM): ").strip()
        
        # Add current year if only DD/MM provided
        if len(primary_date.split('/')) == 2:
            current_year = datetime.now().year
            primary_date = f"{primary_date}/{current_year}"
            print(f"   → Using: {primary_date}")
        
        # Validate date format
        try:
            datetime.strptime(primary_date, '%d/%m/%Y')
        except ValueError:
            print("❌ Invalid date format. Please use DD/MM/YYYY or DD/MM")
            continue
        
        # Ask for additional dates (empty = single invoice)
        print("\n🔗 Additional session dates to combine? (press Enter for single invoice)")
        additional_dates = []
    
        while True:
            date = input("   Date (DD/MM/YYYY or DD/MM) or Enter to finish: ").strip()
            if not date:
                break
            
            # Add current year if only DD/MM provided
            if len(date.split('/')) == 2:
                current_year = datetime.now().year
                date = f"{date}/{current_year}"
            
            try:
                datetime.strptime(date, '%d/%m/%Y')
                additional_dates.append(date)
                print(f"   ✅ Added {date}")
            except ValueError:
                print("   ⚠️  Invalid format, try again or press Enter to finish")
        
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
            continue
    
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
            continue
    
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
        
        # Open in browser (background, keep Terminal focus)
        subprocess.Popen(['open', str(output_file)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"\n🌐 Opening in browser...")
        
        # Bring Terminal back to focus after brief delay
        import time
        time.sleep(0.5)
        subprocess.run(['osascript', '-e', 'tell application "Terminal" to activate'], 
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Ask to continue
        next_action = input("\n📋 (N)ew invoice or (C)lose? ").strip().lower()
        if next_action == 'c' or next_action == 'q':
            print("\n👋 Done!")
            sys.exit(0)

if __name__ == '__main__':
    main()
