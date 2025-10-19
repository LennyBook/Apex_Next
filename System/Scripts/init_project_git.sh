#!/bin/bash

# Initialize Git for a new project
# Usage: ./init_project_git.sh /path/to/project "Project Name"

set -e

PROJECT_PATH="$1"
PROJECT_NAME="${2:-New Project}"

if [ -z "$PROJECT_PATH" ]; then
    echo "Usage: $0 <project_path> [project_name]"
    echo ""
    echo "Example:"
    echo "  $0 /Users/len/Apex_Next/Users/Len/Projects/Games/SpaceGame \"Space Game\""
    exit 1
fi

if [ ! -d "$PROJECT_PATH" ]; then
    echo "❌ Error: Directory does not exist: $PROJECT_PATH"
    exit 1
fi

if [ -d "$PROJECT_PATH/.git" ]; then
    echo "⚠️  Git already initialized in this project"
    echo "📁 Project: $PROJECT_PATH"
    exit 0
fi

echo "🎯 Initializing Git for: $PROJECT_NAME"
echo "📁 Path: $PROJECT_PATH"
echo ""

cd "$PROJECT_PATH"

# Initialize Git
git init
echo "✅ Git initialized"

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    cat > .gitignore << 'EOF'
# macOS
.DS_Store
._*

# Obsidian
.obsidian/workspace.json
.obsidian/workspace
.obsidian/workspace-mobile.json
.obsidian/cache/

# Temporary files
*.tmp
*.bak
*~
*.swp

# Build artifacts (if any)
dist/
build/
__pycache__/
*.pyc
EOF
    echo "✅ Created .gitignore"
fi

# Initial commit
git add .
git commit -m "Initial commit: $PROJECT_NAME"
echo "✅ Initial commit created"

echo ""
echo "🎉 Git setup complete!"
echo ""
echo "📋 What happens now:"
echo "  • Obsidian Git will auto-commit every 10 minutes"
echo "  • All changes are tracked silently"
echo "  • No popups or notifications"
echo "  • Full version history for rollback"
echo ""
echo "💡 To restore a file later, just ask AI!"
