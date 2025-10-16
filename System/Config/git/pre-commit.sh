#!/bin/bash

# Pre-commit hook: Comprehensive checks for Apex_Next
# Validates: YAML frontmatter, file naming, file locations, task files

echo "🔍 Running pre-commit checks..."
echo ""

# Track if any errors found
ERRORS=0

# ============================================
# CHECK 1: YAML Frontmatter on Documentation
# ============================================
echo "📋 Checking YAML frontmatter..."

# Check all markdown files in _Documentation that are being committed
for file in $(git diff --cached --name-only --diff-filter=ACM | grep "^Projects/_Documentation/.*\.md$"); do
  if [ -f "$file" ]; then
    # Check if file starts with YAML frontmatter (---)
    if ! head -1 "$file" | grep -q "^---$"; then
      echo ""
      echo "❌ ERROR: $file"
      echo "   Missing YAML frontmatter"
      echo ""
      echo "   Add to top of file:"
      echo "   ---"
      echo "   doc_type: [apex_system|apex_user|tool|session|project]"
      echo "   topics: [topic1, topic2]"
      echo "   ---"
      echo ""
      ERRORS=1
      continue
    fi
    
    # Check if doc_type field exists
    if ! grep -q "^doc_type:" "$file"; then
      echo ""
      echo "❌ ERROR: $file"
      echo "   Missing 'doc_type' field in YAML frontmatter"
      echo ""
      echo "   Add after opening ---:"
      echo "   doc_type: [apex_system|apex_user|tool|session|project]"
      echo ""
      ERRORS=1
      continue
    fi
    
    # Check if topics field exists
    if ! grep -q "^topics:" "$file"; then
      echo ""
      echo "❌ ERROR: $file"
      echo "   Missing 'topics' field in YAML frontmatter"
      echo ""
      echo "   Add after doc_type:"
      echo "   topics: [topic1, topic2]"
      echo ""
      ERRORS=1
      continue
    fi
    
    echo "   ✅ $file"
  fi
done

echo ""

# ============================================
# CHECK 2: Task Files Have YAML Frontmatter
# ============================================
echo "📝 Checking task files..."

for file in $(git diff --cached --name-only --diff-filter=ACM | grep "^System/Tasks/.*\.md$"); do
  if [ -f "$file" ]; then
    if ! head -1 "$file" | grep -q "^---$"; then
      echo ""
      echo "❌ ERROR: $file"
      echo "   Task files should have YAML frontmatter"
      echo ""
      echo "   Add to top of file:"
      echo "   ---"
      echo "   doc_type: task"
      echo "   status: [active|planned|complete]"
      echo "   topics: [topic1, topic2]"
      echo "   ---"
      echo ""
      ERRORS=1
    else
      echo "   ✅ $file"
    fi
  fi
done

echo ""

# ============================================
# CHECK 3: Naming Conventions
# ============================================
echo "📛 Checking file naming..."

for file in $(git diff --cached --name-only --diff-filter=ACM | grep "\.md$"); do
  filename=$(basename "$file")
  
  # Check for spaces in filenames (should use underscores)
  if [[ "$filename" =~ \  ]]; then
    echo ""
    echo "⚠️  WARNING: $file"
    echo "   Filename contains spaces (should use underscores)"
    echo "   Example: 'My File.md' → 'My_File.md'"
    echo ""
  fi
  
  # Check for camelCase in markdown files (should use Word_Word)
  if [[ "$filename" =~ [a-z][A-Z] ]] && [[ ! "$filename" =~ _ ]]; then
    echo ""
    echo "⚠️  WARNING: $file"
    echo "   Filename uses camelCase (should use Word_Word_Word)"
    echo "   Example: 'myFile.md' → 'My_File.md'"
    echo ""
  fi
done

echo ""

# ============================================
# CHECK 4: Files in Correct Locations
# ============================================
echo "📁 Checking file locations..."

# Check for markdown files in root (should be in appropriate folders)
for file in $(git diff --cached --name-only --diff-filter=ACM | grep "^[^/]*\.md$"); do
  # Allow certain root files
  if [[ ! "$file" =~ ^(README|DECISIONS|PROJECT_STATUS|CHANGELOG)\.md$ ]]; then
    echo ""
    echo "⚠️  WARNING: $file"
    echo "   Markdown file in root directory"
    echo "   Consider moving to:"
    echo "   - System/ (if system component)"
    echo "   - Projects/ (if project-related)"
    echo "   - Users/Len/ (if user-specific)"
    echo ""
  fi
done

echo ""

# ============================================
# CHECK 5: Session Handoff Files
# ============================================
echo "🔄 Checking session files..."

# Ensure NEXT_ACTION.md exists and has recent update
if [ -f "System/Tasks/Active/NEXT_ACTION.md" ]; then
  # Check if it's being committed
  if git diff --cached --name-only | grep -q "System/Tasks/Active/NEXT_ACTION.md"; then
    echo "   ✅ NEXT_ACTION.md updated"
  fi
else
  echo ""
  echo "⚠️  WARNING: System/Tasks/Active/NEXT_ACTION.md not found"
  echo "   Session handoff file should exist"
  echo ""
fi

echo ""

# ============================================
# CHECK 6: Duplicate Filenames
# ============================================
echo "🔍 Checking for duplicate filenames..."

for file in $(git diff --cached --name-only --diff-filter=A); do
  if [ -f "$file" ]; then
    filename=$(basename "$file")
    # Search for other files with same name in different locations
    duplicates=$(find . -name "$filename" -not -path "./.git/*" -not -path "$file" | wc -l)
    if [ $duplicates -gt 0 ]; then
      echo ""
      echo "⚠️  WARNING: $file"
      echo "   Similar filename exists elsewhere:"
      find . -name "$filename" -not -path "./.git/*" -not -path "$file"
      echo "   Consider: Different name or consolidate files"
      echo ""
    fi
  fi
done

echo ""

# ============================================
# CHECK 7: Empty Files
# ============================================
echo "📄 Checking for empty files..."

for file in $(git diff --cached --name-only --diff-filter=ACM | grep "\.md$"); do
  if [ -f "$file" ]; then
    # Check if file is empty or only whitespace
    if [ ! -s "$file" ] || [ $(grep -c '[^[:space:]]' "$file") -eq 0 ]; then
      echo ""
      echo "⚠️  WARNING: $file"
      echo "   File is empty or contains only whitespace"
      echo "   Consider: Add content or remove file"
      echo ""
    fi
  fi
done

echo ""

# ============================================
# CHECK 8: Script Permissions
# ============================================
echo "🔧 Checking script permissions..."

for file in $(git diff --cached --name-only --diff-filter=ACM | grep "\.sh$"); do
  if [ -f "$file" ]; then
    if [ ! -x "$file" ]; then
      echo ""
      echo "❌ ERROR: $file"
      echo "   Shell script is not executable"
      echo "   Fix with: chmod +x $file"
      echo ""
      ERRORS=1
    else
      echo "   ✅ $file"
    fi
  fi
done

echo ""

# ============================================
# CHECK 9: Broken Internal Links
# ============================================
echo "🔗 Checking internal links..."

for file in $(git diff --cached --name-only --diff-filter=ACM | grep "\.md$"); do
  if [ -f "$file" ]; then
    # Extract [[wiki-style]] links
    links=$(grep -o '\[\[[^]]*\]\]' "$file" 2>/dev/null | sed 's/\[\[\([^]]*\)\]\]/\1/g')
    
    for link in $links; do
      # Remove any section anchors (#)
      link_file=$(echo "$link" | cut -d'#' -f1)
      
      if [ -n "$link_file" ]; then
        # Check if linked file exists (try with .md extension)
        if [ ! -f "$link_file" ] && [ ! -f "$link_file.md" ] && [ ! -f "Projects/$link_file" ] && [ ! -f "Projects/$link_file.md" ]; then
          echo ""
          echo "⚠️  WARNING: $file"
          echo "   Broken link: [[$link]]"
          echo "   Target file not found"
          echo ""
        fi
      fi
    done
  fi
done

echo ""

# ============================================
# CHECK 10: Large Files
# ============================================
echo "📦 Checking file sizes..."

for file in $(git diff --cached --name-only --diff-filter=ACM); do
  if [ -f "$file" ]; then
    size=$(wc -c < "$file")
    # Warn if file is larger than 1MB
    if [ $size -gt 1048576 ]; then
      size_mb=$(echo "scale=2; $size / 1048576" | bc)
      echo ""
      echo "⚠️  WARNING: $file"
      echo "   Large file: ${size_mb}MB"
      echo "   Consider: Is this necessary? Should it be in .gitignore?"
      echo ""
    fi
  fi
done

echo ""

# ============================================
# CHECK 11: Commit Statistics
# ============================================
echo "📊 Commit statistics..."

total_files=$(git diff --cached --name-only | wc -l)
new_files=$(git diff --cached --name-only --diff-filter=A | wc -l)
modified_files=$(git diff --cached --name-only --diff-filter=M | wc -l)
deleted_files=$(git diff --cached --name-only --diff-filter=D | wc -l)

echo "   📁 Total files: $total_files"
echo "   ➕ New: $new_files"
echo "   ✏️  Modified: $modified_files"
echo "   ➖ Deleted: $deleted_files"

# Warn if creating too many files at once
if [ $new_files -gt 10 ]; then
  echo ""
  echo "⚠️  WARNING: Creating $new_files new files in one commit"
  echo "   Consider: Break into smaller commits for better tracking"
  echo ""
fi

echo ""

# ============================================
# CHECK 12: Python Comprehensive Validator
# ============================================
echo "🐍 Running comprehensive Python validator..."
echo ""

python3 System/Config/git/validate_apex.py
VALIDATOR_EXIT=$?

if [ $VALIDATOR_EXIT -ne 0 ]; then
  ERRORS=1
fi

echo ""

# ============================================
# FINAL RESULT
# ============================================

if [ $ERRORS -eq 1 ]; then
  echo ""
  echo "❌ Commit blocked: Fix errors above"
  echo ""
  exit 1
fi

echo "✅ All checks passed"
echo ""
exit 0
