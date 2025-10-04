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
mkdir -p Projects/Games/Deep_Sea_NN_Wars/{Design,Narrative,Code,Assets,Tools,Tasks,Documentation,Archive}
mkdir -p Projects/Games/Futures_Present_Past/{Design,Narrative,Code,Assets,Tools,Tasks,Documentation,Archive}

# Writing
mkdir -p Projects/Writing/Social_Media/{Tasks,Drafts}
mkdir -p Projects/Writing/Articles/{Drafts,Published,Tasks}
mkdir -p Projects/Writing/Books/{YogaBook,Tasks}

# Clients
mkdir -p Projects/Clients

# Home
mkdir -p Projects/Home

echo "✅ Folder structure created!"
echo ""
echo "Created:"
echo "  Projects/_Voice/"
echo "  Projects/_Content_Registry/"
echo "  Projects/Games/Deep_Sea_NN_Wars/"
echo "  Projects/Games/Futures_Present_Past/"
echo "  Projects/Writing/Social_Media/"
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
