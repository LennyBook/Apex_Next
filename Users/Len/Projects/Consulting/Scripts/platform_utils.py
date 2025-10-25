#!/usr/bin/env python3
"""
Cross-platform utility functions for file operations and PDF generation.
Works on macOS, Windows, and Linux.
"""

import platform
import subprocess
from pathlib import Path


def get_os():
    """Get current operating system."""
    return platform.system()


def open_file(file_path):
    """Open a file with the default application."""
    file_path = str(file_path)
    current_os = get_os()
    
    try:
        if current_os == 'Darwin':
            subprocess.Popen(['open', file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif current_os == 'Windows':
            subprocess.Popen(['start', '', file_path], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen(['xdg-open', file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Could not open file: {e}")


def open_file_with_app(file_path, app_name):
    """Open a file with a specific application."""
    file_path = str(file_path)
    current_os = get_os()
    
    try:
        if current_os == 'Darwin':
            subprocess.Popen(['open', '-a', app_name, file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif current_os == 'Windows':
            subprocess.Popen([app_name, file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen([app_name.lower(), file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Could not open file with {app_name}: {e}")
        open_file(file_path)


def html_to_pdf(html_file, pdf_file):
    """
    Convert HTML to PDF using Playwright (cross-platform, reliable).
    
    Returns:
        bool: True if successful, False otherwise
    """
    html_file = Path(html_file)
    pdf_file = Path(pdf_file)
    
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            # Load HTML file
            page.goto(f'file://{html_file.absolute()}')
            
            # Wait for page to fully load
            page.wait_for_load_state('networkidle')
            
            # Generate PDF with print settings
            page.pdf(
                path=str(pdf_file),
                format='A4',
                print_background=True,
                margin={'top': '0mm', 'right': '0mm', 'bottom': '0mm', 'left': '0mm'}
            )
            
            browser.close()
            
        return pdf_file.exists() and pdf_file.stat().st_size > 1000
        
    except ImportError:
        print("⚠️  Playwright not installed. Install with: pip install playwright && playwright install chromium")
        return False
    except Exception as e:
        print(f"⚠️  PDF generation error: {e}")
        return False


def focus_terminal():
    """Bring terminal/console window to focus (macOS only)."""
    if get_os() == 'Darwin':
        try:
            subprocess.run(
                ['osascript', '-e', 'tell application "Terminal" to activate'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass
