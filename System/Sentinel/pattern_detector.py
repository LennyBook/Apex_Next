#!/usr/bin/env python3
"""
Sentinel Pattern Detector - Prototype
Detects recurring issues and patterns in Apex system

Example: Link checker false positives from pipe separators
"""

import json
import re
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any
from collections import defaultdict


class PatternDetector:
    """Detects patterns in validation output and git history"""
    
    def __init__(self, apex_root: Path):
        self.apex_root = Path(apex_root)
        self.patterns_file = self.apex_root / "System/Sentinel/detected_patterns.json"
        self.patterns = self._load_patterns()
        
    def _load_patterns(self) -> Dict:
        """Load previously detected patterns"""
        if self.patterns_file.exists():
            with open(self.patterns_file, 'r') as f:
                return json.load(f)
        return {"patterns": [], "last_updated": None}
    
    def _save_patterns(self):
        """Save detected patterns"""
        self.patterns["last_updated"] = datetime.now().isoformat()
        self.patterns_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.patterns_file, 'w') as f:
            json.dump(self.patterns, f, indent=2)
    
    def analyze_link_warnings(self, validation_output: str) -> Dict[str, Any]:
        """
        Analyze link checker warnings for patterns
        
        Detects:
        - Spike in warnings after specific changes
        - Warnings related to separator characters
        - False positives from Obsidian link syntax
        """
        warnings = []
        
        # Extract all link warnings
        for line in validation_output.split('\n'):
            if 'WARNING' in line and 'Broken link' in line:
                warnings.append(line)
        
        if not warnings:
            return {"issue": None, "warnings_count": 0}
        
        # Analyze warning patterns
        separator_warnings = []
        for warning in warnings:
            # Check for pipe separator in link
            if '|' in warning and '[[' in warning:
                # Extract the link
                match = re.search(r'\[\[([^\]]+)\]\]', warning)
                if match:
                    link = match.group(1)
                    # Check if it's using pipe for display text
                    if '|' in link:
                        separator_warnings.append({
                            "warning": warning.strip(),
                            "link": link,
                            "likely_cause": "pipe_separator_in_link"
                        })
        
        # Detect pattern
        if len(separator_warnings) > 5:  # Threshold for pattern detection
            return {
                "issue": "pipe_separator_pattern",
                "warnings_count": len(warnings),
                "separator_warnings_count": len(separator_warnings),
                "confidence": "high" if len(separator_warnings) > 10 else "medium",
                "recommendation": "Replace pipe separators with bold dots (**·**)",
                "examples": separator_warnings[:3]  # Show first 3 examples
            }
        
        return {
            "issue": "link_warnings",
            "warnings_count": len(warnings),
            "separator_warnings_count": len(separator_warnings)
        }
    
    def detect_validation_spike(self, current_warnings: int, file_path: str) -> Dict[str, Any]:
        """
        Detect if warnings spiked after editing a specific file
        
        Compares current warnings to historical baseline
        """
        # Get historical data for this file
        file_history = [p for p in self.patterns.get("patterns", []) 
                       if p.get("file") == file_path]
        
        if not file_history:
            # First time seeing this file
            return {"spike_detected": False, "baseline": None}
        
        # Calculate baseline (average of previous warnings)
        baseline = sum(p.get("warnings_count", 0) for p in file_history) / len(file_history)
        
        # Spike if current is 3x baseline
        if current_warnings > baseline * 3:
            return {
                "spike_detected": True,
                "baseline": baseline,
                "current": current_warnings,
                "increase_factor": current_warnings / baseline if baseline > 0 else float('inf'),
                "recommendation": "Recent changes may have introduced systematic issue"
            }
        
        return {"spike_detected": False, "baseline": baseline, "current": current_warnings}
    
    def record_pattern(self, pattern_type: str, details: Dict[str, Any]):
        """Record a detected pattern"""
        pattern = {
            "timestamp": datetime.now().isoformat(),
            "type": pattern_type,
            "details": details
        }
        
        self.patterns.setdefault("patterns", []).append(pattern)
        self._save_patterns()
    
    def analyze_dashboard_files(self) -> Dict[str, Any]:
        """
        Analyze all dashboard files for separator usage
        
        Returns statistics on separator types used
        """
        dashboards = list(self.apex_root.glob("Projects/**/*Dashboard*.md"))
        
        separator_stats = defaultdict(int)
        files_with_issues = []
        
        for dashboard in dashboards:
            content = dashboard.read_text()
            
            # Count separator types
            pipe_count = content.count(' | ')
            dot_count = content.count(' · ')
            bold_dot_count = content.count(' **·** ')
            
            separator_stats['pipe'] += pipe_count
            separator_stats['dot'] += dot_count
            separator_stats['bold_dot'] += bold_dot_count
            
            # Flag files using pipe separators
            if pipe_count > 0:
                files_with_issues.append({
                    "file": str(dashboard.relative_to(self.apex_root)),
                    "pipe_count": pipe_count
                })
        
        return {
            "total_dashboards": len(dashboards),
            "separator_stats": dict(separator_stats),
            "files_with_pipe_separators": files_with_issues,
            "recommendation": "Use **·** instead of | to avoid link checker false positives" if files_with_issues else None
        }


def main():
    """Run pattern detection"""
    import sys
    
    apex_root = Path(__file__).parent.parent.parent
    detector = PatternDetector(apex_root)
    
    # Analyze dashboard files
    print("🔍 Analyzing dashboard files...")
    dashboard_analysis = detector.analyze_dashboard_files()
    
    print(f"\n📊 Dashboard Analysis:")
    print(f"   Total dashboards: {dashboard_analysis['total_dashboards']}")
    print(f"   Separator usage:")
    for sep_type, count in dashboard_analysis['separator_stats'].items():
        print(f"      {sep_type}: {count}")
    
    if dashboard_analysis['files_with_pipe_separators']:
        print(f"\n⚠️  Files using pipe separators (may cause link warnings):")
        for file_info in dashboard_analysis['files_with_pipe_separators']:
            print(f"      {file_info['file']}: {file_info['pipe_count']} instances")
        print(f"\n💡 Recommendation: {dashboard_analysis['recommendation']}")
        
        # Record this pattern
        detector.record_pattern("pipe_separator_usage", dashboard_analysis)
    else:
        print("\n✅ No pipe separators found - all dashboards using recommended **·** format")
    
    # If validation output provided, analyze it
    if len(sys.argv) > 1:
        validation_file = Path(sys.argv[1])
        if validation_file.exists():
            print(f"\n🔍 Analyzing validation output: {validation_file}")
            validation_output = validation_file.read_text()
            
            link_analysis = detector.analyze_link_warnings(validation_output)
            
            if link_analysis['issue'] == 'pipe_separator_pattern':
                print(f"\n🚨 PATTERN DETECTED: Pipe Separator Issue")
                print(f"   Confidence: {link_analysis['confidence']}")
                print(f"   Total warnings: {link_analysis['warnings_count']}")
                print(f"   Separator-related: {link_analysis['separator_warnings_count']}")
                print(f"\n💡 Recommendation: {link_analysis['recommendation']}")
                print(f"\n   Examples:")
                for ex in link_analysis['examples']:
                    print(f"      {ex['link']}")
                
                # Record this pattern
                detector.record_pattern("link_checker_spike", link_analysis)


if __name__ == "__main__":
    main()
