-- Deep inspection of Windsurf UI to find Show More button

tell application "System Events"
    tell process "Windsurf"
        set frontmost to true
        delay 0.5
        
        try
            click window 2
            delay 0.5
        end try
        
        set output to "=== DEEP UI INSPECTION ===\\n\\n"
        
        -- Try to find all UI elements recursively
        try
            -- Get all groups in window 2
            set allGroups to groups of window 2
            set output to output & "Found " & (count of allGroups) & " groups\\n\\n"
            
            -- Look through first few groups for buttons
            repeat with i from 1 to (count of allGroups)
                if i > 10 then exit repeat -- Limit to first 10 groups
                
                set grp to item i of allGroups
                try
                    set grpDesc to description of grp
                    set output to output & "Group " & i & ": " & grpDesc & "\\n"
                    
                    -- Try to find buttons in this group
                    try
                        set grpButtons to buttons of grp
                        set output to output & "  Has " & (count of grpButtons) & " buttons\\n"
                        
                        repeat with j from 1 to (count of grpButtons)
                            set btn to item j of grpButtons
                            try
                                set btnTitle to title of btn
                                set btnDesc to description of btn
                                if btnTitle is not missing value then
                                    set output to output & "    Button: '" & btnTitle & "'\\n"
                                else
                                    set output to output & "    Button: " & btnDesc & "\\n"
                                end if
                            end try
                        end repeat
                    end try
                    
                    set output to output & "\\n"
                end try
            end repeat
            
        on error errMsg
            set output to output & "Error: " & errMsg & "\\n"
        end try
        
        return output
    end tell
end tell
