#!/usr/bin/env python3
"""
Task to Invoice Category Mapper

Analyzes completed tasks and automatically generates invoice categories.
Maintains professional, generic descriptions suitable for client billing.
"""

import re
from typing import List, Set

# Category keywords mapping
# Keywords are lowercase for case-insensitive matching
CATEGORY_KEYWORDS = {
    'End-user Support': [
        'help', 'assist', 'show', 'discuss', 'session', 'facetime',
        'explain', 'guide', 'support', 'resolve', 'fix', 'issue',
        'problem', 'troubleshoot', 'attend'
    ],
    'Training': [
        'training', 'teach', 'learn', 'lesson', 'demonstrate',
        'instruction', 'tutorial', 'practice', 'skill'
    ],
    'Testing': [
        'test', 'verify', 'check', 'ensure', 'validate',
        'confirm', 'review', 'inspect'
    ],
    'Systems configuration': [
        'setup', 'configure', 'install', 'settings', 'system',
        'configuration', 'adjust', 'customize', 'optimize'
    ],
    'Security configuration': [
        'password', '1password', 'security', 'login', 'wifi',
        'banking', 'bank', 'payment', 'secure', 'authentication',
        'qr code', 'access', 'credential'
    ],
    'Data/File Setup': [
        'file', 'document', 'organize', 'folder', 'spreadsheet',
        'data', 'pages', 'numbers', 'organize', 'management',
        'tasks list', 'tasks file'
    ],
    'Remote Support': [
        'remote', 'sms', 'off-session', 'remotely', 'via remote'
    ],
    'Communications': [
        'email', 'sms', 'contacts', 'messages', 'messaging',
        'communication', 'teams', 'microsoft teams'
    ],
    'Health tracking setup': [
        'blood pressure', 'health', 'medical', 'bp', 'bp reading',
        'health file', 'health record', 'dietician', 'doctor'
    ],
    'Software updates': [
        'upgrade', 'update', 'software', 'app update', 'chrome',
        'browser', 'application'
    ],
    'Device setup': [
        'iphone', 'ipad', 'mac', 'device', 'phone', 'tablet',
        'computer', 'apple'
    ],
    'Accessibility': [
        'hover text', 'accessibility', 'display', 'keyboard',
        'onscreen keyboard', 'text size', 'zoom'
    ],
    'Wellness': [
        'yoga', 'relax', 'breathing', 'somersault', 'exercise',
        'relaxation', 'wellness', 'calm'
    ],
}

def extract_tasks_from_text(text: str) -> List[str]:
    """
    Extract task descriptions from markdown text.
    Looks for completed tasks with checkmarks.
    """
    tasks = []
    # Match lines like: - [x] Task description ✅ 2025-10-03
    pattern = r'-\s*\[x\]\s*(.+?)(?:✅|\u2705)'
    matches = re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE)
    
    for match in matches:
        task = match.group(1).strip()
        tasks.append(task)
    
    return tasks

def categorize_tasks(tasks: List[str], max_categories: int = 4) -> Set[str]:
    """
    Analyze tasks and return relevant invoice categories.
    Returns a set of category names, limited to most relevant.
    
    Args:
        tasks: List of task descriptions
        max_categories: Maximum number of categories to return (default 4)
    """
    # Score each category based on keyword matches
    category_scores = {category: 0 for category in CATEGORY_KEYWORDS.keys()}
    
    # Convert all tasks to lowercase for matching
    tasks_lower = [task.lower() for task in tasks]
    combined_text = ' '.join(tasks_lower)
    
    # Score each category
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in combined_text:
                category_scores[category] += 1
    
    # Get categories with scores > 0, sorted by score
    scored_categories = [(cat, score) for cat, score in category_scores.items() if score > 0]
    scored_categories.sort(key=lambda x: x[1], reverse=True)
    
    # Take top N categories
    top_categories = [cat for cat, score in scored_categories[:max_categories]]
    
    # Always include "End-user Support" if we have a Facetime session
    # (unless "Remote Support" is the only category)
    if top_categories and 'Remote Support' not in top_categories:
        if 'End-user Support' not in top_categories:
            # Replace lowest scoring category with End-user Support
            if len(top_categories) >= max_categories:
                top_categories[-1] = 'End-user Support'
            else:
                top_categories.append('End-user Support')
    
    # If no categories found, default to End-user Support
    if not top_categories:
        top_categories = ['End-user Support']
    
    return set(top_categories)

def format_categories_for_invoice(categories: Set[str], hours: float) -> str:
    """
    Format categories into invoice line item format.
    
    Args:
        categories: Set of category names
        hours: Total hours for this line item
        
    Returns:
        Formatted string like "End-user Support. Training. Systems configuration. (6.75 hours)"
    """
    # Define priority order for categories
    priority_order = [
        'End-user Support',
        'Remote Support',
        'Training',
        'Testing',
        'Systems configuration',
        'Security configuration',
        'Data/File Setup',
        'Communications',
        'Software updates',
        'Device setup',
        'Accessibility',
        'Health tracking setup',
        'Wellness'
    ]
    
    # Sort categories by priority, then alphabetically for any not in the list
    def sort_key(cat):
        try:
            return (0, priority_order.index(cat))
        except ValueError:
            return (1, cat)
    
    sorted_categories = sorted(categories, key=sort_key)
    
    # Join with periods
    categories_str = '. '.join(sorted_categories)
    
    # Add hours
    return f"{categories_str}. ({hours:.2f} hours)"

def generate_invoice_line_item(date: str, tasks_text: str, hours: float) -> str:
    """
    Generate complete invoice line item from tasks.
    
    Args:
        date: Date in DD/MM/YYYY format
        tasks_text: Markdown text containing tasks
        hours: Total hours
        
    Returns:
        Complete line item like "03/10/2025: End-user Support. Training. (6.75 hours)"
    """
    tasks = extract_tasks_from_text(tasks_text)
    categories = categorize_tasks(tasks)
    formatted = format_categories_for_invoice(categories, hours)
    
    return f"{date}: {formatted}"

def analyze_session_text(session_text: str) -> dict:
    """
    Analyze a complete session section and return invoice data.
    
    Args:
        session_text: Full markdown text of a session
        
    Returns:
        Dict with date, hours, categories, and formatted line item
    """
    # Extract date from session heading
    date_match = re.search(r'#### 📆.*?(\d{2}/\d{2}/\d{4})', session_text)
    date = date_match.group(1) if date_match else "Unknown"
    
    # Extract hours from Time and Remote fields
    time_match = re.search(r'\*\*Time:\*\*.*?\[(\d+:\d+)\].*?\[(\d+:\d+)\]', session_text)
    remote_match = re.search(r'\*\*Remote:\*\*.*?\[([\d.]+)\]', session_text)
    
    # Calculate total hours (simplified - you may want more robust parsing)
    total_hours = 0.0
    if time_match:
        start = time_match.group(1)
        end = time_match.group(2)
        # Simple hour calculation (you may want to improve this)
        start_h = int(start.split(':')[0])
        end_h = int(end.split(':')[0])
        total_hours = end_h - start_h
    
    if remote_match:
        total_hours += float(remote_match.group(1))
    
    # Extract tasks
    tasks = extract_tasks_from_text(session_text)
    categories = categorize_tasks(tasks)
    
    # Generate line item
    line_item = generate_invoice_line_item(date, session_text, total_hours)
    
    return {
        'date': date,
        'hours': total_hours,
        'categories': sorted(categories),
        'line_item': line_item,
        'tasks_found': len(tasks)
    }

# Example usage
if __name__ == '__main__':
    # Test with sample tasks
    sample_tasks = """
    **Tasks:**
    - [x] Bank Login/Payment issue - resolved ✅ 2025-10-03
    - [x] QR Code for Home Wifi - check 1Password iPad ✅ 2025-10-03
    - [x] Reset WiFi to Fitzpatrick with combo 2.4 and 5G ✅ 2025-10-03
    - [x] Tasks file input issues - Fixed via Remote ✅ 2025-10-03
    - [x] Prepped blood pressure reading for the weekend ✅ 2025-10-03
    """
    
    print("Sample Tasks:")
    print(sample_tasks)
    print("\nExtracted Categories:")
    
    tasks = extract_tasks_from_text(sample_tasks)
    categories = categorize_tasks(tasks)
    
    print(f"Tasks found: {len(tasks)}")
    print(f"Categories: {', '.join(sorted(categories))}")
    print(f"\nFormatted for invoice:")
    print(format_categories_for_invoice(categories, 6.75))
    print(f"\nComplete line item:")
    print(generate_invoice_line_item("03/10/2025", sample_tasks, 6.75))
