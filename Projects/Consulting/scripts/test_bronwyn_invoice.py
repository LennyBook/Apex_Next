#!/usr/bin/env python3
"""
Test invoice generation with Bronwyn's October 2025 data
"""

import sys
sys.path.append('/Users/len/Apex_Next/Projects/Consulting/Scripts')

from generate_invoice import InvoiceGenerator

# Create generator
generator = InvoiceGenerator()

# Bronwyn Fitzpatrick client info
client_info = {
    'name': 'Bronwyn Fitzpatrick',
    'address': [
        'Unit 28, 6 Hale Road',
        'Mosman, NSW 2088'
    ],
    'phone': '9960 3863',
    'mobile': '0409 600 701',
    'email': 'bronwyn.fitzpatrick@icloud.com'
}

# Line items from October 2025 work
line_items = [
    {
        'date': '03/10/2025',
        'hours': 6.75,
        'description': 'Bank Login/Payment issue resolution. QR Code for Home Wifi setup. 1Password iPad configuration. WiFi reset to Fitzpatrick with combo 2.4 and 5G. Tasks file input issues fixed via Remote. Blood pressure reading preparation.'
    },
    {
        'date': '06/10/2025',
        'hours': 5.25,
        'description': 'Session focused on re-organising and learning about Primary Tasks File and how to organise and manage data. Apple payment verification. Remote support.'
    },
    {
        'date': '08/10/2025',
        'hours': 1.25,
        'description': 'Remote support. SMS follow-up regarding Task List. Updated Tasks List and Blood Pressure files. Setup better remote access via iCloud.'
    }
]

# Generate invoice number (14/10/2025 - today's date)
invoice_number = generator.generate_invoice_number(client_info['name'], '14/10/2025')

# Generate HTML
invoice_html = generator.generate_invoice_html(
    client_info, 
    line_items, 
    invoice_number,
    invoice_date='14/10/2025'
)

# Save to file
output_file = f"/Users/len/Apex_Next/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/💰 Invoices/invoice_{invoice_number}.html"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(invoice_html)

# Calculate total
total_hours = sum(item['hours'] for item in line_items)
total_amount = sum(item['hours'] * 110 for item in line_items)

print(f"✅ Generated invoice: {output_file}")
print(f"")
print(f"📋 Invoice Details:")
print(f"   Client: {client_info['name']}")
print(f"   Invoice Number: {invoice_number}")
print(f"   Invoice Date: 14/10/2025")
print(f"   Total Hours: {total_hours:.2f}")
print(f"   Total Amount: €{total_amount:.2f}")
print(f"")
print(f"📊 Line Items:")
for item in line_items:
    print(f"   {item['date']}: {item['hours']} hours - €{item['hours'] * 110:.2f}")
print(f"")
print(f"🔄 Next Steps:")
print(f"  1. Open in browser: open '{output_file}'")
print(f"  2. Review invoice details")
print(f"  3. Print to PDF: ⌘+P → Save as PDF")
print(f"  4. Save as: invoice_{invoice_number}.pdf")
print(f"")
print(f"💡 Single source: Keep .html file, generate .pdf when needed for client")
