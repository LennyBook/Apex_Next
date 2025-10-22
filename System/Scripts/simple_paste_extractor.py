#!/usr/bin/env python3
"""
Simple paste extractor - just paste and type END when done.
"""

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
source: Windsurf IDE (manual extraction)
extracted: {datetime.now().isoformat()}
chunk_number: {chunk_num}
---

# Windsurf Chat - Chunk {chunk_num}

"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(header + content)
    
    print(f"\n✓ Saved: {filename}")
    print(f"  Size: {len(content)} characters")
    return filepath

print("""
╔══════════════════════════════════════════════════════════╗
║      SIMPLE PASTE EXTRACTOR                              ║
╚══════════════════════════════════════════════════════════╝

INSTRUCTIONS:
1. Go to other Windsurf window
2. Click "Show More" 3-5 times
3. Manually swipe/select text
4. Cmd+C to copy
5. Come back here and paste (Cmd+V)
6. Type END on a new line when done
7. Press Enter

Press Enter to start...
""")
input()

output_dir = "./extracted_chats"
chunk_num = 1

while True:
    print(f"\n{'='*60}")
    print(f"CHUNK {chunk_num}")
    print(f"{'='*60}")
    print("\nPaste content below.")
    print("Type END on a new line when finished, then press Enter:")
    print("-" * 60)
    
    # Read lines until user types END
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
    
    content = '\n'.join(lines)
    
    if not content.strip():
        print("\n⚠ No content entered!")
        continue
    
    # Save chunk
    filepath = save_chunk(content, chunk_num, output_dir)
    chunk_num += 1
    
    print(f"\n✓ Chunk {chunk_num - 1} saved!")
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
