#!/bin/bash
# Apex Next - Create Folder Structure
# Run this to create the complete Projects folder structure

echo "🚀 Creating Apex Next Projects folder structure..."
echo ""

# Base Projects folder
mkdir -p Projects

# Voice and Content Registry
mkdir -p Projects/_Voice/sample_writing
mkdir -p Projects/_Content_Registry

# Games
mkdir -p Projects/Games/DSNNW/{Code,Assets/{audio,art,story},Design,Tasks,Sessions}
mkdir -p Projects/Games/FuturesPresentPast/{Code,Assets,Design,Tasks,Sessions}

# Writing
mkdir -p Projects/Writing/SocialMedia/{Tasks,Sessions}
mkdir -p Projects/Writing/Articles/{drafts,published,Tasks,Sessions}
mkdir -p Projects/Writing/Books/{YogaBook,Tasks,Sessions}

# Clients
mkdir -p Projects/Clients

# Home
mkdir -p Projects/Home

echo "✅ Folder structure created!"
echo ""
echo "Created:"
echo "  Projects/_Voice/"
echo "  Projects/_Content_Registry/"
echo "  Projects/Games/DSNNW/"
echo "  Projects/Games/FuturesPresentPast/"
echo "  Projects/Writing/SocialMedia/"
echo "  Projects/Writing/Articles/"
echo "  Projects/Writing/Books/"
echo "  Projects/Clients/"
echo "  Projects/Home/"
echo ""
echo "Next steps:"
echo "1. Run: chmod +x setup_structure.sh"
echo "2. Run: ./setup_structure.sh"
echo "3. Set up Obsidian vault pointing to Projects/"
echo "4. Initialize Git: git init"
echo ""
