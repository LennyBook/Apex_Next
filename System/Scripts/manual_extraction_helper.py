#!/usr/bin/env python3
"""
Manual extraction helper - you click Show More, we extract the content.
This is the simplest approach when UI automation doesn't work.
"""

import subprocess
import time
from pathlib import Path
from datetime import datetime

def get_clipboard():
    """Get clipboard content."""
    result = subprocess.run(
        ['pbpaste'],
        capture_output=True,
        text=True
    )
    return result.stdout

def save_chunk(content, chunk_num, output_dir):
    """Save content to file."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"chunk_{chunk_num:03d}_{timestamp}.md"
    filepath = output_dir / filename
    
    header = f"""---
source: Windsurf IDE (manual extraction)
extracted: {datetime.now().isoformat()}
chunk_number: {chunk_num}
---

# Windsurf Chat - Chunk {chunk_num}

"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(header + content)
    
    print(f"✓ Saved: {filename} ({len(content)} chars)")
    return filepath

print("""
╔══════════════════════════════════════════════════════════╗
║      MANUAL EXTRACTION HELPER                            ║
║      You click, we save!                                 ║
╚══════════════════════════════════════════════════════════╝

INSTRUCTIONS:
1. Go to the other Windsurf window (with old chat)
2. Click "Show More" button 3-5 times
3. Select all text (Cmd+A)
4. Copy (Cmd+C)
5. Come back here and press Enter

The script will save what you copied as a chunk.
Repeat until you've extracted all history!

Press Enter to start...
""")
input()

output_dir = "./manual_extraction"
chunk_num = 1

while True:
    print(f"\n{'='*60}")
    print(f"CHUNK {chunk_num}")
    print(f"{'='*60}")
    print("\nGo to other Windsurf window and:")
    print("  1. Click 'Show More' 3-5 times")
    print("  2. Cmd+A (select all)")
    print("  3. Cmd+C (copy)")
    print("  4. Come back here")
    print("\nPress Enter when ready (or 'q' to quit): ")
    
    response = input().strip().lower()
    if response == 'q':
        break
    
    # Get clipboard content
    print("\nReading clipboard...")
    content = get_clipboard()
    
    if not content:
        print("⚠ Clipboard is empty!")
        continue
    
    # Save chunk
    save_chunk(content, chunk_num, output_dir)
    chunk_num += 1
    
    print(f"\n✓ Chunk {chunk_num - 1} saved!")
    print("\nContinue? (Enter for yes, 'q' to quit): ")
    if input().strip().lower() == 'q':
        break

print(f"\n{'='*60}")
print("EXTRACTION COMPLETE")
print(f"{'='*60}")
print(f"Total chunks: {chunk_num - 1}")
print(f"Output directory: {output_dir}")
print("\nFiles created:")
for f in sorted(Path(output_dir).glob("*.md")):
    print(f"  - {f.name}")
