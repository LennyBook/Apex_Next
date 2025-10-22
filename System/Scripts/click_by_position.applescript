-- Click at a specific position in Windsurf window 2
-- This works when accessibility APIs don't expose the button

tell application "System Events"
    tell process "Windsurf"
        set frontmost to true
        delay 0.5
        
        -- Click window 2 to focus it
        try
            click window 2
            delay 0.5
        end try
        
        -- Get window 2 position and size
        set winPosition to position of window 2
        set winSize to size of window 2
        
        set winX to item 1 of winPosition
        set winY to item 2 of winPosition
        set winWidth to item 1 of winSize
        set winHeight to item 2 of winSize
        
        -- Calculate center-top position (where Show More button likely is)
        -- Button appears to be centered horizontally, near the top
        set clickX to winX + (winWidth / 2)
        set clickY to winY + 80 -- Adjust this if button is higher/lower
        
        set output to "Window position: " & winX & ", " & winY & "\\n"
        set output to output & "Window size: " & winWidth & " x " & winHeight & "\\n"
        set output to output & "Click position: " & clickX & ", " & clickY & "\\n\\n"
        set output to output & "Attempting to click...\\n"
        
        -- Use cliclick to click at exact coordinates
        -- First, let's just return the coordinates
        return output & "Run this command to click:\\ncliclick c:" & clickX & "," & clickY
    end tell
end tell
