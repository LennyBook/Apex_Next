# Invoice Generation System - Documentation

## Overview
Python-based invoice generation system that creates professional HTML invoices with automatic PDF conversion capability.

## Quick Start

### Generate an Invoice
```python
from generate_invoice import InvoiceGenerator

generator = InvoiceGenerator()

client_info = {
    'name': 'Client Name',
    'address': ['Line 1', 'Line 2', 'City, State, Postcode'],
    'phone': '1234 5678',
    'mobile': '0400 000 000',
    'email': 'client@example.com',
    'invoice_prefix': 'BF'  # Optional: Override auto-generated initials
}

line_items = [
    {
        'date': '06/10/2025',
        'hours': 5.25,
        'description': 'End-user Support. Testing. Training.'
    }
]

# Generate invoice
invoice_html = generator.create_invoice(client_info, line_items, invoice_date=None)

# Write to file
with open('invoice.html', 'w') as f:
    f.write(invoice_html)
```

## Invoice Date Handling

### Default Behavior
If `invoice_date=None`, the system uses the **last work date** from line items:
```python
invoice_html = generator.create_invoice(client_info, line_items, invoice_date=None)
# Uses date from last line item (e.g., '08/10/2025')
```

### Override Invoice Date
To use a different date than the last work date:
```python
invoice_html = generator.create_invoice(client_info, line_items, invoice_date='14/10/2025')
# Uses specified date instead of last work date
```

### Use Cases for Date Override
- **Delayed invoicing:** Work done on 08/10, but invoice sent on 14/10
- **Month-end invoicing:** Consolidate work from various dates with month-end invoice date
- **Backdating:** Correct administrative delays

## Invoice Number Format

### Auto-Generated Format
`{ClientInitials}{DDMMYYYY}`

Examples:
- Bronwyn Fitzpatrick → `BF08102025`
- Tim Boyce → `TB14102025`
- John Smith → `JS01112025`

### Override Client Initials
Use `invoice_prefix` in client_info:
```python
client_info = {
    'name': 'Bronwyn Fitzpatrick',
    'invoice_prefix': 'BF',  # Override auto-generated 'BF'
    # ... other fields
}
```

## Browser Compatibility & PDF Generation

### ✅ Recommended: Safari
**Use Safari for PDF generation** - most reliable rendering.

**Steps:**
1. Open invoice HTML in Safari
2. File → Print (⌘+P)
3. Set Margins: **None**
4. Save as PDF

### ⚠️ Chrome Limitations
Chrome works well for **typical invoices (2-3 line items)** but has rendering quirks with:
- 4+ line items with very long descriptions
- Absolute positioned footers with overflow constraints

**Chrome Rendering Issue:**
- Chrome's Blink engine calculates `calc(29.7cm - 30mm - 210px)` differently than Safari's WebKit
- With extensive content, Chrome may not respect max-height constraints properly
- Footer spacing may appear compressed

**Workaround:** Use Safari for invoices with 4+ complex line items.

## Invoice Layout Features

### Automatic Spacing
The system adds empty rows based on content:
- **≤2 items:** 7 empty rows (generous spacing)
- **3 items:** 5 empty rows (moderate spacing)
- **4+ items:** 0 empty rows (content fills naturally)

### Fixed Footer
Footer is absolutely positioned at bottom 10mm, ensuring:
- "Paid:" and "Total Due:" always in same spot
- "Thank you for your Business!" consistently placed
- Single-page layout maintained

### Formatting
- **Title:** 42px, gray (#666)
- **Invoice/Client names:** 22px, bold
- **Table headers:** Light blue background (#D6EAF8)
- **Table body:** Very light blue (#EBF5FB)
- **Borders:** Consistent 1px solid #999
- **Currency:** Thousand separators for amounts ≥$1,000

## File Organization

### Client Invoice Storage
```
Clients/{ClientName}/💰 Invoices/
└── 2025/
    └── invoice_{InvoiceNumber}.html
```

Example:
```
Clients/Bronwyn_Fitzpatrick/💰 Invoices/
└── 2025/
    └── invoice_BF08102025.html
```

## Example Scripts

### Weekly Client (Bronwyn Fitzpatrick)
See: `generate_bronwyn_06_08_oct_v2.py`
- Separate line items for each session
- Invoice prefix: 'BF'
- Stored in: `Clients/Bronwyn_Fitzpatrick/💰 Invoices/2025/`

### Test Invoice with Long Descriptions
See: `test_invoice_multiline.py`
- Tests various description lengths
- Validates layout with complex content
- Use for stress testing

## Troubleshooting

### Invoice Date Not Updating
- Check that `invoice_date` parameter is passed correctly
- Verify date format: `DD/MM/YYYY`
- If `None`, system uses last line item date

### Browser Cache Issues
**Chrome:**
- Hard refresh: `Cmd + Shift + R`
- Or: DevTools → Right-click refresh → "Empty Cache and Hard Reload"

**Safari:**
- Hard refresh: `Cmd + R`
- Clear cache: Safari → Preferences → Privacy → Manage Website Data

### Footer Overlapping Content
- Reduce number of line items
- Shorten descriptions
- Use Safari for PDF generation (better rendering)

### Borders Appear Inconsistent
- This is a browser rendering artifact with `border-collapse: collapse`
- Typically <1mm and acceptable in print
- Use Safari for most consistent results

## Rate Configuration

Current rate: **$110/hour** (AUD)

To change:
```python
generator = InvoiceGenerator()
generator.rate = 120  # New rate
```

## Support & Maintenance

### Adding New Clients
1. Create client info dictionary with all fields
2. Add `invoice_prefix` if needed (e.g., 'BF' for weekly clients)
3. Create invoice generation script (see examples)
4. Store in appropriate year folder

### Updating Invoice Template
Edit: `generate_invoice.py`
- CSS styles: Lines 40-250
- HTML structure: Lines 250-350
- Logic: `create_invoice()` method

---

**Last Updated:** October 14, 2025
**Version:** 2.0
