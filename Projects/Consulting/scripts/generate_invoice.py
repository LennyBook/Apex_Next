#!/usr/bin/env python3
"""
Generate invoice from work log entries
Creates markdown invoice that can be converted to PDF
"""

import re
import sys
from datetime import datetime
from pathlib import Path

class InvoiceGenerator:
    def __init__(self):
        self.rate = 110  # $110 AUD/hr
        
    def parse_work_log_entry(self, entry_text):
        """Parse a work log entry to extract billable information"""
        # Pattern: "## 09 October 2025 1.75 hours call. Post Upgrade to Tahoe call."
        # Pattern: "## 06-07/10/2025 = 5.75 hours"
        
        hours = None
        date = None
        description_lines = []
        
        lines = entry_text.strip().split('\n')
        
        for line in lines:
            # Extract hours
            hours_match = re.search(r'(\d+\.?\d*)\s*hours?', line, re.IGNORECASE)
            if hours_match and not hours:
                hours = float(hours_match.group(1))
            
            # Extract date from header
            if line.startswith('##'):
                # Try various date formats
                date_match = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})', line)
                if date_match:
                    day, month, year = date_match.groups()
                    date = f"{day}/{month}/{year}"
                else:
                    # Try "09 October 2025" format
                    date_match = re.search(r'(\d{1,2})\s+([A-Z][a-z]+)\s+(\d{4})', line)
                    if date_match:
                        day, month_name, year = date_match.groups()
                        month_num = datetime.strptime(month_name, '%B').month
                        date = f"{day:02d}/{month_num:02d}/{year}"
            
            # Collect description (lines starting with [x] or [ ])
            if line.strip().startswith('['):
                # Clean up the line
                desc = re.sub(r'^\[x?\]\s*', '', line.strip())
                if desc and not desc.startswith('**TBA'):
                    description_lines.append(desc)
        
        return {
            'date': date,
            'hours': hours,
            'description': ' '.join(description_lines[:200])  # Limit length
        }
    
    def extract_client_info(self, work_log_file):
        """Extract client contact information from work log"""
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
            
            # First few lines are usually address
            for line in lines[:3]:
                if not line.startswith(('Home:', 'Mobile:', 'Email:', 'Phone:')):
                    client_info['address'].append(line)
            
            # Extract phone/email
            for line in lines:
                if line.startswith('Home:'):
                    client_info['phone'] = re.sub(r'Home:\s*', '', line).strip()
                elif line.startswith('Mobile:'):
                    client_info['mobile'] = re.sub(r'Mobile:\s*', '', line).strip()
                elif line.startswith('Email:'):
                    email_match = re.search(r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', line)
                    if email_match:
                        client_info['email'] = email_match.group(1)
        
        return client_info
    
    def generate_invoice_markdown(self, client_info, line_items, invoice_number, invoice_date=None):
        """Generate invoice in markdown format matching the template"""
        
        # Calculate totals
        total_hours = sum(item['hours'] for item in line_items)
        total_amount = sum(item['hours'] * self.rate for item in line_items)
        
        # Get invoice date
        if not invoice_date:
            invoice_date = datetime.now().strftime('%d/%m/%Y')
        
        # Build address string
        address_lines = '\n'.join(client_info['address'])
        
        # Build markdown with exact template format
        md = f"""<style>
.header-box {{
    background-color: #E8F4A3;
    padding: 15px;
    margin: 10px 0;
    border-radius: 5px;
}}
.invoice-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
}}
.invoice-table th {{
    background-color: #E8E8E8;
    padding: 10px;
    text-align: left;
}}
.invoice-table td {{
    padding: 10px;
    border-bottom: 1px solid #E8E8E8;
}}
.total-section {{
    text-align: right;
    margin-top: 20px;
}}
</style>

# Len Gillespie Consulting Services

<table width="100%" style="margin: 20px 0;">
<tr>
<td width="50%" style="background-color: #E8F4A3; padding: 15px; vertical-align: top;">

**Date:** {invoice_date}  
**Terms:** Net 30

**Len Gillespie**  
Online Banking:  
Account Number 205460753  
BSB Code 774-001

Email: len.gillespie@me.com

</td>
<td width="50%" style="background-color: #E8F4A3; padding: 15px; vertical-align: top;">

**Invoice:** {invoice_number}

**{client_info['name']}**  
{address_lines}  
"""
        
        if client_info['phone']:
            md += f"Home: {client_info['phone']}  \n"
        if client_info['mobile']:
            md += f"Mobile: {client_info['mobile']}  \n"
        if client_info['email']:
            md += f"Email: {client_info['email']}  \n"
        
        md += """
</td>
</tr>
</table>

---

| Hours | Details | Rate | Amount |
|:------|:--------|-----:|-------:|
"""
        
        for item in line_items:
            amount = item['hours'] * self.rate
            desc = item['description']
            md += f"| {item['hours']:.2f} | {item['date']} {desc} | ${self.rate} | ${amount:.2f} |\n"
        
        md += f"""
---

<div style="text-align: right; margin-top: 30px; font-size: 14pt;">

**Paid:** $0.00  
**Due:** ${total_amount:.2f}

</div>

---

<div style="text-align: center; margin-top: 40px; font-style: italic;">
Thank you for your Business!
</div>
"""
        
        return md
    
    def generate_invoice_number(self, client_name, date):
        """Generate invoice number in format: DDMMYYYYLASTNAME"""
        # Parse date
        dt = datetime.strptime(date, '%d/%m/%Y')
        date_part = dt.strftime('%d%m%Y')
        
        # Get last name
        last_name = client_name.split()[-1]
        
        return f"{date_part}{last_name}"

def main():
    """Main function - example usage"""
    
    if len(sys.argv) < 2:
        print("Usage: python3 generate_invoice.py <work_log_file> [--entries 'entry1' 'entry2' ...]")
        print("\nExample:")
        print("  python3 generate_invoice.py Tim_Boyce/work_log_2025.md --entries '## 09 October 2025...' '## 06-07/10/2025...'")
        sys.exit(1)
    
    work_log_file = sys.argv[1]
    
    # Example: Generate invoice for Tim Boyce
    generator = InvoiceGenerator()
    
    # Extract client info
    client_info = generator.extract_client_info(work_log_file)
    
    # Example line items (in real use, these would be extracted from work log)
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
    invoice_md = generator.generate_invoice_markdown(client_info, line_items, invoice_number)
    
    # Save to file
    output_file = f"invoice_{invoice_number}.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(invoice_md)
    
    print(f"✓ Generated invoice: {output_file}")
    print(f"✓ Client: {client_info['name']}")
    print(f"✓ Total: ${sum(item['hours'] * 110 for item in line_items):.2f}")
    print(f"\nNext: Convert to PDF with:")
    print(f"  pandoc {output_file} -o invoice_{invoice_number}.pdf --pdf-engine=wkhtmltopdf")

if __name__ == '__main__':
    main()
