#!/usr/bin/env python3
"""
Apex Validation Script
Runs on every commit to validate system structure and rules
Self-correcting: Provides specific errors that AI can fix automatically
"""

import os
import sys
import re
from pathlib import Path
from typing import List, Tuple, Dict

# Colors for output
RED = '\033[91m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'

class ApexValidator:
    def __init__(self, repo_root: str):
        self.repo_root = Path(repo_root)
        self.errors = []
        self.warnings = []
        
    def error(self, file_path: str, rule: str, message: str, fix: str = ""):
        """Add an error (blocks commit)"""
        self.errors.append({
            'file': file_path,
            'rule': rule,
            'message': message,
            'fix': fix
        })
    
    def warning(self, file_path: str, rule: str, message: str, suggestion: str = ""):
        """Add a warning (allows commit)"""
        self.warnings.append({
            'file': file_path,
            'rule': rule,
            'message': message,
            'suggestion': suggestion
        })
    
    def validate_naming_conventions(self, file_path: Path):
        """Validate file naming rules from NAMING_CONVENTIONS.md"""
        filename = file_path.name
        
        # Rule: Filename = WHAT IT IS (not what it does)
        # Check for verb-based names (common mistake)
        verb_patterns = [
            r'^(create|setup|build|make|generate|process|handle|manage)_',
            r'_(creating|setting|building|making|generating|processing|handling|managing)\.md$'
        ]
        for pattern in verb_patterns:
            if re.search(pattern, filename, re.IGNORECASE):
                self.warning(
                    str(file_path),
                    "NAMING_CONVENTIONS.md: Filename = WHAT IT IS",
                    f"Filename '{filename}' uses verb (describes action, not thing)",
                    "Rename to describe WHAT it is (e.g., 'setup_guide.md' → 'Setup_Instructions.md')"
                )
        
        # Rule: Use underscores, not spaces or camelCase
        if ' ' in filename:
            self.error(
                str(file_path),
                "NAMING_CONVENTIONS.md: Use underscores",
                f"Filename contains spaces: '{filename}'",
                f"Rename: '{filename}' → '{filename.replace(' ', '_')}'"
            )
        
        # Check for camelCase (but allow acronyms like DSNNW)
        if re.search(r'[a-z][A-Z]', filename) and '_' not in filename:
            self.warning(
                str(file_path),
                "NAMING_CONVENTIONS.md: Use Word_Word format",
                f"Filename uses camelCase: '{filename}'",
                "Use underscores: 'myFile.md' → 'My_File.md'"
            )
    
    def validate_file_location(self, file_path: Path):
        """Validate file is in correct location"""
        parts = file_path.parts
        
        # Rule: Documentation goes in _Documentation/
        if file_path.suffix == '.md' and 'documentation' in file_path.name.lower():
            if 'Projects/_Documentation' not in str(file_path):
                self.warning(
                    str(file_path),
                    "DOCUMENTATION_STRATEGY.md: Documentation location",
                    "File appears to be documentation but not in _Documentation/",
                    f"Consider moving to: Projects/_Documentation/"
                )
        
        # Rule: Task files go in System/Tasks/Active or Planned
        if 'task' in file_path.name.lower() and file_path.suffix == '.md':
            if 'System/Tasks' not in str(file_path):
                self.warning(
                    str(file_path),
                    "AI_Instructions.md: Task file location",
                    "File appears to be tasks but not in System/Tasks/",
                    f"Consider moving to: System/Tasks/Active/ or System/Tasks/Planned/"
                )
        
        # Rule: No markdown files in root (except specific ones)
        if len(parts) == 1 and file_path.suffix == '.md':
            allowed_root = ['README.md', 'DECISIONS.md', 'PROJECT_STATUS.md', 'CHANGELOG.md']
            if file_path.name not in allowed_root:
                self.warning(
                    str(file_path),
                    "File organization: Root directory",
                    f"Markdown file in root: '{file_path.name}'",
                    "Move to: System/, Projects/, or Users/Len/"
                )
    
    def validate_yaml_frontmatter(self, file_path: Path):
        """Validate YAML frontmatter on documentation files"""
        # Only check documentation files
        if 'Projects/_Documentation' not in str(file_path):
            return
        
        if file_path.suffix != '.md':
            return
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            if not lines:
                return
            
            # Check for opening ---
            if not lines[0].strip() == '---':
                self.error(
                    str(file_path),
                    "Pre-commit hook: YAML frontmatter required",
                    "Documentation file missing YAML frontmatter",
                    "Add to top of file:\n---\ndoc_type: [type]\ntopics: [topic1, topic2]\n---"
                )
                return
            
            # Check for required fields
            content = ''.join(lines[:20])  # Check first 20 lines
            
            if 'doc_type:' not in content:
                self.error(
                    str(file_path),
                    "Pre-commit hook: doc_type required",
                    "Missing 'doc_type' field in YAML frontmatter",
                    "Add: doc_type: [apex_system|apex_user|tool|session|project]"
                )
            
            if 'topics:' not in content:
                self.error(
                    str(file_path),
                    "Pre-commit hook: topics required",
                    "Missing 'topics' field in YAML frontmatter",
                    "Add: topics: [topic1, topic2]"
                )
        
        except Exception as e:
            self.warning(
                str(file_path),
                "Validation error",
                f"Could not read file: {e}",
                ""
            )
    
    def validate_structure(self):
        """Validate overall Apex structure"""
        required_dirs = [
            'System/Context',
            'System/Config',
            'System/Scripts',
            'System/Tasks/Active',
            'System/Tasks/Planned',
            'Users/Len',
            'Projects/_Documentation/Session'
        ]
        
        for dir_path in required_dirs:
            full_path = self.repo_root / dir_path
            if not full_path.exists():
                self.error(
                    dir_path,
                    "Apex structure: Required directories",
                    f"Required directory missing: {dir_path}",
                    f"Create with: mkdir -p {dir_path}"
                )
        
        # Check for required files
        required_files = [
            'System/Context/AI_Instructions.md',
            'System/Context/Session_Protocol.md',
            'System/Tasks/Active/NEXT_ACTION.md',
            'Users/Len/Len_Quick_Context.md'
        ]
        
        for file_path in required_files:
            full_path = self.repo_root / file_path
            if not full_path.exists():
                self.error(
                    file_path,
                    "Apex structure: Required files",
                    f"Required file missing: {file_path}",
                    f"This file is essential for session start"
                )
    
    def run_validation(self, changed_files: List[str]) -> bool:
        """Run all validations on changed files"""
        print(f"{BLUE}🔍 Running Apex validation...{RESET}\n")
        
        # Validate structure first
        self.validate_structure()
        
        # Validate each changed file
        for file_str in changed_files:
            file_path = Path(file_str)
            
            if not file_path.exists():
                continue
            
            if file_path.suffix == '.md':
                self.validate_naming_conventions(file_path)
                self.validate_file_location(file_path)
                self.validate_yaml_frontmatter(file_path)
        
        # Report results
        self.print_results()
        
        # Return True if no errors (warnings are OK)
        return len(self.errors) == 0
    
    def print_results(self):
        """Print validation results"""
        if self.errors:
            print(f"{RED}❌ VALIDATION ERRORS (blocking commit):{RESET}\n")
            for i, error in enumerate(self.errors, 1):
                print(f"{RED}Error {i}: {error['file']}{RESET}")
                print(f"  Rule: {error['rule']}")
                print(f"  Issue: {error['message']}")
                if error['fix']:
                    print(f"  Fix: {error['fix']}")
                print()
        
        if self.warnings:
            print(f"{YELLOW}⚠️  VALIDATION WARNINGS (commit allowed):{RESET}\n")
            for i, warning in enumerate(self.warnings, 1):
                print(f"{YELLOW}Warning {i}: {warning['file']}{RESET}")
                print(f"  Rule: {warning['rule']}")
                print(f"  Issue: {warning['message']}")
                if warning['suggestion']:
                    print(f"  Suggestion: {warning['suggestion']}")
                print()
        
        if not self.errors and not self.warnings:
            print(f"{GREEN}✅ All Apex validations passed{RESET}\n")
        
        # Summary
        print(f"Summary: {len(self.errors)} errors, {len(self.warnings)} warnings\n")

def main():
    """Main validation entry point"""
    # Get repository root
    repo_root = os.getcwd()
    
    # Get list of staged files from git
    import subprocess
    result = subprocess.run(
        ['git', 'diff', '--cached', '--name-only', '--diff-filter=ACM'],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"{RED}Error: Could not get staged files from git{RESET}")
        return 1
    
    changed_files = [f for f in result.stdout.strip().split('\n') if f]
    
    if not changed_files:
        print(f"{GREEN}No files to validate{RESET}")
        return 0
    
    # Run validation
    validator = ApexValidator(repo_root)
    success = validator.run_validation(changed_files)
    
    # Exit with appropriate code
    return 0 if success else 1

if __name__ == '__main__':
    sys.exit(main())
