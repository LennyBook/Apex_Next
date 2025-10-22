#!/usr/bin/env python3
"""
Try clicking Show More using keyboard navigation instead of mouse.
This often works better with Electron apps.
"""

import subprocess
import time

def run_applescript(script):
    """Execute AppleScript."""
    result = subprocess.run(
        ['osascript', '-e', script],
        capture_output=True,
        text=True,
        timeout=30
    )
    print(result.stdout)
    if result.stderr:
        print(f"Error: {result.stderr}")
    return result.stdout.strip()

print("="*60)
print("KEYBOARD-BASED CLICKING TEST")
print("="*60)

# Focus window 2
print("\n1. Focusing Windsurf window 2...")
focus_script = '''
tell application "System Events"
    tell process "Windsurf"
        set frontmost to true
        delay 0.5
        click window 2
        delay 0.5
    end tell
end tell
'''
run_applescript(focus_script)

print("\n2. Trying keyboard shortcuts to click Show More...")

# Try different approaches
approaches = [
    ("Tab navigation + Enter", '''
tell application "System Events"
    tell process "Windsurf"
        -- Try tabbing to the button
        keystroke tab
        delay 0.3
        keystroke tab
        delay 0.3
        -- Press Enter to click
        keystroke return
        delay 0.5
    end tell
end tell
'''),
    ("Space key (might click focused element)", '''
tell application "System Events"
    tell process "Windsurf"
        keystroke space
        delay 0.5
    end tell
end tell
'''),
    ("Click at top center of window", '''
tell application "System Events"
    tell process "Windsurf"
        set winPos to position of window 2
        set winSize to size of window 2
        set clickX to (item 1 of winPos) + ((item 1 of winSize) / 2)
        set clickY to (item 2 of winPos) + 80
        
        -- This requires cliclick or similar tool
        -- For now, just return coordinates
        return "Would click at: " & clickX & ", " & clickY
    end tell
end tell
''')
]

for name, script in approaches:
    print(f"\nTrying: {name}")
    result = run_applescript(script)
    print(f"Result: {result}")
    
    response = input("Did it work? (y/n/skip): ").strip().lower()
    if response == 'y':
        print(f"\n✓ SUCCESS! {name} worked!")
        break
    elif response == 'skip':
        continue
    else:
        print("Trying next approach...")

print("\n" + "="*60)
