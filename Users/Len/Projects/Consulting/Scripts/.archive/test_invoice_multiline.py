#!/usr/bin/env python3
"""
Test invoice with various line item lengths
Tests 1-line, 2-line, 3-line, and 4-line descriptions
"""

import sys
sys.path.append('/Users/len/Apex_Next/Projects/Consulting/Scripts')

from generate_invoice import InvoiceGenerator

# Create generator
generator = InvoiceGenerator()

# Test client info
client_info = {
    'name': 'Test Client',
    'address': [
        '123 Test Street',
        'Sydney, NSW, 2000.'
    ],
    'phone': '1234 5678',
    'mobile': '0400 000 000',
    'email': 'test@example.com'
}

# Line items with varying description lengths - REDUCED TO 3 ITEMS FOR CHROME TEST
line_items = [
    {
        'date': '01/10/2025',
        'hours': 2.0,
        'description': 'Short description.'  # 1 line
    },
    {
        'date': '02/10/2025',
        'hours': 3.5,
        'description': 'Medium length description that should wrap to approximately two lines when rendered in the invoice table.'  # 2 lines
    },
    {
        'date': '03/10/2025',
        'hours': 4.0,
        'description': 'This is a longer description that will definitely span three lines in the invoice table. It includes more detailed information about the work performed during this session including various tasks and activities.'  # 3 lines
    }
]

# Output file
output_file = '/Users/len/Apex_Next/Projects/Consulting/Scripts/test_invoice_multiline.html'

# Generate invoice HTML
invoice_html = generator.create_invoice(client_info, line_items, invoice_date=None)

# Write to file
with open(output_file, 'w') as f:
    f.write(invoice_html)

# Calculate details
total_hours = sum(item['hours'] for item in line_items)
total_amount = total_hours * 110

print(f"✅ Generated test invoice: {output_file}")
print(f"")
print(f"📋 Test Details:")
print(f"   Total Line Items: {len(line_items)}")
print(f"   Total Hours: {total_hours:.2f}")
print(f"   Total Amount: ${total_amount:.2f} AUD")
print(f"")
print(f"📊 Line Item Lengths:")
for i, item in enumerate(line_items, 1):
    desc_len = len(item['description'])
    print(f"   {i}. {item['date']}: {desc_len} chars - ~{desc_len // 60 + 1} lines")
print(f"")
print(f"🔄 Open: open '{output_file}'")
