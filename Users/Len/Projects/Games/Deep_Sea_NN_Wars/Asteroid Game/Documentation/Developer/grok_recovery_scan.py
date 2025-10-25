# grok_recovery_scan.py
import os
import datetime

# Set root directory
root_dir = "/Users/len/Downloads/Asteroid Game/"
output_file = f"grok_recovery_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

def scan_folder(directory, output_lines, depth=0):
    indent = "  " * depth
    for item in sorted(os.listdir(directory)):
        path = os.path.join(directory, item)
        if os.path.isdir(path):
            output_lines.append(f"{indent}[Folder] {item}/")
            scan_folder(path, output_lines, depth + 1)
        elif os.path.isfile(path) and (item.endswith('.txt') or item.endswith('.py')):
            output_lines.append(f"{indent}[File] {item}")
            output_lines.append(f"{indent}--- Contents of {item} ---")
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    output_lines.extend([f"{indent}{line.rstrip()}" for line in f.readlines()])
            except Exception as e:
                output_lines.append(f"{indent}Error reading {item}: {e}")
            output_lines.append(f"{indent}--- End of {item} ---")

# Generate recovery file
output_lines = [f"--- Grok Recovery Scan ---", f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S PST')}", f"Root: {root_dir}", ""]
output_lines.append("[Folder Structure and Contents]")
scan_folder(root_dir, output_lines)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write("\n".join(output_lines))

print(f"Recovery file saved as {output_file}")
