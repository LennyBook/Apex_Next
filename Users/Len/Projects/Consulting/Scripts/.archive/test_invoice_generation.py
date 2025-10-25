#!/usr/bin/env python3
"""
Test invoice generation with Tim Boyce data
"""

import sys
sys.path.append('/Users/len/Apex_Next/Projects/Consulting/scripts')

from generate_invoice import InvoiceGenerator

# Create generator
generator = InvoiceGenerator()

# Tim Boyce client info
client_info = {
    'name': 'Tim Boyce',
    'address': [
        '15 Bromborough Road',
        'Roseville, NSW 2069'
    ],
    'phone': '9416 2730',
    'mobile': '0407 336 535',
    'email': 'tim.boyce@icloud.com'
}

# Line items from October 2025 work
line_items = [
    {
        'date': '06-07/10/2025',
        'hours': 5.75,
        'description': 'Remote Support. Data Backup. Application updates/configuration. Testing. OSX Tahoe upgrade. Systems configuration. Security configuration. Data Sync. Testing.'
    },
    {
        'date': '09/10/2025',
        'hours': 1.75,
        'description': 'End-user Support. Remote Support. iOS upgrades. Systems Configuration. Training. Testing.'
    }
]

# Generate invoice number
invoice_number = generator.generate_invoice_number(client_info['name'], '10/10/2025')

# Generate markdown
invoice_md = generator.generate_invoice_markdown(
    client_info, 
    line_items, 
    invoice_number,
    invoice_date='10/10/2025'
)

# Save to file
output_file = f"/Users/len/Apex_Next/Projects/Consulting/Invoices/invoice_{invoice_number}.md"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(invoice_md)

print(f"✓ Generated invoice: {output_file}")
print(f"✓ Client: {client_info['name']}")
print(f"✓ Invoice Number: {invoice_number}")
print(f"✓ Total: ${sum(item['hours'] * 110 for item in line_items):.2f}")
print(f"\nNext: View the markdown file to verify format")
print(f"Then convert to PDF with:")
print(f"  cd /Users/len/Apex_Next/Projects/Consulting/Invoices")
print(f"  pandoc invoice_{invoice_number}.md -o invoice_{invoice_number}.pdf --pdf-engine=wkhtmltopdf")
