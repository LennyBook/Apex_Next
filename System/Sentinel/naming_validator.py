#!/usr/bin/env python3
"""
Sentinel Naming Convention Validator
Checks if files follow Apex naming conventions: Word_Word_Word.ext
"""

import re
from pathlib import Path
from typing import List, Dict, Any
from collections import defaultdict


class NamingValidator:
    """Validates file naming conventions"""
    
    # Exceptions: Files that are allowed to break conventions
    EXCEPTIONS = {
        'README.md', 'DECISIONS.md', 'LICENSE', '.gitignore',
        'NEXT_ACTION.md', 'COMMIT_CONTEXT.md',
        '__init__.py', '__pycache__'
    }
    
    # Patterns for valid names
    VALID_PATTERNS = [
        r'^[A-Z][a-z]+(_[A-Z][a-z]+)*\.(md|py|sh|txt|json|csv|html|css|js)$',  # Word_Word.ext
        r'^[A-Z_]+\.md$',  # ALL_CAPS.md (like DECISIONS.md)
        r'^[a-z_]+\.(py|sh)$',  # snake_case for scripts
        r'^\d{4}-\d{2}-\d{2}.*\.md$',  # Date-prefixed files
        r'^\..*$',  # Hidden files (., ..)
    ]
    
    def __init__(self, apex_root: Path):
        self.apex_root = Path(apex_root)
        
    def is_valid_name(self, filename: str) -> tuple[bool, str]:
        """
        Check if filename follows conventions
        
        Returns: (is_valid, reason)
        """
        # Check exceptions first
        if filename in self.EXCEPTIONS:
            return (True, "exception")
        
        # Check against valid patterns
        for pattern in self.VALID_PATTERNS:
            if re.match(pattern, filename):
                return (True, "matches_pattern")
        
        # Identify specific issues
        issues = []
        
        # Check for camelCase
        if re.search(r'[a-z][A-Z]', filename):
            issues.append("camelCase (should be Word_Word)")
        
        # Check for kebab-case
        if '-' in filename and filename not in self.EXCEPTIONS:
            issues.append("kebab-case (should be Word_Word)")
        
        # Check for lowercase without underscores
        if filename[0].islower() and '_' not in filename and '.' in filename:
            base = filename.split('.')[0]
            if not base.isdigit():  # Not a numbered file
                issues.append("lowercase (should start with Capital)")
        
        # Check for spaces
        if ' ' in filename:
            issues.append("contains spaces (use underscores)")
        
        if issues:
            return (False, "; ".join(issues))
        
        return (False, "unknown issue")
    
    def suggest_correct_name(self, filename: str) -> str:
        """Suggest correct name for invalid filename"""
        # Remove extension
        parts = filename.rsplit('.', 1)
        name = parts[0]
        ext = parts[1] if len(parts) > 1 else ''
        
        # Convert camelCase to Word_Word
        name = re.sub(r'([a-z])([A-Z])', r'\1_\2', name)
        
        # Convert kebab-case to Word_Word
        name = name.replace('-', '_')
        
        # Convert spaces to underscores
        name = name.replace(' ', '_')
        
        # Capitalize first letter of each word
        words = name.split('_')
        words = [w.capitalize() if w else '' for w in words]
        name = '_'.join(words)
        
        return f"{name}.{ext}" if ext else name
    
    def scan_directory(self, directory: Path, recursive: bool = True) -> Dict[str, Any]:
        """
        Scan directory for naming violations
        
        Returns statistics and list of violations
        """
        violations = []
        total_files = 0
        valid_files = 0
        
        # Get all files
        if recursive:
            files = [f for f in directory.rglob('*') if f.is_file()]
        else:
            files = [f for f in directory.iterdir() if f.is_file()]
        
        # Skip certain directories
        skip_dirs = {'.git', '__pycache__', 'node_modules', '.obsidian'}
        
        for file_path in files:
            # Skip if in excluded directory
            if any(skip_dir in file_path.parts for skip_dir in skip_dirs):
                continue
            
            total_files += 1
            filename = file_path.name
            
            is_valid, reason = self.is_valid_name(filename)
            
            if is_valid:
                valid_files += 1
            else:
                suggested = self.suggest_correct_name(filename)
                violations.append({
                    "file": str(file_path.relative_to(self.apex_root)),
                    "current_name": filename,
                    "suggested_name": suggested,
                    "issue": reason,
                    "directory": str(file_path.parent.relative_to(self.apex_root))
                })
        
        return {
            "total_files": total_files,
            "valid_files": valid_files,
            "violations": len(violations),
            "compliance_rate": (valid_files / total_files * 100) if total_files > 0 else 100,
            "violation_list": violations
        }
    
    def analyze_by_issue_type(self, violations: List[Dict]) -> Dict[str, int]:
        """Group violations by issue type"""
        issue_counts = defaultdict(int)
        
        for v in violations:
            # Split compound issues
            issues = v['issue'].split('; ')
            for issue in issues:
                issue_counts[issue] += 1
        
        return dict(sorted(issue_counts.items(), key=lambda x: x[1], reverse=True))


def main():
    """Run naming validation"""
    import sys
    
    apex_root = Path(__file__).parent.parent.parent
    validator = NamingValidator(apex_root)
    
    # Determine what to scan
    if len(sys.argv) > 1:
        scan_path = Path(sys.argv[1])
        if not scan_path.is_absolute():
            scan_path = apex_root / scan_path
    else:
        # Default: scan Projects and System
        scan_path = apex_root
    
    print(f"🔍 Scanning: {scan_path.relative_to(apex_root)}")
    print()
    
    # Scan for violations
    results = validator.scan_directory(scan_path)
    
    # Display results
    print(f"📊 Naming Convention Analysis:")
    print(f"   Total files: {results['total_files']}")
    print(f"   Valid names: {results['valid_files']}")
    print(f"   Violations: {results['violations']}")
    print(f"   Compliance: {results['compliance_rate']:.1f}%")
    
    if results['violations'] > 0:
        print(f"\n⚠️  Naming Violations Found:\n")
        
        # Group by issue type
        issue_types = validator.analyze_by_issue_type(results['violation_list'])
        print(f"   Issue breakdown:")
        for issue, count in issue_types.items():
            print(f"      {issue}: {count} files")
        
        print(f"\n   Top violations (showing first 10):")
        for v in results['violation_list'][:10]:
            print(f"\n   📁 {v['directory']}/")
            print(f"      ❌ {v['current_name']}")
            print(f"      ✅ {v['suggested_name']}")
            print(f"      Issue: {v['issue']}")
        
        if results['violations'] > 10:
            print(f"\n   ... and {results['violations'] - 10} more violations")
        
        print(f"\n💡 Recommendation: Rename files to follow Word_Word convention")
        print(f"   See: /Users/len/Apex_Next/Users/Len/Projects/_Documentation/Apex_System/NAMING_CONVENTIONS.md")
    else:
        print(f"\n✅ All files follow naming conventions!")


if __name__ == "__main__":
    main()
