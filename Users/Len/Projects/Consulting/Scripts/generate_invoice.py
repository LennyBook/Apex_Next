#!/usr/bin/env python3
"""
Generate invoice from work log entries - Version 2
Creates HTML invoice with improved formatting (sans-serif, proper spacing, colored links)
Single source of truth: HTML file that can be printed to PDF
"""

import re
import sys
from datetime import datetime

class InvoiceGenerator:
    # Client-specific top padding for vertical centering (based on address/contact depth)
    CLIENT_PADDING = {
        'Bronwyn Fitzpatrick': 14,
        'Alison Hickey': 25,
        'Elizabeth Calnan': 20,
        'Jennifer Hole': 22,
        'Tim Boyce': 24,
    }
    
    def __init__(self):
        self.rate = 110  # $110 AUD/hr
        
    def create_invoice(self, client_info, line_items, invoice_date=None, output_file=None):
        """Generate HTML invoice"""
        
        # Default invoice date to last work date if not specified
        if not invoice_date:
            if line_items:
                # Get last date from line items
                last_date = line_items[-1]['date']
                invoice_date = last_date
            else:
                # Fallback to today
                invoice_date = datetime.now().strftime('%d/%m/%Y')
        
        # Generate invoice number
        invoice_prefix = client_info.get('invoice_prefix', None)
        invoice_number = self.generate_invoice_number(client_info['name'], invoice_date, invoice_prefix)
        
        # Build address string with line breaks
        address_lines = '<br>'.join(client_info['address'])
        
        # Get client-specific padding (default to 18px if not in mapping)
        client_name = client_info['name']
        top_padding = self.CLIENT_PADDING.get(client_name, 18)
        
        # Build HTML with improved styling
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Invoice {invoice_number}</title>
    <style>
        @page {{
            size: A4;
            margin: 0;
        }}
        
        @media print {{
            body {{
                width: 21cm;
                height: 29.7cm;
            }}
            .invoice-footer {{
                margin-top: 15mm;
            }}
        }}
        
        /* Chrome/Chromium-specific fix for print margins */
        @media print and (-webkit-min-device-pixel-ratio:0) and (min-resolution:.001dpcm) {{
            body {{
                width: 19.5cm;
            }}
            .invoice-header {{
                padding: 8mm 6mm 0 6mm;
            }}
            .invoice-content {{
                padding: 0 6mm;
            }}
            .invoice-footer {{
                padding: 0 6mm 8mm 6mm;
            }}
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.4;
            color: #000;
            width: 21cm;
            height: 29.7cm;
            margin: 0 auto;
            padding: 0;
            box-sizing: border-box;
            display: flex;
            flex-direction: column;
        }}
        
        .invoice-header {{
            padding: 10mm 10mm 0 10mm;
        }}
        
        .invoice-content {{
            flex: 1;
            padding: 0 10mm;
        }}
        
        .invoice-footer {{
            padding: 0 10mm 15mm 10mm;
            margin-top: auto;
        }}
        
        .logo-container {{
            display: flex;
            align-items: center;
            gap: 20px;
            margin-bottom: 25px;
        }}
        
        .logo {{
            width: 88px;
            height: 88px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 40px;
            font-weight: 700;
            color: white;
            letter-spacing: 2px;
            flex-shrink: 0;
        }}
        
        h1 {{
            font-size: 40px;
            font-weight: 600;
            margin: 0;
            padding: 0;
            color: #333;
            white-space: nowrap;
        }}
        
        .company-tagline {{
            font-size: 19px;
            color: #666;
            margin-top: 4px;
            font-weight: 600;
            font-style: italic;
        }}
        
        .header-boxes {{
            display: table;
            width: 100%;
            margin: 0 0 15px 0;
            border-collapse: collapse;
        }}
        
        .header-box {{
            display: table-cell;
            background-color: #F4F9D4;
            padding: 12px;
            vertical-align: top;
            border: 1px solid #999;
            min-height: 180px;
        }}
        
        .header-box:first-child {{
            width: 35%;
            padding: 22px 15px 15px 15px;
        }}
        
        .header-box:last-child {{
            width: 65%;
            padding: {top_padding}px 15px 15px 15px;
        }}
        
        .header-box p {{
            margin: 0 0 6px 0;
            line-height: 1.3;
        }}
        
        .header-box p:last-child {{
            margin-bottom: 0;
        }}
        
        .label {{
            font-weight: 600;
        }}
        
        .invoice-number {{
            font-size: 18px !important;
            font-weight: 700;
        }}
        
        .invoice-number * {{
            font-size: 18px !important;
        }}
        
        .client-name {{
            font-size: 18px !important;
            font-weight: 700;
        }}
        
        .email-link {{
            color: #0066CC;
            text-decoration: none;
        }}
        
        .email-link:hover {{
            text-decoration: underline;
        }}
        
        .spacer-small {{
            margin-top: 12px;
        }}
        
        .content-wrapper {{
            margin-bottom: 20px;
        }}
        
        table.invoice-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 10px 0 30px 0;
            border: 1px solid #999;
            box-sizing: border-box;
        }}
        
        table.invoice-table th {{
            background-color: #D6EAF8;
            padding: 8px;
            text-align: left;
            font-weight: 600;
            border: 1px solid #999;
        }}
        
        table.invoice-table th:nth-child(1) {{
            width: 8%;
        }}
        
        table.invoice-table th:nth-child(2) {{
            width: 62%;
        }}
        
        table.invoice-table th:nth-child(3) {{
            width: 10%;
            text-align: right;
        }}
        
        table.invoice-table th:nth-child(4) {{
            width: 20%;
            text-align: right;
        }}
        
        table.invoice-table td {{
            padding: 6px 8px;
            border: 1px solid #999;
            vertical-align: top;
            height: 32px;
        }}
        
        table.invoice-table td:nth-child(3),
        table.invoice-table td:nth-child(4) {{
            text-align: right;
        }}
        
        table.invoice-table tbody {{
            background-color: #EBF5FB;
        }}
        
        .totals {{
            text-align: right;
            margin: 0;
            padding-right: 0;
            font-size: 14pt;
        }}
        
        .totals p {{
            margin: 8px 0;
        }}
        
        .totals .total-due {{
            border-top: 1px solid #999;
            padding-top: 12px;
            margin-top: 12px;
            margin-bottom: 15px;
        }}
        
        .footer-message {{
            text-align: center;
            font-style: normal;
            color: #666;
            margin-top: 10px;
            font-size: 17px;
            font-weight: 600;
        }}
        
        @media print {{
            @page {{
                margin: 0;
            }}
            
            body {{
                padding: 15mm 10mm 10mm 10mm;
                width: 21cm;
            }}
            
            .invoice-header {{
                padding: 10mm 10mm 0 10mm;
            }}
            
            .logo-container {{
                gap: 15px;
            }}
            
            .logo {{
                width: 80px;
                height: 80px;
                font-size: 36px;
            }}
            
            h1 {{
                font-size: 36px;
            }}
            
            .company-tagline {{
                font-size: 17px;
            }}
            
            .email-link {{
                color: #0066CC;
            }}
            
            h1, .header-boxes, table.invoice-table, .footer {{
                page-break-inside: avoid;
            }}
            
            /* Chrome-specific fix for border rendering */
            table.invoice-table td {{
                border-width: 1px;
                border-style: solid;
                border-color: #999;
            }}
        }}
    </style>
</head>
<body>
    <div class="invoice-header">
        <div class="logo-container">
            <div class="logo">LG</div>
            <div>
                <h1>Len Gillespie Consulting Services</h1>
                <div class="company-tagline">Talk to Me about what You need...</div>
            </div>
        </div>
        
        <div class="header-boxes">
        <div class="header-box">
            <p style="font-size: 28px; font-weight: 700; margin: 0 0 6px 0;">INV: {invoice_number}</p>
            <p style="white-space: nowrap;"><span class="label">Date:</span> {invoice_date} &nbsp; <span class="label">Terms:</span> Net 30</p>
            
            <hr style="border: none; border-top: 1px solid #ccc; margin: 12px 0;">
            
            <p style="margin-top: 12px;">🏦 <span class="label">Online Banking:</span> Len Gillespie</p>
            <p><span class="label">Account:</span> 205460753<br>
            <span class="label">BSB:</span> 774-001</p>
            
            <p class="spacer-small">✉️ <a href="mailto:len.gillespie@me.com" class="email-link">len.gillespie@me.com</a></p>
        </div>
        
        <div class="header-box">
            <p style="font-size: 34px; font-weight: 700; margin: 0 0 6px 0;">{client_info['name']}</p>
            <p>{address_lines}</p>
            
            <hr style="border: none; border-top: 1px solid #ccc; margin: 12px 0;">
"""
        
        if client_info['phone']:
            html += f'            <p><span class="label">Home:</span> {client_info["phone"]}</p>\n'
        if client_info['mobile']:
            html += f'            <p><span class="label">Mobile:</span> {client_info["mobile"]}</p>\n'
        if client_info['email']:
            html += f'            <p class="spacer-small">✉️ <a href="mailto:{client_info["email"]}" class="email-link">{client_info["email"]}</a></p>\n'
        
        html += """        </div>
    </div>
    </div>
    
    <div class="invoice-content">
        <div class="content-wrapper">
        <table class="invoice-table">
            <thead>
                <tr>
                    <th>Hours</th>
                    <th>Details</th>
                    <th>Rate</th>
                    <th>Amount</th>
                </tr>
            </thead>
            <tbody>
"""
        
        # Calculate total amount
        total_amount = sum(item['hours'] for item in line_items) * self.rate
        
        for item in line_items:
            amount = item['hours'] * self.rate
            desc = item['description']
            html += f"""            <tr>
                <td>{item['hours']:.2f}</td>
                <td>{item['date']} {desc}</td>
                <td>${self.rate}</td>
                <td>${amount:,.2f}</td>
            </tr>
"""
        
        # No empty rows - table contains only actual line items
        html += """        </tbody>
        </table>
        </div>
    </div>
    
    <div class="invoice-footer">
        <div class="totals">
            <p><strong>Paid:</strong> $0.00</p>
            <p class="total-due"><strong>Total Due:</strong> ${:,.2f}</p>
        </div>
        
        <div class="footer-message">
            <p>Thank you for your Business!</p>
        </div>
    </div>
</body>
</html>
""".format(total_amount)
        
        return html
    
    def extract_client_info(self, work_log_file):
        """Extract client contact information from work log or history file"""
        # Try work_log first, then client_history_complete
        work_log_path = Path(work_log_file)
        client_dir = work_log_path.parent
        
        # Check for client_history_complete.md
        history_file = client_dir / 'client_history_complete.md'
        if history_file.exists():
            with open(history_file, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            with open(work_log_file, 'r', encoding='utf-8') as f:
                content = f.read()
        
        client_info = {
            'name': '',
            'address': [],
            'phone': '',
            'mobile': '',
            'email': ''
        }
        
        # Extract name from header
        name_match = re.search(r'^# ([A-Z][a-z]+ [A-Z][a-z]+)', content, re.MULTILINE)
        if name_match:
            client_info['name'] = name_match.group(1)
        
        # Extract contact section
        contact_section = re.search(r'## Contact\n(.*?)(?=\n##|\Z)', content, re.DOTALL)
        if contact_section:
            contact_text = contact_section.group(1)
            lines = [l.strip() for l in contact_text.split('\n') if l.strip()]
            
            # First few lines are usually address (before Home/Mobile/Email)
            for line in lines:
                if not any(line.startswith(prefix) for prefix in ['Home:', 'Mobile:', 'Email:', 'Phone:']):
                    # Clean up markdown links
                    line = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', line)
                    if line and line not in client_info['address']:
                        client_info['address'].append(line)
                else:
                    break
            
            # Extract phone/email
            for line in lines:
                if line.startswith('Home:'):
                    client_info['phone'] = re.sub(r'Home:\s*[‭+61 2]*', '', line).strip()
                elif line.startswith('Mobile:'):
                    client_info['mobile'] = re.sub(r'Mobile:\s*', '', line).strip()
                elif line.startswith('Email:'):
                    email_match = re.search(r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', line)
                    if email_match:
                        client_info['email'] = email_match.group(1)
        
        return client_info
    
    def generate_invoice_number(self, client_name, date, invoice_prefix=None):
        """Generate invoice number in format: ClientInitials + DDMMYYYY (e.g., BF08102025)"""
        # Parse date
        dt = datetime.strptime(date, '%d/%m/%Y')
        date_part = dt.strftime('%d%m%Y')
        
        # Get client initials
        if invoice_prefix:
            # Use override from client file
            initials = invoice_prefix
        else:
            # Auto-extract from client name
            parts = client_name.split()
            initials = ''.join([p[0].upper() for p in parts if p])
        
        return f"{initials}{date_part}"

def main():
    """Main function - example usage"""
    
    if len(sys.argv) < 2:
        print("Usage: python3 generate_invoice_v2.py <work_log_file>")
        print("\nExample:")
        print("  python3 generate_invoice_v2.py ../Clients/Tim_Boyce/work_log_2025.md")
        sys.exit(1)
    
    work_log_file = sys.argv[1]
    
    # Example: Generate invoice for Tim Boyce
    generator = InvoiceGenerator()
    
    # Extract client info
    client_info = generator.extract_client_info(work_log_file)
    
    print(f"Client: {client_info['name']}")
    print(f"Address: {', '.join(client_info['address'])}")
    print(f"Email: {client_info['email']}")

if __name__ == '__main__':
    main()
