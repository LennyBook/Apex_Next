#!/usr/bin/env python3
"""
Paste-based extraction helper.
Since Windsurf blocks Cmd+A, you manually select and copy, then paste here.
"""

import sys
from pathlib import Path
from datetime import datetime

def save_chunk(content, chunk_num, output_dir):
    """Save content to file."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"chunk_{chunk_num:03d}_{timestamp}.md"
    filepath = output_dir / filename
    
    header = f"""---
source: Windsurf IDE (manual extraction - Windsurf blocks Cmd+A!)
extracted: {datetime.now().isoformat()}
chunk_number: {chunk_num}
note: Windsurf deliberately blocks text selection automation
---

# Windsurf Chat - Chunk {chunk_num}

"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(header + content)
    
    print(f"\n✓ Saved: {filename}")
    print(f"  Size: {len(content)} characters")
    print(f"  Lines: {len(content.splitlines())}")
    return filepath

print("""
╔══════════════════════════════════════════════════════════╗
║      PASTE-BASED EXTRACTION                              ║
║      Windsurf blocks Cmd+A - we work around it!          ║
╚══════════════════════════════════════════════════════════╝

DISCOVERED: Windsurf deliberately blocks:
  ❌ Cmd+A (select all) in chat panel
  ❌ Right-click → Copy
  ✅ Manual swipe + Cmd+C still works (can't block this!)

INSTRUCTIONS:
1. Go to other Windsurf window
2. Click "Show More" 3-5 times
3. Manually swipe/select the text
4. Cmd+C to copy
5. Come back here and paste (Cmd+V)
6. Press Ctrl+D when done pasting

This is hostile design by Windsurf to prevent data extraction!

Press Enter to start...
""")
input()

output_dir = "./extracted_chats"
chunk_num = 1

while True:
    print(f"\n{'='*60}")
    print(f"CHUNK {chunk_num}")
    print(f"{'='*60}")
    print("\nIn other Windsurf window:")
    print("  1. Click 'Show More' 3-5 times")
    print("  2. Manually swipe/select text")
    print("  3. Cmd+C to copy")
    print("  4. Come back here")
    print("\nPaste the content below, then press Ctrl+D:")
    print("(or type 'quit' to finish)")
    print("-" * 60)
    
    # Read multi-line input until Ctrl+D
    lines = []
    try:
        while True:
            line = input()
            if line.strip().lower() == 'quit':
                raise EOFError
            lines.append(line)
    except EOFError:
        pass
    
    content = '\n'.join(lines)
    
    if not content.strip():
        print("\n⚠ No content entered!")
        response = input("Continue? (y/n): ").strip().lower()
        if response != 'y':
            break
        continue
    
    # Check if user typed 'quit'
    if content.strip().lower() == 'quit':
        break
    
    # Save chunk
    filepath = save_chunk(content, chunk_num, output_dir)
    chunk_num += 1
    
    print(f"\n✓ Chunk saved!")
    print("\nExtract another chunk? (y/n): ")
    response = input().strip().lower()
    if response != 'y':
        break

print(f"\n{'='*60}")
print("EXTRACTION COMPLETE")
print(f"{'='*60}")
print(f"Total chunks: {chunk_num - 1}")
print(f"Output directory: {output_dir}")
print("\nFiles created:")
for f in sorted(Path(output_dir).glob("*.md")):
    size = f.stat().st_size
    print(f"  - {f.name} ({size} bytes)")

print(f"\n{'='*60}")
print("IMPORTANT DISCOVERY:")
print("Windsurf deliberately blocks Cmd+A and right-click copy!")
print("This is hostile design to prevent data extraction.")
print("Standard IDEs (VS Code, etc.) do NOT do this.")
print("This is another reason to leave Windsurf!")
print(f"{'='*60}")
