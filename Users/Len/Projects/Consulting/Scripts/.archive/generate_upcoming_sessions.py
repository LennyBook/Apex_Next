#!/usr/bin/env python3
"""
Generate upcoming session entries for client files.
Creates session placeholders for the next N weeks.
"""

import sys
from datetime import datetime, timedelta

def generate_sessions(start_date, num_weeks=4, day_of_week=0):
    """
    Generate session entries for upcoming weeks.
    
    Args:
        start_date: Starting date (datetime object)
        num_weeks: Number of weeks to generate (default 4)
        day_of_week: Day of week (0=Monday, 6=Sunday)
    
    Returns:
        String with formatted session entries
    """
    sessions = []
    current = start_date
    
    # Adjust to next occurrence of day_of_week
    days_ahead = day_of_week - current.weekday()
    if days_ahead < 0:
        days_ahead += 7
    current = current + timedelta(days=days_ahead)
    
    for i in range(num_weeks):
        session_date = current + timedelta(weeks=i)
        date_str = session_date.strftime("%d/%m/%Y")
        day_name = session_date.strftime("%A")
        
        # Format for checklist
        sessions.append(f"- [ ] Session: {day_name} {date_str} - 6:00 AM / 4:00 PM Sydney (@{session_date.strftime('%Y-%m-%d')} 06:00)")
    
    return "\n".join(sessions)

def generate_session_template(session_date):
    """
    Generate a full session template entry.
    
    Args:
        session_date: Date string in format DD/MM/YYYY
    
    Returns:
        String with formatted session template
    """
    # Parse date
    dt = datetime.strptime(session_date, "%d/%m/%Y")
    day_name = dt.strftime("%A")
    day_num = dt.strftime("%d")
    month_abbr = dt.strftime("%b")
    year = dt.strftime("%Y")
    
    template = f"""#### 📆 {day_name} {day_num} {month_abbr} {year}
**Actions:** <a href="obsidian://shell-commands?vault=Apex_Next&execute=fmrd5w5068" title="Generate invoice from unbilled sessions"><big>💰 Generate Invoice</big></a> **·** <a href="obsidian://shell-commands?vault=Apex_Next&execute=PLACEHOLDER" title="Move uncompleted tasks and mark session complete"><big>✅ Complete Session</big></a>

**Session Status:** Open

**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid

**Reminders:**
- Aim to do a Yoga Session During today's Session
- Attend to **Bronwyns Tasks Lists 2025**
- Check [[#📋 Ongoing Tasks|Ongoing Tasks]] Section for WIP

**Together:** [<small><span style="color: #9370DB; font-weight: bold;">START</span></small>] to [<small><span style="color: #9370DB; font-weight: bold;">END</span></small>]
**Standalone:** [<small><span style="color: #9370DB; font-weight: bold;">START</span></small>] to [<small><span style="color: #9370DB; font-weight: bold;">END</span></small>]

**Invoice Line Items:**
- {session_date}: End-user Support. Training. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)
- {session_date}: Remote Support. Systems configuration. <small>[Auto-generated from tasks]</small> (X.X hours)

**Tasks:**
- [ ] xxx
- [ ] xxx
- [ ] xxx

**Notes:**

---
"""
    return template

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Generate upcoming session list:")
        print("    python generate_upcoming_sessions.py list [num_weeks]")
        print("  Generate session template:")
        print("    python generate_upcoming_sessions.py template DD/MM/YYYY")
        sys.exit(1)
    
    mode = sys.argv[1]
    
    if mode == "list":
        num_weeks = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        today = datetime.now()
        print(generate_sessions(today, num_weeks, day_of_week=0))  # 0 = Monday
    
    elif mode == "template":
        if len(sys.argv) < 3:
            print("Error: Please provide date in format DD/MM/YYYY")
            sys.exit(1)
        session_date = sys.argv[2]
        print(generate_session_template(session_date))
    
    else:
        print(f"Error: Unknown mode '{mode}'. Use 'list' or 'template'")
        sys.exit(1)
