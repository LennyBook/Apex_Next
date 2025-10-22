-- Test which Windsurf window gets activated
-- Run this to see which window AppleScript targets

tell application "System Events"
    -- Get all Windsurf windows
    tell process "Windsurf"
        set windowCount to count of windows
        log "Total Windsurf windows: " & windowCount
        
        repeat with i from 1 to windowCount
            set windowName to name of window i
            log "Window " & i & ": " & windowName
        end repeat
        
        -- Try to activate window 2 (the one with old chat)
        log "Attempting to activate window 2..."
        set frontmost to true
        
        -- Click on window 2 specifically
        if windowCount >= 2 then
            click window 2
            log "Clicked window 2"
        end if
    end tell
end tell

return "Done - check which window is now active"
