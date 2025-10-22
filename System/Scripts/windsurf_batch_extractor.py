#!/usr/bin/env python3
"""
Windsurf Batch Chat Extractor
Extracts multiple chats from Windsurf by navigating through chat history.

Usage:
    python windsurf_batch_extractor.py --num-chats 10 --output-dir /path/to/output
"""

import subprocess
import time
import os
import sys
from pathlib import Path
from datetime import datetime
import argparse
import json


class WindsurfBatchExtractor:
    """Batch extracts multiple chats from Windsurf."""
    
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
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
        except Exception as e:
            print(f"Error running AppleScript: {e}")
            return ""
    
    def activate_windsurf(self):
        """Bring Windsurf to front."""
        script = '''
        tell application "Windsurf" to activate
        delay 0.5
        '''
        self.run_applescript(script)
    
    def click_show_more(self) -> bool:
        """Click Show More button. Returns True if clicked."""
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                try
                    click button "Show More"
                    return "clicked"
                on error
                    return "not_found"
                end try
            end tell
        end tell
        '''
        result = self.run_applescript(script)
        return result == "clicked"
    
    def expand_chat_fully(self, max_clicks: int = 100) -> int:
        """Expand chat by clicking Show More until done."""
        print("→ Expanding chat history...")
        clicks = 0
        
        for i in range(max_clicks):
            if self.click_show_more():
                clicks += 1
                print(f"  ✓ Click {clicks}")
                time.sleep(1)
            else:
                break
        
        print(f"✓ Fully expanded ({clicks} clicks)")
        return clicks
    
    def select_and_copy_chat(self) -> str:
        """Select all and copy chat content."""
        # Select all
        script1 = '''
        tell application "System Events"
            tell process "Windsurf"
                keystroke "a" using command down
                delay 0.5
            end tell
        end tell
        '''
        self.run_applescript(script1)
        
        # Copy
        script2 = '''
        tell application "System Events"
            tell process "Windsurf"
                keystroke "c" using command down
                delay 0.5
            end tell
        end tell
        '''
        self.run_applescript(script2)
        
        # Get clipboard
        script3 = 'the clipboard as text'
        content = self.run_applescript(script3)
        
        return content
    
    def save_chat(self, content: str, chat_num: int):
        """Save chat to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"chat_{chat_num:03d}_{timestamp}.md"
        filepath = self.output_dir / filename
        
        header = f"""---
source: Windsurf IDE
extracted: {datetime.now().isoformat()}
chat_number: {chat_num}
---

# Windsurf Chat {chat_num}

"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(header + content)
        
        self.extracted_chats.append({
            'number': chat_num,
            'filename': filename,
            'size': len(content)
        })
        
        print(f"✓ Saved: {filename} ({len(content)} chars)")
        return filepath
    
    def navigate_to_next_chat(self) -> bool:
        """
        Navigate to next chat in history.
        This is IDE-specific and may need adjustment.
        """
        # Try clicking on chat history list
        # This will need to be customized based on Windsurf's UI
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                -- Try to navigate to next chat
                -- This is a placeholder - needs UI inspection
                key code 125 -- Down arrow
                delay 0.5
                return "navigated"
            end tell
        end tell
        '''
        result = self.run_applescript(script)
        return result == "navigated"
    
    def extract_multiple_chats(self, num_chats: int):
        """Extract multiple chats."""
        print(f"\n{'='*60}")
        print(f"BATCH EXTRACTION: {num_chats} chats")
        print(f"{'='*60}\n")
        
        self.activate_windsurf()
        time.sleep(1)
        
        for i in range(1, num_chats + 1):
            print(f"\n--- Chat {i}/{num_chats} ---")
            
            # Expand current chat
            self.expand_chat_fully()
            
            # Extract content
            content = self.select_and_copy_chat()
            
            if content:
                self.save_chat(content, i)
            else:
                print(f"⚠ No content for chat {i}")
            
            # Navigate to next chat (if not last)
            if i < num_chats:
                print("→ Navigating to next chat...")
                if not self.navigate_to_next_chat():
                    print("⚠ Could not navigate to next chat")
                    break
                time.sleep(1)
        
        # Save report
        self.save_report()
        self.print_summary()
    
    def save_report(self):
        """Save extraction report."""
        report_file = self.output_dir / "extraction_report.json"
        report = {
            'extraction_date': datetime.now().isoformat(),
            'total_chats': len(self.extracted_chats),
            'chats': self.extracted_chats
        }
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n✓ Report saved: {report_file}")
    
    def print_summary(self):
        """Print summary."""
        print(f"\n{'='*60}")
        print("EXTRACTION COMPLETE")
        print(f"{'='*60}")
        print(f"Total chats: {len(self.extracted_chats)}")
        print(f"Output dir: {self.output_dir}")


def main():
    parser = argparse.ArgumentParser(description="Batch extract Windsurf chats")
    parser.add_argument('--num-chats', type=int, default=1, help='Number of chats to extract')
    parser.add_argument('--output-dir', default='./windsurf_chats_extracted', help='Output directory')
    args = parser.parse_args()
    
    print("""
╔══════════════════════════════════════════════════════════╗
║      WINDSURF BATCH CHAT EXTRACTOR                       ║
╚══════════════════════════════════════════════════════════╝
""")
    
    print("⚠ SETUP REQUIRED:")
    print("1. Open Windsurf")
    print("2. Open the chat panel")
    print("3. Navigate to the first chat you want to extract")
    print("4. Grant accessibility permissions to Terminal")
    print("   (System Settings → Privacy & Security → Accessibility)")
    print("\nPress Enter when ready...")
    input()
    
    extractor = WindsurfBatchExtractor(args.output_dir)
    
    try:
        extractor.extract_multiple_chats(args.num_chats)
    except KeyboardInterrupt:
        print("\n\n⚠ Interrupted by user")
        extractor.print_summary()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
