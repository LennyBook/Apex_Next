-- Inspect all UI elements in Windsurf window 2
-- This will help us find the exact button properties

tell application "System Events"
    tell process "Windsurf"
        set frontmost to true
        delay 0.5
        
        try
            click window 2
            delay 0.5
        end try
        
        -- Get all buttons in window 2
        set buttonList to ""
        try
            set allButtons to buttons of window 2
            set buttonCount to count of allButtons
            set buttonList to "Found " & buttonCount & " buttons in window 2:\\n\\n"
            
            repeat with i from 1 to buttonCount
                set btn to item i of allButtons
                try
                    set btnTitle to title of btn
                    set btnDesc to description of btn
                    set btnRole to role of btn
                    set buttonList to buttonList & "Button " & i & ":\\n"
                    set buttonList to buttonList & "  Title: " & btnTitle & "\\n"
                    set buttonList to buttonList & "  Description: " & btnDesc & "\\n"
                    set buttonList to buttonList & "  Role: " & btnRole & "\\n\\n"
                on error
                    set buttonList to buttonList & "Button " & i & ": (could not read properties)\\n\\n"
                end try
            end repeat
        on error errMsg
            set buttonList to "Error getting buttons: " & errMsg
        end try
        
        return buttonList
    end tell
end tell
