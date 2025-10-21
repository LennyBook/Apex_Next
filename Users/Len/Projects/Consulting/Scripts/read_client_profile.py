#!/usr/bin/env python3
"""
Read client profile data from profile markdown files

Extracts contact information, rates, and other details
for use in invoice generation.
"""

import re
from pathlib import Path
from typing import Dict, Optional

def read_client_profile(profile_path: str) -> Dict:
    """
    Read client profile from markdown file.
    
    Args:
        profile_path: Path to client profile .md file
        
    Returns:
        Dict with client information
    """
    with open(profile_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    profile = {
        'name': None,
        'address': [],
        'phone': None,
        'mobile': None,
        'email': None,
        'rate': 110,  # Default
        'invoice_prefix': None
    }
    
    # Extract name from title (first heading)
    name_match = re.search(r'^#\s+(.+?)\s*-\s*Client Profile', content, re.MULTILINE)
    if name_match:
        profile['name'] = name_match.group(1).strip()
    
    # Extract rate
    rate_match = re.search(r'\*\*Rate:\*\*\s*\$(\d+)', content)
    if rate_match:
        profile['rate'] = int(rate_match.group(1))
    
    # Extract address (lines after **Address:** until next section)
    address_match = re.search(
        r'\*\*Address:\*\*\s*\n((?:(?!\*\*).+\n?)+)',
        content,
        re.MULTILINE
    )
    if address_match:
        address_lines = address_match.group(1).strip().split('\n')
        profile['address'] = [line.strip() for line in address_lines if line.strip()]
    
    # Extract phone numbers (supports international format with + and -)
    phone_match = re.search(r'Home:\s*([\+0-9\s\-]+?)(?:\n|$)', content)
    if phone_match:
        profile['phone'] = phone_match.group(1).strip()
    
    mobile_match = re.search(r'Mobile:\s*([\+0-9\s\-]+?)(?:\n|$)', content)
    if mobile_match:
        profile['mobile'] = mobile_match.group(1).strip()
    
    # Extract email (prefer Primary, fallback to first email found)
    email_match = re.search(r'Primary:\s*([^\s\n]+@[^\s\n]+)', content)
    if not email_match:
        email_match = re.search(r'Email:\s*([^\s\n]+@[^\s\n]+)', content)
    if email_match:
        profile['email'] = email_match.group(1).strip()
    
    # Generate invoice prefix from name (first letters of first and last name)
    if profile['name']:
        parts = profile['name'].split()
        if len(parts) >= 2:
            profile['invoice_prefix'] = (parts[0][0] + parts[-1][0]).upper()
    
    return profile

def get_bronwyn_profile() -> Dict:
    """Convenience function to get Bronwyn's profile"""
    profile_path = Path(__file__).parent.parent / 'Clients/Bronwyn_Fitzpatrick/Bronwyn_Profile.md'
    return read_client_profile(str(profile_path))

# Test
if __name__ == '__main__':
    profile = get_bronwyn_profile()
    
    print("Client Profile:")
    print(f"  Name: {profile['name']}")
    print(f"  Address:")
    for line in profile['address']:
        print(f"    {line}")
    print(f"  Phone: {profile['phone']}")
    print(f"  Mobile: {profile['mobile']}")
    print(f"  Email: {profile['email']}")
    print(f"  Rate: ${profile['rate']}")
    print(f"  Invoice Prefix: {profile['invoice_prefix']}")
