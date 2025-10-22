#!/usr/bin/env python3
"""
Windsurf Chat Extractor
Automates extraction of chat history from Windsurf IDE using AppleScript and UI automation.

Usage:
    python windsurf_chat_extractor.py --output-dir /path/to/output

Requirements:
    - Windsurf must be running
    - Chat panel must be visible
    - macOS accessibility permissions for Terminal/Python
"""

import subprocess
import time
import os
import sys
from pathlib import Path
from datetime import datetime
import argparse
import json


class WindsurfChatExtractor:
    """Extracts chat history from Windsurf IDE using UI automation."""
    
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.chat_count = 0
        self.extracted_chats = []
        
    def run_applescript(self, script: str) -> str:
        """Execute AppleScript and return output."""
        try:
            result = subprocess.run(
                ['osascript', '-e', script],
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode != 0:
                print(f"AppleScript error: {result.stderr}")
                return ""
            return result.stdout.strip()
        except subprocess.TimeoutExpired:
            print("AppleScript timeout")
            return ""
        except Exception as e:
            print(f"Error running AppleScript: {e}")
            return ""
    
    def check_windsurf_running(self) -> bool:
        """Check if Windsurf is running."""
        script = '''
        tell application "System Events"
            return (name of processes) contains "Windsurf"
        end tell
        '''
        result = self.run_applescript(script)
        return result.lower() == "true"
    
    def activate_windsurf(self):
        """Bring Windsurf to front."""
        script = '''
        tell application "Windsurf" to activate
        delay 0.5
        '''
        self.run_applescript(script)
        print("✓ Activated Windsurf")
    
    def click_show_more_button(self) -> bool:
        """
        Click the 'Show More' button in Windsurf chat.
        Returns True if button was found and clicked.
        """
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                try
                    -- Look for "Show More" button
                    set showMoreButton to first button whose title is "Show More"
                    click showMoreButton
                    return "clicked"
                on error
                    return "not_found"
                end try
            end tell
        end tell
        '''
        result = self.run_applescript(script)
        return result == "clicked"
    
    def scroll_chat_up(self, amount: int = 5):
        """Scroll chat panel up to load more history."""
        script = f'''
        tell application "System Events"
            tell process "Windsurf"
                -- Simulate scroll up
                repeat {amount} times
                    key code 126 -- Up arrow
                    delay 0.1
                end repeat
            end tell
        end tell
        '''
        self.run_applescript(script)
    
    def select_all_chat_text(self):
        """Select all text in the chat panel."""
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                keystroke "a" using command down
                delay 0.5
            end tell
        end tell
        '''
        self.run_applescript(script)
        print("✓ Selected all chat text")
    
    def copy_to_clipboard(self):
        """Copy selected text to clipboard."""
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                keystroke "c" using command down
                delay 0.5
            end tell
        end tell
        '''
        self.run_applescript(script)
        print("✓ Copied to clipboard")
    
    def get_clipboard_content(self) -> str:
        """Get current clipboard content."""
        script = '''
        the clipboard as text
        '''
        return self.run_applescript(script)
    
    def save_chat(self, content: str, chat_number: int):
        """Save chat content to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"windsurf_chat_{chat_number:03d}_{timestamp}.md"
        filepath = self.output_dir / filename
        
        # Add metadata header
        header = f"""---
source: Windsurf IDE
extracted: {datetime.now().isoformat()}
chat_number: {chat_number}
---

# Windsurf Chat {chat_number}

"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(header + content)
        
        print(f"✓ Saved chat to: {filepath}")
        self.extracted_chats.append({
            'number': chat_number,
            'filename': filename,
            'timestamp': timestamp,
            'size': len(content)
        })
        
        return filepath
    
    def extract_current_chat(self) -> str:
        """Extract the currently visible chat."""
        print("\n→ Extracting current chat...")
        
        # Select all text
        self.select_all_chat_text()
        
        # Copy to clipboard
        self.copy_to_clipboard()
        
        # Get clipboard content
        content = self.get_clipboard_content()
        
        if not content:
            print("⚠ No content extracted")
            return ""
        
        print(f"✓ Extracted {len(content)} characters")
        return content
    
    def click_show_more_until_done(self, max_clicks: int = 100) -> int:
        """
        Click 'Show More' button repeatedly until it's gone.
        Returns number of clicks performed.
        """
        print("\n→ Expanding chat history...")
        clicks = 0
        
        for i in range(max_clicks):
            print(f"  Attempt {i+1}/{max_clicks}...", end=" ")
            
            if self.click_show_more_button():
                clicks += 1
                print("✓ Clicked 'Show More'")
                time.sleep(1)  # Wait for content to load
            else:
                print("✗ Button not found (fully expanded)")
                break
        
        print(f"✓ Expanded chat with {clicks} clicks")
        return clicks
    
    def extract_single_chat(self, chat_number: int = 1):
        """Extract a single chat conversation."""
        print(f"\n{'='*60}")
        print(f"EXTRACTING CHAT {chat_number}")
        print(f"{'='*60}")
        
        # Activate Windsurf
        self.activate_windsurf()
        time.sleep(1)
        
        # Click Show More until fully expanded
        self.click_show_more_until_done()
        
        # Extract the chat
        content = self.extract_current_chat()
        
        if content:
            # Save to file
            filepath = self.save_chat(content, chat_number)
            self.chat_count += 1
            return filepath
        else:
            print("⚠ No content to save")
            return None
    
    def save_extraction_report(self):
        """Save a report of extracted chats."""
        report_file = self.output_dir / "extraction_report.json"
        
        report = {
            'extraction_date': datetime.now().isoformat(),
            'total_chats': self.chat_count,
            'chats': self.extracted_chats
        }
        
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n✓ Saved extraction report to: {report_file}")
    
    def print_summary(self):
        """Print extraction summary."""
        print(f"\n{'='*60}")
        print("EXTRACTION COMPLETE")
        print(f"{'='*60}")
        print(f"Total chats extracted: {self.chat_count}")
        print(f"Output directory: {self.output_dir}")
        print(f"\nFiles created:")
        for chat in self.extracted_chats:
            print(f"  - {chat['filename']} ({chat['size']} chars)")


def main():
    parser = argparse.ArgumentParser(
        description="Extract chat history from Windsurf IDE"
    )
    parser.add_argument(
        '--output-dir',
        default='./windsurf_chats_extracted',
        help='Directory to save extracted chats (default: ./windsurf_chats_extracted)'
    )
    parser.add_argument(
        '--chat-number',
        type=int,
        default=1,
        help='Chat number to extract (default: 1)'
    )
    
    args = parser.parse_args()
    
    print("""
╔══════════════════════════════════════════════════════════╗
║         WINDSURF CHAT EXTRACTOR                          ║
║         Automated Chat History Extraction                ║
╚══════════════════════════════════════════════════════════╝
""")
    
    # Create extractor
    extractor = WindsurfChatExtractor(args.output_dir)
    
    # Check if Windsurf is running
    if not extractor.check_windsurf_running():
        print("❌ Error: Windsurf is not running")
        print("Please start Windsurf and open the chat panel, then try again.")
        sys.exit(1)
    
    print("✓ Windsurf is running")
    
    # Check accessibility permissions
    print("\n⚠ IMPORTANT: Make sure Terminal/Python has accessibility permissions")
    print("  System Settings → Privacy & Security → Accessibility")
    print("  Add Terminal (or your Python environment)")
    print("\nPress Enter when ready to start extraction...")
    input()
    
    try:
        # Extract the chat
        extractor.extract_single_chat(args.chat_number)
        
        # Save report
        extractor.save_extraction_report()
        
        # Print summary
        extractor.print_summary()
        
    except KeyboardInterrupt:
        print("\n\n⚠ Extraction interrupted by user")
        extractor.print_summary()
    except Exception as e:
        print(f"\n❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
