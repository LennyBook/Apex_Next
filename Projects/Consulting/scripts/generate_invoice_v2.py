#!/usr/bin/env python3
"""
Generate invoice from work log entries - Version 2
Creates HTML invoice with improved formatting (sans-serif, proper spacing, colored links)
Single source of truth: HTML file that can be printed to PDF
"""

import re
import sys
from datetime import datetime
from pathlib import Path

class InvoiceGenerator:
    def __init__(self):
        self.rate = 110  # $110 AUD/hr
        
    def generate_invoice_html(self, client_info, line_items, invoice_number, invoice_date=None):
        """Generate invoice in HTML format with improved styling"""
        
        # Calculate totals
        total_hours = sum(item['hours'] for item in line_items)
        total_amount = sum(item['hours'] * self.rate for item in line_items)
        
        # Get invoice date
        if not invoice_date:
            invoice_date = datetime.now().strftime('%d/%m/%Y')
        
        # Build address string with line breaks
        address_lines = '<br>'.join(client_info['address'])
        
        # Build HTML with improved styling
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Invoice {invoice_number}</title>
    <style>
        @page {{
            margin: 2cm;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.4;
            color: #000;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        h1 {{
            font-size: 28px;
            font-weight: 600;
            margin: 0 0 20px 0;
            padding: 0;
        }}
        
        .header-boxes {{
            display: table;
            width: 100%;
            margin: 0 0 30px 0;
            border-collapse: collapse;
        }}
        
        .header-box {{
            display: table-cell;
            width: 50%;
            background-color: #E8F4A3;
            padding: 15px;
            vertical-align: top;
        }}
        
        .header-box:first-child {{
            padding-right: 20px;
        }}
        
        .header-box:last-child {{
            padding-left: 20px;
        }}
        
        .header-box p {{
            margin: 0 0 8px 0;
            line-height: 1.5;
        }}
        
        .header-box p:last-child {{
            margin-bottom: 0;
        }}
        
        .label {{
            font-weight: 600;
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
        
        table.invoice-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 30px 0;
        }}
        
        table.invoice-table th {{
            background-color: #E8E8E8;
            padding: 10px;
            text-align: left;
            font-weight: 600;
            border-bottom: 2px solid #CCC;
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
            padding: 10px;
            border-bottom: 1px solid #E8E8E8;
        }}
        
        table.invoice-table td:nth-child(3),
        table.invoice-table td:nth-child(4) {{
            text-align: right;
        }}
        
        .totals {{
            text-align: right;
            margin: 30px 0;
            font-size: 14pt;
        }}
        
        .totals p {{
            margin: 8px 0;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 40px;
            font-style: italic;
            color: #666;
        }}
        
        @media print {{
            body {{
                padding: 0;
            }}
            
            .email-link {{
                color: #0066CC;
            }}
        }}
    </style>
</head>
<body>
    <h1>Len Gillespie Consulting Services</h1>
    
    <div class="header-boxes">
        <div class="header-box">
            <p><span class="label">Date:</span> {invoice_date}</p>
            <p><span class="label">Terms:</span> Net 30</p>
            
            <p style="margin-top: 16px;"><span class="label">Len Gillespie</span></p>
            <p>Online Banking:<br>
            Account Number 205460753<br>
            BSB Code 774-001</p>
            
            <p class="spacer-small"><span class="label">Email:</span> <a href="mailto:len.gillespie@me.com" class="email-link">len.gillespie@me.com</a></p>
        </div>
        
        <div class="header-box">
            <p><span class="label">Invoice:</span> {invoice_number}</p>
            
            <p style="margin-top: 16px;"><span class="label">{client_info['name']}</span></p>
            <p><span class="label">Address:</span><br>
            {address_lines}</p>
"""
        
        if client_info['phone']:
            html += f'            <p><span class="label">Home:</span> {client_info["phone"]}</p>\n'
        if client_info['mobile']:
            html += f'            <p><span class="label">Mobile:</span> {client_info["mobile"]}</p>\n'
        if client_info['email']:
            html += f'            <p class="spacer-small"><span class="label">Email:</span> <a href="mailto:{client_info["email"]}" class="email-link">{client_info["email"]}</a></p>\n'
        
        html += """        </div>
    </div>
    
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
        
        for item in line_items:
            amount = item['hours'] * self.rate
            desc = item['description']
            html += f"""            <tr>
                <td>{item['hours']:.2f}</td>
                <td>{item['date']} {desc}</td>
                <td>${self.rate}</td>
                <td>${amount:.2f}</td>
            </tr>
"""
        
        html += f"""        </tbody>
    </table>
    
    <div class="totals">
        <p><strong>Paid:</strong> $0.00</p>
        <p><strong>Due:</strong> ${total_amount:.2f}</p>
    </div>
    
    <div class="footer">
        <p>Thank you for your Business!</p>
    </div>
</body>
</html>
"""
        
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
    
    def generate_invoice_number(self, client_name, date):
        """Generate invoice number in format: DDMMYYYYLASTNAME"""
        # Parse date
        dt = datetime.strptime(date, '%d/%m/%Y')
        date_part = dt.strftime('%d%m%Y')
        
        # Get last name
        last_name = client_name.split()[-1] if client_name else 'Unknown'
        
        return f"{date_part}{last_name}"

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
