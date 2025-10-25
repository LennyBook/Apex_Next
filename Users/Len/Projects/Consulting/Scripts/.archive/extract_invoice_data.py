#!/usr/bin/env python3
"""
Extract data from historical invoice PDFs
Creates structured database for analysis in Obsidian
"""

import re
import csv
import sys
from pathlib import Path
from datetime import datetime

try:
    import pdfplumber
except ImportError:
    print("Error: pdfplumber not installed")
    print("Install with: pip3 install pdfplumber")
    sys.exit(1)

class InvoiceExtractor:
    def __init__(self):
        self.rate = 110  # Default rate
        
    def extract_invoice_data(self, pdf_path):
        """Extract structured data from invoice PDF"""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                # Get first page text
                text = pdf.pages[0].extract_text()
                
                if not text:
                    return None
                
                # Extract data
                data = {
                    'pdf_path': str(pdf_path),
                    'filename': pdf_path.name,
                    'date': self.extract_date(text),
                    'invoice_number': self.extract_invoice_number(text),
                    'client': self.extract_client(text),
                    'total_amount': self.extract_amount(text),
                    'hours': self.extract_hours(text),
                    'services': self.extract_services(text),
                    'status': 'paid'  # Assume paid if in "Paid Invoices" folder
                }
                
                # Calculate rate if we have amount and hours
                if data['total_amount'] and data['hours']:
                    data['rate'] = round(data['total_amount'] / data['hours'], 2)
                else:
                    data['rate'] = None
                
                return data
                
        except Exception as e:
            print(f"Error processing {pdf_path.name}: {e}")
            return None
    
    def extract_date(self, text):
        """Extract invoice date"""
        # Pattern: "Date: 10/10/2025" or "Date:10/10/2025"
        patterns = [
            r'Date:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'Invoice Date:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            # Also try to find dates in format "10 October 2025"
            r'(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                if len(match.groups()) == 3:
                    # Month name format
                    day, month_name, year = match.groups()
                    month_num = datetime.strptime(month_name, '%B').month
                    return f"{int(day):02d}/{month_num:02d}/{year}"
                else:
                    # Numeric format
                    date_str = match.group(1)
                    # Normalize to DD/MM/YYYY
                    parts = re.split(r'[/-]', date_str)
                    if len(parts) == 3:
                        day, month, year = parts
                        if len(year) == 2:
                            year = '20' + year if int(year) < 50 else '19' + year
                        return f"{int(day):02d}/{int(month):02d}/{year}"
        
        return None
    
    def extract_invoice_number(self, text):
        """Extract invoice number"""
        # Pattern: "Invoice: 10102025TBoyce" or similar
        patterns = [
            r'Invoice:?\s*([A-Z0-9]+)',
            r'Invoice\s*#:?\s*([A-Z0-9]+)',
            r'Invoice Number:?\s*([A-Z0-9]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return None
    
    def extract_client(self, text):
        """Extract client name"""
        # Look for name after "To:" or in specific area
        # Pattern: Name is usually after "To" section
        
        # Try to find section after "To" or "Bill To"
        to_section = re.search(r'(?:To|Bill To|Client):?\s*\n\s*([A-Z][a-z]+ [A-Z][a-z]+)', text, re.MULTILINE)
        if to_section:
            return to_section.group(1)
        
        # Fallback: Look for common client names
        common_names = [
            'Bronwyn Fitzpatrick', 'Tim Boyce', 'Alison Hickey',
            'Jennifer Hole', 'Elizabeth Calnan', 'Rachel Hole',
            'Ann Hordern'
        ]
        
        for name in common_names:
            if name in text:
                return name
        
        return None
    
    def extract_amount(self, text):
        """Extract total amount"""
        # Pattern: "Due: $825.00" or "Total: $825.00"
        patterns = [
            r'Due:?\s*\$?([\d,]+\.?\d{0,2})',
            r'Total:?\s*\$?([\d,]+\.?\d{0,2})',
            r'Amount Due:?\s*\$?([\d,]+\.?\d{0,2})',
            r'Balance Due:?\s*\$?([\d,]+\.?\d{0,2})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                amount_str = match.group(1).replace(',', '')
                try:
                    return float(amount_str)
                except:
                    pass
        
        return None
    
    def extract_hours(self, text):
        """Extract total hours"""
        # Look for hours in table or summary
        # Pattern: "5.75" in Hours column or "Total Hours: 5.75"
        
        # Try total hours first
        total_match = re.search(r'Total Hours:?\s*([\d.]+)', text, re.IGNORECASE)
        if total_match:
            try:
                return float(total_match.group(1))
            except:
                pass
        
        # Try to sum hours from table
        hours_matches = re.findall(r'(\d+\.?\d*)\s+(?:hours?|hrs?)', text, re.IGNORECASE)
        if hours_matches:
            try:
                total = sum(float(h) for h in hours_matches)
                if total > 0:
                    return total
            except:
                pass
        
        return None
    
    def extract_services(self, text):
        """Extract services description"""
        # Look for Details column content
        # This is tricky - try to find text between "Details" and "Rate"
        
        details_section = re.search(r'Details\s+(.*?)\s+(?:Rate|\$\d+)', text, re.DOTALL)
        if details_section:
            services = details_section.group(1).strip()
            # Clean up
            services = re.sub(r'\s+', ' ', services)
            # Limit length
            if len(services) > 200:
                services = services[:200] + '...'
            return services
        
        return None
    
    def process_directory(self, invoice_dir, output_csv):
        """Process all PDFs in directory and create CSV database"""
        invoices = []
        errors = []
        
        print(f"Scanning: {invoice_dir}")
        pdf_files = list(Path(invoice_dir).rglob('*.pdf'))
        print(f"Found {len(pdf_files)} PDF files\n")
        
        for i, pdf_file in enumerate(pdf_files, 1):
            # Skip templates
            if 'TEMPLATE' in pdf_file.name.upper():
                continue
            
            print(f"[{i}/{len(pdf_files)}] Processing: {pdf_file.name}...", end=' ')
            
            data = self.extract_invoice_data(pdf_file)
            
            if data and data['date'] and data['total_amount']:
                invoices.append(data)
                print(f"✓ ${data['total_amount']:.2f}")
            else:
                errors.append(pdf_file.name)
                print("✗ Failed")
        
        # Write to CSV
        if invoices:
            with open(output_csv, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['date', 'client', 'invoice_number', 'hours', 'rate', 'total_amount', 'services', 'status', 'pdf_path']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(invoices)
            
            print(f"\n✓ Created database: {output_csv}")
            print(f"✓ Successfully processed: {len(invoices)} invoices")
            print(f"✗ Failed to process: {len(errors)} invoices")
            
            # Calculate totals
            total_amount = sum(inv['total_amount'] for inv in invoices if inv['total_amount'])
            total_hours = sum(inv['hours'] for inv in invoices if inv['hours'])
            
            print(f"\n📊 Summary:")
            print(f"   Total Revenue: ${total_amount:,.2f}")
            if total_hours:
                print(f"   Total Hours: {total_hours:,.1f}")
                print(f"   Average Rate: ${total_amount/total_hours:.2f}/hr")
            
            # Show errors
            if errors:
                print(f"\n⚠️  Failed files:")
                for err in errors[:10]:
                    print(f"   - {err}")
                if len(errors) > 10:
                    print(f"   ... and {len(errors)-10} more")
        else:
            print("\n✗ No invoices successfully processed")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 extract_invoice_data.py <invoice_directory> [output.csv]")
        print("\nExample:")
        print("  python3 extract_invoice_data.py '/Users/len/Apex/Projects/Finances/Invoicing/Stored/Paid Invoices' invoices_database.csv")
        sys.exit(1)
    
    invoice_dir = sys.argv[1]
    output_csv = sys.argv[2] if len(sys.argv) > 2 else 'invoices_database.csv'
    
    extractor = InvoiceExtractor()
    extractor.process_directory(invoice_dir, output_csv)

if __name__ == '__main__':
    main()
