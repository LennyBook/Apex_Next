#!/usr/bin/env python3
"""
Quick test script to click the Show More button in the OTHER Windsurf window.
This handles the multi-window scenario.
"""

import subprocess
import time

def run_applescript(script):
    """Execute AppleScript and return output."""
    try:
        result = subprocess.run(
            ['osascript', '-e', script],
            capture_output=True,
            text=True,
            timeout=30
        )
        print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
        return result.stdout.strip()
    except Exception as e:
        print(f"Exception: {e}")
        return ""

print("="*60)
print("TEST: Click Show More in Windsurf Window 2")
print("="*60)

# First, let's see what windows exist
print("\n1. Checking Windsurf windows...")
check_windows = '''
tell application "System Events"
    tell process "Windsurf"
        set windowCount to count of windows
        set windowList to ""
        repeat with i from 1 to windowCount
            set windowName to name of window i
            set windowList to windowList & "Window " & i & ": " & windowName & "\\n"
        end repeat
        return windowList
    end tell
end tell
'''
windows = run_applescript(check_windows)
print(f"Windows found:\n{windows}")

# Ask user which window has the old chat
print("\n" + "="*60)
window_num = input("Which window number has the old chat (usually 2)? [2]: ").strip()
if not window_num:
    window_num = "2"

print(f"\nTargeting window {window_num}...")

# Try to click Show More in that specific window
print("\n2. Attempting to click 'Show More' button...")
click_script = f'''
tell application "System Events"
    tell process "Windsurf"
        -- Bring Windsurf to front
        set frontmost to true
        delay 0.5
        
        -- Try to click window {window_num}
        try
            click window {window_num}
            delay 0.5
        end try
        
        -- Now try to find and click Show More button
        try
            set showMoreButton to first button whose title is "Show More"
            click showMoreButton
            return "SUCCESS: Clicked Show More"
        on error errMsg
            return "ERROR: " & errMsg
        end try
    end tell
end tell
'''

result = run_applescript(click_script)
print(f"\nResult: {result}")

if "SUCCESS" in result:
    print("\n✓ Successfully clicked 'Show More'!")
    print("Check the Windsurf window - did it load more history?")
else:
    print("\n✗ Could not click 'Show More'")
    print("\nTroubleshooting:")
    print("1. Make sure the window with old chat is visible")
    print("2. Make sure the 'Show More' button is visible")
    print("3. Try clicking it manually first to verify it works")
    print("4. The button text might be different (not 'Show More')")

print("\n" + "="*60)
