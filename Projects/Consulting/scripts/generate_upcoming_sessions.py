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
    
    template = f"""### Session: {day_name} {session_date}
**Time:** 6:00 AM - xxx = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice:** Not Created | Sent: TBA | Paid: TBA

**Completed:**
- [ ] See [[#📋 Ongoing Tasks|Ongoing Tasks]]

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
