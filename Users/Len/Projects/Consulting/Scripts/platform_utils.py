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
    Convert HTML to PDF using platform-specific tools.
    
    Returns:
        bool: True if successful, False otherwise
    """
    html_file = Path(html_file)
    pdf_file = Path(pdf_file)
    current_os = get_os()
    
    if current_os == 'Darwin':
        try:
            result = subprocess.run(
                ['cupsfilter', str(html_file)],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                timeout=10
            )
            if result.returncode == 0 and result.stdout:
                with open(pdf_file, 'wb') as f:
                    f.write(result.stdout)
                return True
        except Exception:
            return False
    
    elif current_os == 'Windows':
        try:
            result = subprocess.run(
                ['wkhtmltopdf', str(html_file), str(pdf_file)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=10
            )
            return result.returncode == 0
        except FileNotFoundError:
            print("wkhtmltopdf not found. Install from: https://wkhtmltopdf.org/")
            return False
        except Exception:
            return False
    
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
