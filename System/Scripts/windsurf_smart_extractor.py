#!/usr/bin/env python3
"""
Windsurf Smart Chat Extractor
Extracts chat history in chunks to avoid UI crashes and handle large histories.

Strategy:
1. Click "Show More" N times (configurable, default 5)
2. Extract visible content
3. Save as chunk
4. Continue clicking and extracting
5. Deduplicate overlapping content
6. Merge chunks into complete history

Usage:
    python windsurf_smart_extractor.py --clicks-per-chunk 5 --output-dir ./extracted
"""

import subprocess
import time
import os
import sys
from pathlib import Path
from datetime import datetime
import argparse
import json
import hashlib


class WindsurfSmartExtractor:
    """Smart chunked extraction to avoid UI crashes."""
    
    def __init__(self, output_dir: str, clicks_per_chunk: int = 5):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.clicks_per_chunk = clicks_per_chunk
        self.chunks = []
        self.seen_content_hashes = set()
        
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
    
    def click_show_more_n_times(self, n: int) -> int:
        """Click Show More N times. Returns actual clicks performed."""
        clicks = 0
        for i in range(n):
            if self.click_show_more():
                clicks += 1
                print(f"  ✓ Click {clicks}/{n}")
                time.sleep(1.5)  # Wait for content to load
            else:
                print(f"  ✗ Button not found after {clicks} clicks")
                break
        return clicks
    
    def select_and_copy(self) -> str:
        """Select all and copy content."""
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
    
    def get_content_hash(self, content: str) -> str:
        """Get hash of content for deduplication."""
        return hashlib.md5(content.encode()).hexdigest()
    
    def save_chunk(self, content: str, chunk_num: int):
        """Save chunk to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"chunk_{chunk_num:03d}_{timestamp}.md"
        filepath = self.output_dir / "chunks" / filename
        filepath.parent.mkdir(exist_ok=True)
        
        header = f"""---
source: Windsurf IDE
extracted: {datetime.now().isoformat()}
chunk_number: {chunk_num}
content_hash: {self.get_content_hash(content)}
---

"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(header + content)
        
        print(f"✓ Saved chunk {chunk_num}: {len(content)} chars")
        
        self.chunks.append({
            'number': chunk_num,
            'filename': filename,
            'size': len(content),
            'hash': self.get_content_hash(content)
        })
        
        return filepath
    
    def extract_chunk(self, chunk_num: int, clicks: int) -> tuple[str, bool]:
        """
        Extract one chunk.
        Returns (content, button_still_exists)
        """
        print(f"\n→ Extracting chunk {chunk_num}...")
        
        # Click Show More N times
        print(f"  Clicking 'Show More' {clicks} times...")
        actual_clicks = self.click_show_more_n_times(clicks)
        button_exists = actual_clicks == clicks
        
        # Extract content
        print("  Extracting content...")
        content = self.select_and_copy()
        
        if content:
            # Check if we've seen this content before (reached the end)
            content_hash = self.get_content_hash(content)
            if content_hash in self.seen_content_hashes:
                print("  ⚠ Duplicate content detected - reached end of history")
                return content, False
            
            self.seen_content_hashes.add(content_hash)
            
            # Save chunk
            self.save_chunk(content, chunk_num)
            
            return content, button_exists
        else:
            print("  ⚠ No content extracted")
            return "", False
    
    def refresh_ui(self):
        """
        Refresh the UI to prevent crashes.
        This closes and reopens the chat panel.
        """
        print("\n→ Refreshing UI to prevent crash...")
        
        # Close chat panel (Cmd+Shift+P, then type "close panel")
        # This is a placeholder - adjust based on actual Windsurf shortcuts
        script = '''
        tell application "System Events"
            tell process "Windsurf"
                -- Try to close and reopen chat panel
                -- This may need adjustment based on Windsurf's actual shortcuts
                keystroke "w" using {command down}
                delay 1
            end tell
        end tell
        '''
        self.run_applescript(script)
        time.sleep(2)
        
        print("✓ UI refreshed")
    
    def extract_with_chunking(self, max_chunks: int = 20, refresh_every: int = 5):
        """
        Extract chat history in chunks.
        
        Args:
            max_chunks: Maximum number of chunks to extract
            refresh_every: Refresh UI every N chunks (0 = never)
        """
        print(f"\n{'='*60}")
        print(f"SMART CHUNKED EXTRACTION")
        print(f"{'='*60}")
        print(f"Clicks per chunk: {self.clicks_per_chunk}")
        print(f"Max chunks: {max_chunks}")
        print(f"Refresh every: {refresh_every} chunks" if refresh_every > 0 else "No refresh")
        print(f"{'='*60}\n")
        
        self.activate_windsurf()
        time.sleep(1)
        
        chunk_num = 1
        button_exists = True
        
        while chunk_num <= max_chunks and button_exists:
            print(f"\n{'─'*60}")
            print(f"CHUNK {chunk_num}/{max_chunks}")
            print(f"{'─'*60}")
            
            # Extract chunk
            content, button_exists = self.extract_chunk(
                chunk_num, 
                self.clicks_per_chunk
            )
            
            if not content:
                print("No content - stopping extraction")
                break
            
            # Refresh UI periodically to prevent crashes
            if refresh_every > 0 and chunk_num % refresh_every == 0:
                self.refresh_ui()
            
            chunk_num += 1
            
            # Small delay between chunks
            time.sleep(2)
        
        print(f"\n{'='*60}")
        print(f"Extraction complete: {len(self.chunks)} chunks")
        print(f"{'='*60}\n")
    
    def merge_chunks(self):
        """
        Merge chunks into complete history.
        Handles overlapping content intelligently.
        """
        print("\n→ Merging chunks into complete history...")
        
        if not self.chunks:
            print("⚠ No chunks to merge")
            return None
        
        # Read all chunks
        chunk_contents = []
        for chunk in self.chunks:
            filepath = self.output_dir / "chunks" / chunk['filename']
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                # Remove YAML frontmatter
                if content.startswith('---'):
                    parts = content.split('---', 2)
                    if len(parts) >= 3:
                        content = parts[2].strip()
                chunk_contents.append(content)
        
        # For now, just concatenate (simple approach)
        # TODO: Implement smart deduplication of overlapping content
        merged = "\n\n" + "="*60 + "\n\n".join(chunk_contents)
        
        # Save merged file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        merged_file = self.output_dir / f"complete_history_{timestamp}.md"
        
        header = f"""---
source: Windsurf IDE
extracted: {datetime.now().isoformat()}
total_chunks: {len(self.chunks)}
extraction_method: smart_chunked
---

# Complete Windsurf Chat History

Extracted in {len(self.chunks)} chunks to avoid UI crashes.

"""
        
        with open(merged_file, 'w', encoding='utf-8') as f:
            f.write(header + merged)
        
        print(f"✓ Merged file saved: {merged_file}")
        print(f"  Total size: {len(merged)} characters")
        
        return merged_file
    
    def save_report(self):
        """Save extraction report."""
        report_file = self.output_dir / "extraction_report.json"
        
        report = {
            'extraction_date': datetime.now().isoformat(),
            'total_chunks': len(self.chunks),
            'clicks_per_chunk': self.clicks_per_chunk,
            'chunks': self.chunks
        }
        
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"✓ Report saved: {report_file}")
    
    def print_summary(self):
        """Print extraction summary."""
        print(f"\n{'='*60}")
        print("EXTRACTION SUMMARY")
        print(f"{'='*60}")
        print(f"Total chunks extracted: {len(self.chunks)}")
        print(f"Output directory: {self.output_dir}")
        print(f"\nChunks:")
        for chunk in self.chunks:
            print(f"  - {chunk['filename']}: {chunk['size']} chars")


def main():
    parser = argparse.ArgumentParser(
        description="Smart chunked extraction from Windsurf"
    )
    parser.add_argument(
        '--output-dir',
        default='./windsurf_extracted',
        help='Output directory'
    )
    parser.add_argument(
        '--clicks-per-chunk',
        type=int,
        default=5,
        help='Number of "Show More" clicks per chunk (default: 5)'
    )
    parser.add_argument(
        '--max-chunks',
        type=int,
        default=20,
        help='Maximum number of chunks to extract (default: 20)'
    )
    parser.add_argument(
        '--refresh-every',
        type=int,
        default=5,
        help='Refresh UI every N chunks to prevent crashes (0=never, default: 5)'
    )
    parser.add_argument(
        '--no-merge',
        action='store_true',
        help='Skip merging chunks into complete history'
    )
    
    args = parser.parse_args()
    
    print("""
╔══════════════════════════════════════════════════════════╗
║      WINDSURF SMART CHAT EXTRACTOR                       ║
║      Chunked extraction to avoid UI crashes              ║
╚══════════════════════════════════════════════════════════╝
""")
    
    print("⚠ SETUP:")
    print("1. Open Windsurf")
    print("2. Open the chat panel")
    print("3. Navigate to the chat you want to extract")
    print("4. Grant accessibility permissions to Terminal")
    print("\nPress Enter when ready...")
    input()
    
    extractor = WindsurfSmartExtractor(
        args.output_dir,
        clicks_per_chunk=args.clicks_per_chunk
    )
    
    try:
        # Extract in chunks
        extractor.extract_with_chunking(
            max_chunks=args.max_chunks,
            refresh_every=args.refresh_every
        )
        
        # Merge chunks (unless disabled)
        if not args.no_merge:
            extractor.merge_chunks()
        
        # Save report
        extractor.save_report()
        
        # Print summary
        extractor.print_summary()
        
    except KeyboardInterrupt:
        print("\n\n⚠ Interrupted by user")
        extractor.print_summary()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
