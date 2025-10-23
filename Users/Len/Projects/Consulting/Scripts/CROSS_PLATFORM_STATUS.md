# Cross-Platform Compatibility Status

## ✅ Already Cross-Platform (No Changes Needed)

These scripts use only Python standard library and file operations:

- `complete_session.py` - File operations only
- `extract_invoice_data.py` - PDF parsing
- `generate_invoice.py` - HTML generation (library)
- `generate_line_items.py` - Text processing
- `generate_upcoming_sessions.py` - Date calculations
- `merge_client_histories.py` - File operations
- `move_completed_tasks.py` - File operations
- `read_client_profile.py` - File reading
- `split_computer_work_2025.py` - File operations
- `task_to_category_mapping.py` - Text processing

## ✅ Updated for Cross-Platform

- `generate_invoice_with_line_items.py` - Main invoice script
  - ✅ PDF generation: macOS (cupsfilter), Windows (wkhtmltopdf)
  - ✅ File opening: platform-specific commands
  - ✅ Terminal focus: macOS only (graceful skip on Windows)

## ⚠️ Needs Update

- `generate_invoice_interactive.py` - Uses `open` command
- `generate_invoice_auto.py` - Uses `open` command  
- `generate_invoice_by_date.py` - Uses `open` command

## Platform-Specific Code Patterns

### File Opening
```python
import platform

current_os = platform.system()

if current_os == 'Darwin':  # macOS
    subprocess.Popen(['open', file_path])
elif current_os == 'Windows':
    subprocess.Popen(['start', '', file_path], shell=True)
else:  # Linux
    subprocess.Popen(['xdg-open', file_path])
```

### PDF Generation
```python
if current_os == 'Darwin':
    # Use cupsfilter (built-in)
    subprocess.run(['cupsfilter', html_file], stdout=pdf_file)
elif current_os == 'Windows':
    # Use wkhtmltopdf (install: https://wkhtmltopdf.org/)
    subprocess.run(['wkhtmltopdf', html_file, pdf_file])
```

### Terminal/Window Focus (Optional)
```python
if current_os == 'Darwin':
    # macOS: AppleScript to focus Terminal
    subprocess.run(['osascript', '-e', 'tell application "Terminal" to activate'])
# Windows: Not needed (console stays focused)
```

## Windows Setup Requirements

When porting to Windows:
1. Install wkhtmltopdf: `winget install wkhtmltopdf`
2. All Python scripts work as-is (platform detection is automatic)
3. File paths use `pathlib.Path` (cross-platform by default)

## Game Development Note

Python game development (Pygame, Pyglet, etc.) is inherently cross-platform:
- Same code runs on macOS, Windows, Linux
- No OS-specific APIs needed
- Just package differently for each platform
