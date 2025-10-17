#!/usr/bin/env python3
"""
Sentinel Session Template Validator
Validates session template structure and placeholder usage
"""

import re
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


class SessionTemplateValidator:
    """Validates client session templates"""
    
    def __init__(self, apex_root: Path):
        self.apex_root = Path(apex_root)
        
    def parse_session(self, content: str, session_heading: str) -> Dict[str, Any]:
        """
        Parse a session block and validate structure
        
        Expected format:
        ### 📆 Session Monday 17/11/2025
        **Time:** xxx - xxx  
        **Hours:** xxx in-person · xxx remote · xxx total  
        **Invoice:** Not Created
        
        **Completed:**
        - [ ] TBA
        """
        # Extract session date
        date_match = re.search(r'(\d{2}/\d{2}/\d{4})', session_heading)
        session_date = date_match.group(1) if date_match else None
        
        # Find the session block (from heading to next heading or separator)
        session_pattern = re.escape(session_heading) + r'(.*?)(?=###|---|\Z)'
        session_match = re.search(session_pattern, content, re.DOTALL)
        
        if not session_match:
            return {"error": "Could not parse session block"}
        
        session_block = session_match.group(1)
        
        # Check for required fields
        has_time = bool(re.search(r'\*\*Time:\*\*', session_block))
        has_remote = bool(re.search(r'\*\*Remote:\*\*', session_block))
        has_invoice = bool(re.search(r'\*\*Invoice:\*\*', session_block))
        has_completed = bool(re.search(r'\*\*Completed:\*\*', session_block))
        
        # Extract time if filled
        time_match = re.search(r'\*\*Time:\*\* (.+)', session_block)
        time_value = time_match.group(1).strip() if time_match else None
        
        # Extract hours if filled
        hours_match = re.search(r'\*\*Hours:\*\* (.+)', session_block)
        hours_value = hours_match.group(1).strip() if hours_match else None
        
        # Check for placeholders (but ignore TBA in invoice Sent/Paid fields)
        has_xxx = 'xxx' in session_block
        has_brackets = '[START]' in session_block or '[END]' in session_block or '[HOURS]' in session_block
        # Check for placeholders in Time or Remote fields specifically
        time_has_placeholder = (time_value and ('[START]' in time_value or '[END]' in time_value or 'xxx' in time_value or 'TBA' in time_value)) if time_value else False
        remote_match = re.search(r'\*\*Remote:\*\* ([^\*]+)', session_block)
        remote_value = remote_match.group(1).strip() if remote_match else None
        remote_has_placeholder = (remote_value and ('[HOURS]' in remote_value or 'xxx' in remote_value)) if remote_value else False
        has_tba = time_has_placeholder or remote_has_placeholder or 'Not Created' in session_block
        
        # Validate hours calculation if filled
        calculation_valid = None
        if hours_value and 'xxx' not in hours_value:
            # Parse: "5.75 in-person · 1.0 remote · 6.75 total"
            numbers = re.findall(r'(\d+\.?\d*)', hours_value)
            if len(numbers) >= 3:
                in_person = float(numbers[0])
                remote = float(numbers[1])
                total = float(numbers[2])
                expected_total = in_person + remote
                calculation_valid = abs(total - expected_total) < 0.01
        
        return {
            "date": session_date,
            "has_time": has_time,
            "has_remote": has_remote,
            "has_invoice": has_invoice,
            "has_completed": has_completed,
            "has_placeholders": has_xxx or has_tba or has_brackets,
            "time_value": time_value,
            "remote_value": remote_value,
            "calculation_valid": calculation_valid,
            "is_template": has_brackets or has_xxx or time_has_placeholder or remote_has_placeholder
        }
    
    def validate_client_dashboard(self, dashboard_path: Path) -> Dict[str, Any]:
        """Validate all sessions in a client dashboard"""
        
        if not dashboard_path.exists():
            return {"error": f"Dashboard not found: {dashboard_path}"}
        
        content = dashboard_path.read_text()
        
        # Find all session headings
        session_headings = re.findall(r'### 📆 Session[^\n]+', content)
        
        sessions = []
        issues = []
        
        for heading in session_headings:
            session_data = self.parse_session(content, heading)
            session_data['heading'] = heading
            sessions.append(session_data)
            
            # Check for issues
            if not session_data.get('has_time'):
                issues.append(f"{heading}: Missing **Time:** field")
            
            if not session_data.get('has_remote'):
                issues.append(f"{heading}: Missing **Remote:** field")
            
            if not session_data.get('has_invoice'):
                issues.append(f"{heading}: Missing **Invoice:** field")
            
            if session_data.get('calculation_valid') is False:
                issues.append(f"{heading}: Hours calculation incorrect")
            
            # Check if past session still has placeholders
            if session_data.get('date'):
                try:
                    session_date = datetime.strptime(session_data['date'], '%d/%m/%Y')
                    if session_date < datetime.now() and session_data.get('has_placeholders'):
                        issues.append(f"{heading}: Past session still has xxx/TBA placeholders")
                except:
                    pass
        
        return {
            "file": str(dashboard_path.relative_to(self.apex_root)),
            "total_sessions": len(sessions),
            "template_sessions": sum(1 for s in sessions if s.get('is_template')),
            "completed_sessions": sum(1 for s in sessions if not s.get('is_template')),
            "issues": issues,
            "sessions": sessions
        }
    
    def scan_all_clients(self) -> Dict[str, Any]:
        """Scan all client dashboards"""
        
        # Find all markdown files in client directories (new naming: Client_Name.md)
        client_dashboards = list(self.apex_root.glob("Projects/Consulting/Clients/*/*.md"))
        # Filter out backup files
        client_dashboards = [d for d in client_dashboards if not d.name.endswith('.backup')]
        
        results = []
        total_issues = 0
        
        for dashboard in client_dashboards:
            result = self.validate_client_dashboard(dashboard)
            if result.get('issues'):
                total_issues += len(result['issues'])
            results.append(result)
        
        return {
            "total_dashboards": len(results),
            "total_issues": total_issues,
            "dashboards": results
        }


def main():
    """Run session template validation"""
    import sys
    
    apex_root = Path(__file__).parent.parent.parent
    validator = SessionTemplateValidator(apex_root)
    
    # Determine what to scan
    if len(sys.argv) > 1:
        # Specific client dashboard
        dashboard_path = Path(sys.argv[1])
        if not dashboard_path.is_absolute():
            dashboard_path = apex_root / dashboard_path
        
        print(f"🔍 Validating: {dashboard_path.name}")
        print()
        
        result = validator.validate_client_dashboard(dashboard_path)
        
        print(f"📊 Session Analysis:")
        print(f"   Total sessions: {result['total_sessions']}")
        print(f"   Template sessions: {result['template_sessions']}")
        print(f"   Completed sessions: {result['completed_sessions']}")
        
        if result['issues']:
            print(f"\n⚠️  Issues Found ({len(result['issues'])}):")
            for issue in result['issues']:
                print(f"   {issue}")
        else:
            print(f"\n✅ No issues found!")
    
    else:
        # Scan all clients
        print(f"🔍 Scanning all client dashboards...")
        print()
        
        results = validator.scan_all_clients()
        
        print(f"📊 Overall Statistics:")
        print(f"   Dashboards scanned: {results['total_dashboards']}")
        print(f"   Total issues: {results['total_issues']}")
        
        if results['total_issues'] > 0:
            print(f"\n⚠️  Issues by Dashboard:")
            for dashboard in results['dashboards']:
                if dashboard.get('issues'):
                    print(f"\n   {dashboard['file']}:")
                    for issue in dashboard['issues']:
                        print(f"      {issue}")
        else:
            print(f"\n✅ All dashboards valid!")


if __name__ == "__main__":
    main()
