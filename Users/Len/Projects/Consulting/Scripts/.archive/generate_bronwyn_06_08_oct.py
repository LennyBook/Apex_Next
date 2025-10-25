#!/usr/bin/env python3
"""
Generate invoice for Bronwyn Fitzpatrick - 06-08/10/2025
"""

import sys
sys.path.append('/Users/len/Apex_Next/Projects/Consulting/Scripts')

from generate_invoice import InvoiceGenerator

# Create generator
generator = InvoiceGenerator()

# Bronwyn Fitzpatrick client info (matching screenshot format)
client_info = {
    'name': 'Bronwyn Fitzpatrick',
    'address': [
        'The Manners of Mosman (Kanangra)',
        'Unit 28, 6 Hale Road,',
        'Mosman, NSW, 2088'
    ],
    'phone': '9960 3863',
    'mobile': '0409 600 701',
    'email': 'bronwyn.fitzpatrick@icloud.com'
}

# Combined line item for 06-08/10/2025
# 06/10: 5.25 hours + 08/10: 1.25 hours = 6.5 hours total
line_items = [
    {
        'date': '06-08/10/2025',
        'hours': 6.5,
        'description': 'End-user Support. Testing. Training. Systems configuration.'
    }
]

# Invoice number: 06102025BFitzpatrick (B for Bronwyn)
invoice_number = '06102025BFitzpatrick'

# Generate HTML
invoice_html = generator.generate_invoice_html(
    client_info, 
    line_items, 
    invoice_number,
    invoice_date='06/10/2025'
)

# Save to file
output_file = f"/Users/len/Apex_Next/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/💰 Invoices/invoice_{invoice_number}.html"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(invoice_html)

# Calculate total
total_hours = 6.5
total_amount = total_hours * 110

print(f"✅ Generated invoice: {output_file}")
print(f"")
print(f"📋 Invoice Details:")
print(f"   Client: {client_info['name']}")
print(f"   Invoice Number: {invoice_number}")
print(f"   Invoice Date: 06/10/2025")
print(f"   Period: 06-08/10/2025")
print(f"   Total Hours: {total_hours:.2f}")
print(f"   Total Amount: ${total_amount:.2f} AUD")
print(f"")
print(f"📊 Work Breakdown:")
print(f"   06/10/2025: 5.25 hours - Session on Primary Tasks File")
print(f"   08/10/2025: 1.25 hours - Remote support, iCloud setup")
print(f"   Combined: {total_hours} hours")
print(f"")
print(f"🔄 Next Steps:")
print(f"  1. Open in browser: open '{output_file}'")
print(f"  2. Review invoice details")
print(f"  3. Print to PDF: ⌘+P → Save as PDF")
print(f"  4. Save as: invoice_{invoice_number}.pdf")
print(f"  5. Send to Bronwyn")
print(f"")
print(f"💡 This replaces the manually created invoice for this period")
