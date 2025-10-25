#!/usr/bin/env python3
"""
Quick wrapper to generate invoice for Elizabeth Calnan.
Testing multi-client invoice workflow.
"""

import sys
from pathlib import Path

# Override Bronwyn hardcoding temporarily
dashboard_file = Path(__file__).parent.parent / 'Clients/Elizabeth_Calnan/Elizabeth_Calnan.md'
profile_file = Path(__file__).parent.parent / 'Clients/Elizabeth_Calnan/Elizabeth_Calnan_Profile.md'

# Verify files exist
if not dashboard_file.exists():
    print(f"❌ Dashboard file not found: {dashboard_file}")
    sys.exit(1)

if not profile_file.exists():
    print(f"❌ Profile file not found: {profile_file}")
    sys.exit(1)

print(f"✓ Dashboard: {dashboard_file}")
print(f"✓ Profile: {profile_file}")
print("\n📝 For Elizabeth, use date: 21/10/2025")
print("   (and leave additional dates blank)")
print("\nStarting invoice generator...\n")

# Monkey-patch the generate script
original_import = __builtins__.__import__

def custom_import(name, *args, **kwargs):
    mod = original_import(name, *args, **kwargs)
    return mod

# Now run the generator but with patched paths
import generate_invoice_with_line_items

# Patch before main()
original_main = generate_invoice_with_line_items.main

def patched_main():
    # Temporarily override the hardcoded Bronwyn path
    generate_invoice_with_line_items.dashboard_file = str(dashboard_file)

    # Call original with modified state
    # Since it's interactive and sets dashboard_file in main(), we need to hack it
    print("Opening Elizabeth's dashboard...\n")

    # Just call main but accept it will still prompt for client
    # Actually, let's directly call the generator logic with Elizabeth's data
    from read_client_profile import read_client_profile
    from task_to_category_mapping import extract_tasks_from_text, categorize_tasks, format_categories_for_invoice
    from generate_invoice import InvoiceGenerator
    from datetime import datetime
    import time
    from platform_utils import html_to_pdf, open_file

    print("💰 Invoice Generator for Elizabeth Calnan")
    print("=" * 50)

    # Use Elizabeth's data
    session_date = "21/10/2025"
    print(f"\n✓ Using session date: {session_date}")

    # Read Elizabeth's session data
    print("\n📖 Reading Elizabeth's dashboard...")
    with open(dashboard_file, 'r') as f:
        dashboard_content = f.read()

    # Read profile
    print("📋 Reading Elizabeth's profile...")
    client_info = read_client_profile(str(profile_file))
    print(f"   Name: {client_info['name']}")
    print(f"   Email: {client_info['email']}")
    print(f"   Rate: ${client_info['rate']}")

    # Extract hours from dashboard (it's already formatted correctly)
    import re
    dt = datetime.strptime(session_date, '%d/%m/%Y')
    session_header_pattern = rf'####\s*📆\s*\w+\s+{dt.strftime("%d %b %Y")}'

    session_match = re.search(session_header_pattern, dashboard_content)
    if not session_match:
        print(f"❌ Could not find session for {session_date}")
        sys.exit(1)

    print(f"✓ Found session for {session_date}")

    # Extract session section
    session_start = session_match.start()
    next_session = re.search(r'\n---\n####\s*📆', dashboard_content[session_start + 10:])
    if next_session:
        session_end = session_start + 10 + next_session.start()
    else:
        session_end = len(dashboard_content)

    session_text = dashboard_content[session_start:session_end]

    # Extract hours from the session (Elizabeth has: Remote: 1.25 hours, Call: ~2.6 hours)
    hours_match = re.search(r'\*\*Total:\*\*\s*([\d.]+)\s*hours', session_text)
    if hours_match:
        total_hours = float(hours_match.group(1))
        print(f"✓ Found total hours: {total_hours}")
    else:
        print("❌ Could not extract hours from session")
        sys.exit(1)

    # Extract line items from session
    line_items_match = re.search(r'\*\*Line Items:\*\*\s*\n((?:- .+\n)*)', session_text)
    if line_items_match:
        line_items_text = line_items_match.group(1).strip()
        print(f"\n✓ Line items:\n{line_items_text}")
    else:
        print("❌ Could not find line items in session")
        sys.exit(1)

    # Calculate amount
    amount = total_hours * client_info['rate']

    # Generate invoice
    print(f"\n💰 Generating invoice:")
    print(f"   Hours: {total_hours}")
    print(f"   Rate: ${client_info['rate']}")
    print(f"   Amount: ${amount:.2f}")

    # Create invoice HTML
    generator = InvoiceGenerator(
        client_name=client_info['name'],
        client_email=client_info['email'],
        rate=client_info['rate']
    )

    # Format date for invoice
    date_obj = datetime.strptime(session_date, '%d/%m/%Y')

    # Parse line items for invoice
    line_items = []
    for line in line_items_text.split('\n'):
        if line.startswith('- '):
            # Format: "- date: description (X.X hours)"
            match = re.search(r'-\s+([^:]+):\s+(.+?)\s+\(([0-9.]+)\s+hours?\)', line)
            if match:
                line_items.append({
                    'date': match.group(1).strip(),
                    'description': match.group(2).strip(),
                    'hours': float(match.group(3))
                })

    if not line_items:
        print(f"\n⚠️ Could not parse line items, using simple format")
        line_items = [{
            'date': session_date,
            'description': f'Consulting services',
            'hours': total_hours
        }]

    # Generate HTML
    html = generator.generate(
        invoice_number=f"{client_info['invoice_prefix']}_{date_obj.strftime('%d%m%Y')}",
        invoice_date=date_obj,
        due_date=None,
        line_items=line_items,
        notes=f"Services provided on {session_date}"
    )

    # Save HTML
    invoices_dir = Path(__file__).parent.parent / 'Invoices/Outstanding/To Send'
    invoices_dir.mkdir(parents=True, exist_ok=True)

    invoice_filename = f"{client_info['invoice_prefix']}_{date_obj.strftime('%d%m%Y')}"
    html_path = invoices_dir / f"{invoice_filename}.html"

    with open(html_path, 'w') as f:
        f.write(html)

    print(f"\n✓ HTML saved: {html_path}")

    # Generate PDF
    pdf_path = invoices_dir / f"{invoice_filename}.pdf"
    print(f"\n🔄 Converting to PDF...")
    html_to_pdf(str(html_path), str(pdf_path))

    if pdf_path.exists():
        print(f"✓ PDF saved: {pdf_path}")
    else:
        print(f"⚠️ PDF conversion may have failed")

    # Open PDF
    print(f"\n📂 Opening PDF...")
    open_file(str(pdf_path))

    print(f"\n✅ Invoice {invoice_filename} created successfully!")
    print(f"   Files: {invoices_dir}/")

# Run
patched_main()
