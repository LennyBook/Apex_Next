#!/usr/bin/env python3
"""
File: markdown_to_pdf.py
Purpose: Converts Markdown files to PDF
Author: Len with Cascade AI
Version: 1.0.0
Created: 2025-09-24
Modified: 2025-09-24
Status: Active
Project: Apex_System
Tags: ['#Tools', '#File_Conversion']
"""

import os
import sys
import argparse
import logging
import subprocess
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger('markdown_to_pdf')

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        # Check for pandoc
        result = subprocess.run(['which', 'pandoc'], capture_output=True, text=True)
        if result.returncode != 0:
            logger.error("Pandoc is not installed. Please install it with: brew install pandoc")
            return False
        
        # Check for wkhtmltopdf
        result = subprocess.run(['which', 'wkhtmltopdf'], capture_output=True, text=True)
        if result.returncode != 0:
            logger.error("wkhtmltopdf is not installed. Please install it with: brew install wkhtmltopdf")
            return False
        
        return True
    except Exception as e:
        logger.error(f"Error checking dependencies: {e}")
        return False

def markdown_to_pdf(markdown_file, output_pdf=None):
    """Convert Markdown file to PDF using pandoc and wkhtmltopdf"""
    try:
        # Determine output path if not provided
        if output_pdf is None:
            output_pdf = os.path.splitext(markdown_file)[0] + '.pdf'
        
        # Convert markdown to PDF using pandoc
        logger.info(f"Converting {markdown_file} to {output_pdf}")
        result = subprocess.run(
            ['pandoc', markdown_file, '-o', output_pdf],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            logger.info(f"Successfully converted {markdown_file} to {output_pdf}")
            return True
        else:
            logger.error(f"Error converting {markdown_file} to PDF: {result.stderr}")
            return False
    
    except Exception as e:
        logger.error(f"Error converting Markdown to PDF: {e}")
        return False

def main():
    """Main function to parse arguments and execute commands"""
    parser = argparse.ArgumentParser(description="Convert Markdown files to PDF")
    parser.add_argument("input_file", help="Input Markdown file")
    parser.add_argument("--output", help="Output PDF file (default: same name with .pdf extension)")
    args = parser.parse_args()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Convert markdown to PDF
    if markdown_to_pdf(args.input_file, args.output):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
