#!/usr/bin/env python3
"""
Generate invoice for Bronwyn Fitzpatrick - 06-08/10/2025
Corrected version with separate line items for each session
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
        'The Manners of Mosman (Kanangra)',
        'Unit 28, 6 Hale Road,',
        'Mosman, NSW, 2088.'
    ],
    'phone': '9960 3863',
    'mobile': '0409 600 701',
    'email': 'bronwyn.fitzpatrick@icloud.com'
}

# Separate line items for each session (weekly client billing)
line_items = [
    {
        'date': '06/10/2025',
        'hours': 5.25,
        'description': 'End-user Support. Testing. Training. Systems configuration.'
    },
    {
        'date': '08/10/2025',
        'hours': 1.25,
        'description': 'Remote Support. Testing. Training. Systems configuration.'
    }
]

# Invoice date: Defaults to last work date - can override if needed
invoice_date = None  # Will auto-calculate to 08/10/2025 from last line item

# Output file - put in 2025 folder
output_file = '/Users/len/Apex_Next/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/💰 Invoices/2025/invoice_BF08102025.html'

# Generate invoice HTML
invoice_html = generator.create_invoice(client_info, line_items, invoice_date)

# Write to file
with open(output_file, 'w') as f:
    f.write(invoice_html)

# Calculate details for output
total_hours = sum(item['hours'] for item in line_items)
total_amount = total_hours * 110
final_invoice_date = line_items[-1]['date']  # Last work date
invoice_number = generator.generate_invoice_number(client_info['name'], final_invoice_date, client_info.get('invoice_prefix'))

print(f"✅ Generated invoice: {output_file}")
print(f"")
print(f"📋 Invoice Details:")
print(f"   Client: {client_info['name']}")
print(f"   Invoice Number: {invoice_number}")
print(f"   Invoice Date: {final_invoice_date} (last work date)")
print(f"   Work Period: 06-08/10/2025")
print(f"   Total Hours: {total_hours:.2f}")
print(f"   Total Amount: ${total_amount:.2f} AUD")
print(f"")
print(f"📊 Line Items (separate for each session):")
for item in line_items:
    print(f"   {item['date']}: {item['hours']} hours - ${item['hours'] * 110:.2f}")
print(f"")
print(f"🎨 Formatting Updates:")
print(f"   ✅ Larger title (36px)")
print(f"   ✅ A4 page layout with balanced margins")
print(f"   ✅ Reduced address line spacing")
print(f"   ✅ Full border around table")
print(f"   ✅ Light blue background for table")
print(f"   ✅ 'B' prefix in invoice number (weekly client)")
print(f"")
print(f"🔄 Next Steps:")
print(f"  1. Open in browser: open '{output_file}'")
print(f"  2. Review invoice details and formatting")
print(f"  3. Print to PDF: ⌘+P → Save as PDF")
print(f"  4. Save as: invoice_{invoice_number}.pdf")
print(f"  5. Send to Bronwyn")
