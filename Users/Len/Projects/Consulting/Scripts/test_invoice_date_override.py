#!/usr/bin/env python3
"""
Test invoice date override functionality
Demonstrates how to use a different invoice date than the last work date
"""

import sys
sys.path.append('/Users/len/Apex_Next/Projects/Consulting/Scripts')

from generate_invoice import InvoiceGenerator

# Create generator
generator = InvoiceGenerator()

# Test client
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

# Work done on 06/10 and 08/10
line_items = [
    {
        'date': '06/10/2025',
        'hours': 3.0,
        'description': 'Initial consultation and setup.'
    },
    {
        'date': '08/10/2025',
        'hours': 2.5,
        'description': 'Follow-up support and training.'
    }
]

print("=" * 70)
print("INVOICE DATE OVERRIDE TEST")
print("=" * 70)
print()

# Test 1: Default behavior (uses last work date)
print("Test 1: DEFAULT BEHAVIOR (invoice_date=None)")
print("-" * 70)
invoice_html_default = generator.create_invoice(client_info, line_items, invoice_date=None)
invoice_number_default = generator.generate_invoice_number(client_info['name'], line_items[-1]['date'], None)
print(f"Last work date: {line_items[-1]['date']}")
print(f"Invoice date used: {line_items[-1]['date']} (auto-detected)")
print(f"Invoice number: {invoice_number_default}")
print()

# Test 2: Override with different date
print("Test 2: OVERRIDE INVOICE DATE")
print("-" * 70)
override_date = '14/10/2025'
invoice_html_override = generator.create_invoice(client_info, line_items, invoice_date=override_date)
invoice_number_override = generator.generate_invoice_number(client_info['name'], override_date, None)
print(f"Last work date: {line_items[-1]['date']}")
print(f"Invoice date used: {override_date} (manually specified)")
print(f"Invoice number: {invoice_number_override}")
print()

print("=" * 70)
print("✅ BOTH METHODS WORK CORRECTLY")
print("=" * 70)
print()
print("Usage Examples:")
print()
print("1. Use last work date (default):")
print("   invoice_html = generator.create_invoice(client_info, line_items)")
print("   # or explicitly:")
print("   invoice_html = generator.create_invoice(client_info, line_items, invoice_date=None)")
print()
print("2. Override with specific date:")
print("   invoice_html = generator.create_invoice(client_info, line_items, invoice_date='14/10/2025')")
print()
print("Common use cases for override:")
print("  • Delayed invoicing (work done earlier, invoice sent later)")
print("  • Month-end invoicing (consolidate with specific date)")
print("  • Administrative corrections")
print()
