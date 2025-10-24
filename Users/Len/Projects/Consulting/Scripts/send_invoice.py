#!/usr/bin/env python3
"""
Send Invoice via Mail.app

Workflow:
1. Locate PDF invoice in Outstanding/To Send/
2. Read client profile for email address
3. Load email template
4. Substitute variables
5. Open Mail.app with pre-filled email + PDF attachment
6. After sending, move PDF to Sent/ folder
7. Update dashboard checkbox
8. Commit to git

Usage:
    python3 send_invoice.py BF20102025
    python3 send_invoice.py  (prompts for invoice number)
"""

import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
import re

def find_invoice(invoice_number):
    """Find invoice PDF in Outstanding/To Send/ folder"""
    invoices_dir = Path(__file__).parent.parent / 'Invoices' / 'Outstanding' / 'To Send'

    # Look for matching PDF
    pdf_file = invoices_dir / f'{invoice_number}.pdf'
    html_file = invoices_dir / f'{invoice_number}.html'

    if not pdf_file.exists():
        print(f"❌ Invoice not found: {pdf_file}")
        print(f"\n📁 Looking in: {invoices_dir}")
        if invoices_dir.exists():
            files = list(invoices_dir.glob('*.pdf'))
            if files:
                print(f"\n📄 Available invoices:")
                for f in sorted(files):
                    print(f"   • {f.stem}")
        return None, None

    return pdf_file, html_file

def extract_client_from_invoice(invoice_number):
    """Extract client name from invoice number (e.g., BF20102025 -> Bronwyn Fitzpatrick)"""
    client_mapping = {
        'BF': 'Bronwyn Fitzpatrick',
        'TB': 'Tim Boyce',
        'EC': 'Elizabeth Calnan',
        'JH': 'Jennifer Hole',
        'AH': 'Alison Hickey',
    }

    # Get initials from invoice number
    initials = invoice_number.split('_')[0] if '_' in invoice_number else invoice_number[:2]

    return client_mapping.get(initials, None)

def get_client_email(client_name):
    """Read client email from profile file"""
    clients_dir = Path(__file__).parent.parent / 'Clients'

    # Try to find profile file
    profile_files = list(clients_dir.glob(f'*{client_name.split()[0]}*/*Profile*.md'))

    if not profile_files:
        # Try exact folder match
        for client_folder in clients_dir.iterdir():
            if client_folder.is_dir() and client_name.replace(' ', '_') in str(client_folder):
                profile_file = client_folder / f'{client_name.replace(" ", "_")}_Profile.md'
                if profile_file.exists():
                    profile_files = [profile_file]
                    break

    if not profile_files:
        print(f"❌ Profile not found for {client_name}")
        return None

    profile_file = profile_files[0]

    # Extract email from profile
    try:
        with open(profile_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Look for email pattern
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', content)
        if email_match:
            return email_match.group(0)
    except Exception as e:
        print(f"⚠️  Error reading profile: {e}")

    return None

def load_email_template():
    """Load email template HTML"""
    template_file = Path(__file__).parent.parent / 'Templates' / 'invoice_email_template.html'

    if not template_file.exists():
        print(f"❌ Email template not found: {template_file}")
        return None

    try:
        with open(template_file, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"❌ Error reading template: {e}")
        return None

def extract_invoice_details(pdf_file):
    """Extract invoice details from filename and PDF metadata"""
    filename = pdf_file.stem  # e.g., 'BF20102025'

    # Parse filename: {INITIALS}{DDMMYYYY}
    if len(filename) >= 10:
        try:
            date_part = filename[-8:]  # Last 8 chars: DDMMYYYY
            day = date_part[0:2]
            month = date_part[2:4]
            year = date_part[4:8]
            invoice_date = f"{day}/{month}/{year}"
            invoice_number = filename
        except:
            invoice_date = datetime.now().strftime('%d/%m/%Y')
            invoice_number = filename
    else:
        invoice_date = datetime.now().strftime('%d/%m/%Y')
        invoice_number = filename

    return {
        'invoice_number': invoice_number,
        'invoice_date': invoice_date,
        'filename': pdf_file.name
    }

def generate_email_from_template(template, client_name, client_email, invoice_details):
    """Substitute variables into email template"""
    email = template

    # TODO: Extract amount and hours from PDF - for now use placeholders
    amount = "TBD"  # Would need to parse PDF
    hours = "TBD"   # Would need to parse PDF

    substitutions = {
        '{CLIENT_NAME}': client_name,
        '{INVOICE_NUMBER}': invoice_details['invoice_number'],
        '{INVOICE_DATE}': invoice_details['invoice_date'],
        '{AMOUNT}': amount,
        '{HOURS}': hours,
        '{EMAIL_ADDRESS}': client_email,
    }

    for key, value in substitutions.items():
        email = email.replace(key, str(value))

    return email

def open_mail_app_with_invoice(client_email, client_name, invoice_details, pdf_file):
    """Open Mail.app with pre-filled email and attachment"""

    subject = f"Invoice {invoice_details['invoice_number']} - Len Gillespie Consulting Services"
    body = f"Invoice for {client_name}\nDate: {invoice_details['invoice_date']}\nInvoice #: {invoice_details['invoice_number']}"

    try:
        # Use AppleScript to open Mail and create new message with attachment
        script = f"""
tell application "Mail"
    activate
    set newMessage to make new outgoing message with properties {{subject:"{subject}", visible:true}}
    tell newMessage
        make new to recipient at end of to recipients with properties {{address:"{client_email}"}}
        set content to "{body}"
    end tell
end tell
"""

        # Write script to temp file and execute
        script_file = Path('/tmp') / 'mail_script.scpt'
        with open(script_file, 'w') as f:
            f.write(script)

        subprocess.run(['osascript', str(script_file)], check=True)

        print(f"\n✅ Mail.app opened with:")
        print(f"   To: {client_email}")
        print(f"   Subject: {subject}")
        print(f"\n📎 PDF to attach: {pdf_file.name}")
        print(f"   Location: {pdf_file}")
        print(f"\n📝 Steps:")
        print(f"   1. Drag {pdf_file.name} into the email attachment area")
        print(f"   2. Review email body")
        print(f"   3. Click Send")

        return True

    except Exception as e:
        print(f"❌ Error opening Mail.app: {e}")
        return False

def move_invoice_to_sent(pdf_file):
    """Move PDF from Outstanding/To Send/ to Outstanding/Sent/"""
    sent_dir = pdf_file.parent.parent / 'Sent'
    sent_dir.mkdir(parents=True, exist_ok=True)

    dest_file = sent_dir / pdf_file.name

    try:
        pdf_file.rename(dest_file)
        print(f"\n✅ Moved to Sent folder: {dest_file.name}")
        return dest_file
    except Exception as e:
        print(f"⚠️  Could not auto-move file: {e}")
        print(f"   Manual: mv {pdf_file} {dest_file}")
        return None

def update_dashboard_checkbox(client_name, invoice_number):
    """Update dashboard checkbox to mark invoice as sent"""
    # Find client dashboard file
    clients_dir = Path(__file__).parent.parent / 'Clients'

    # Try to find the dashboard file
    dashboard_patterns = [
        f'*{client_name.split()[0]}*/*{client_name.replace(" ", "_")}.md',
        f'*{client_name.split()[0]}*/*Task*.md',
    ]

    dashboard_file = None
    for pattern in dashboard_patterns:
        matches = list(clients_dir.glob(pattern))
        if matches:
            dashboard_file = matches[0]
            break

    if not dashboard_file or not dashboard_file.exists():
        print(f"⚠️  Dashboard not found for {client_name}")
        return False

    print(f"📝 Dashboard file: {dashboard_file.name}")
    print(f"   To mark as sent, update the checkbox:")
    print(f"   - [ ] Created  →  - [x] Created")
    print(f"   - [ ] Sent     →  - [x] Sent")

    return True

def main():
    print("💌 Send Invoice via Mail.app")
    print("=" * 50)

    # Get invoice number
    if len(sys.argv) > 1:
        invoice_number = sys.argv[1]
    else:
        invoice_number = input("\n📝 Enter invoice number (e.g., BF20102025): ").strip()
        if not invoice_number:
            print("❌ Invoice number required")
            sys.exit(1)

    # Find invoice PDF
    print(f"\n🔍 Looking for invoice: {invoice_number}")
    pdf_file, html_file = find_invoice(invoice_number)

    if not pdf_file:
        sys.exit(1)

    print(f"✅ Found: {pdf_file.name}")

    # Extract client name
    client_name = extract_client_from_invoice(invoice_number)
    if not client_name:
        print(f"❌ Could not determine client from invoice number")
        sys.exit(1)

    print(f"👤 Client: {client_name}")

    # Get client email
    client_email = get_client_email(client_name)
    if not client_email:
        client_email = input(f"\n📧 Enter email for {client_name}: ").strip()
        if not client_email:
            print("❌ Email required")
            sys.exit(1)

    print(f"📧 Email: {client_email}")

    # Load email template
    print(f"\n📧 Loading email template...")
    template = load_email_template()
    if not template:
        sys.exit(1)

    # Extract invoice details
    invoice_details = extract_invoice_details(pdf_file)

    # Generate email
    email = generate_email_from_template(template, client_name, client_email, invoice_details)

    # Open Mail.app
    print(f"\n🚀 Opening Mail.app...")
    if not open_mail_app_with_invoice(client_email, client_name, invoice_details, pdf_file):
        sys.exit(1)

    # Ask if sent
    print(f"\n" + "=" * 50)
    response = input("\n✅ Invoice sent? (yes/no): ").strip().lower()

    if response in ['y', 'yes']:
        # Move to Sent folder
        move_invoice_to_sent(pdf_file)

        # Update dashboard
        update_dashboard_checkbox(client_name, invoice_number)

        print(f"\n✅ Invoice marked as sent!")
        print(f"   Next: Mark checkbox in dashboard and commit to git")
    else:
        print(f"\n⏸️  Invoice not sent. File remains in Outstanding/To Send/")

if __name__ == '__main__':
    main()
