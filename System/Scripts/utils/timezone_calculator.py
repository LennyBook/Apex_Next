#!/usr/bin/env python3
"""
Universal Timezone Calculator with Automatic DST Handling

Uses Python's zoneinfo (built-in since Python 3.9) to handle timezone conversions
with automatic DST adjustments for any timezone worldwide.

Works for both Len and Jana's consulting workflows.
"""

from zoneinfo import ZoneInfo
from datetime import datetime, time as dt_time
import sys


def calculate_meeting_time(date_str, time_str, from_tz_str, to_tz_str):
    """
    Calculate meeting time across timezones with automatic DST handling
    
    Args:
        date_str: Date in ISO format "YYYY-MM-DD" (e.g., "2025-10-27")
        time_str: Time in 24-hour format "HH:MM" (e.g., "06:00" or "18:00")
        from_tz_str: Source timezone (e.g., "Europe/Bratislava")
        to_tz_str: Target timezone (e.g., "Australia/Sydney")
    
    Returns:
        dict with converted time and metadata
        {
            'target_time': '16:00',
            'target_date': '2025-10-27',
            'time_difference': '+10 hours',
            'source_tz': 'Europe/Bratislava',
            'target_tz': 'Australia/Sydney',
            'source_dst': True/False,
            'target_dst': True/False
        }
    """
    try:
        # Parse input
        year, month, day = map(int, date_str.split('-'))
        hour, minute = map(int, time_str.split(':'))
        
        # Create datetime in source timezone
        from_tz = ZoneInfo(from_tz_str)
        to_tz = ZoneInfo(to_tz_str)
        
        source_dt = datetime(year, month, day, hour, minute, tzinfo=from_tz)
        
        # Convert to target timezone
        target_dt = source_dt.astimezone(to_tz)
        
        # Calculate time difference
        offset_seconds = target_dt.utcoffset().total_seconds() - source_dt.utcoffset().total_seconds()
        offset_hours = int(offset_seconds / 3600)
        offset_sign = '+' if offset_hours >= 0 else ''
        
        # Check DST status
        source_dst = bool(source_dt.dst())
        target_dst = bool(target_dt.dst())
        
        return {
            'target_time': target_dt.strftime('%H:%M'),
            'target_date': target_dt.strftime('%Y-%m-%d'),
            'time_difference': f'{offset_sign}{offset_hours} hours',
            'source_tz': from_tz_str,
            'target_tz': to_tz_str,
            'source_dst': source_dst,
            'target_dst': target_dst,
            'source_datetime': source_dt.strftime('%Y-%m-%d %H:%M %Z'),
            'target_datetime': target_dt.strftime('%Y-%m-%d %H:%M %Z')
        }
    
    except Exception as e:
        return {
            'error': str(e),
            'message': 'Failed to calculate timezone conversion'
        }


def format_for_calendar(date_str, time_str, from_tz_str, to_tz_str, client_name):
    """
    Format timezone info for calendar event notes
    
    Returns formatted string for calendar notes section
    """
    result = calculate_meeting_time(date_str, time_str, from_tz_str, to_tz_str)
    
    if 'error' in result:
        return f"⚠️ Error calculating timezone: {result['error']}"
    
    # Determine which timezone is client's
    if 'Bratislava' in from_tz_str or 'Prague' in from_tz_str:
        # You are the source, client is target
        client_time = result['target_time']
        client_tz = result['target_tz']
    else:
        # Client is source, you are target
        client_time = time_str
        client_tz = from_tz_str
    
    return f"""📍 Client Time: {client_time} ({client_tz})
⏰ Time Difference: {result['time_difference']}"""


def main():
    """
    Command-line interface for timezone calculator
    
    Usage:
        python timezone_calculator.py "2025-10-27" "06:00" "Europe/Bratislava" "Australia/Sydney"
    """
    if len(sys.argv) != 5:
        print("Usage: timezone_calculator.py DATE TIME FROM_TZ TO_TZ")
        print("Example: timezone_calculator.py '2025-10-27' '06:00' 'Europe/Bratislava' 'Australia/Sydney'")
        sys.exit(1)
    
    date_str = sys.argv[1]
    time_str = sys.argv[2]
    from_tz = sys.argv[3]
    to_tz = sys.argv[4]
    
    result = calculate_meeting_time(date_str, time_str, from_tz, to_tz)
    
    if 'error' in result:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)
    
    print(f"✅ Timezone Conversion:")
    print(f"   Source: {result['source_datetime']}")
    print(f"   Target: {result['target_datetime']}")
    print(f"   Time Difference: {result['time_difference']}")
    print(f"   Source DST: {'Yes' if result['source_dst'] else 'No'}")
    print(f"   Target DST: {'Yes' if result['target_dst'] else 'No'}")


if __name__ == '__main__':
    main()
