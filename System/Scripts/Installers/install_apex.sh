#!/bin/bash
# Apex Next - Guided Installer for macOS/Linux
# Interactive setup wizard for new Apex installations

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
APEX_VERSION="1.0.0"
APEX_DIR="$HOME/Apex_Next"
TEMP_DIR="/tmp/apex_install"

# Functions
print_header() {
    clear
    echo -e "${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║         Apex Next Setup v${APEX_VERSION}                      ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Step 1: Welcome & Use Case Selection
select_use_case() {
    print_header
    echo "What type of setup do you want?"
    echo ""
    echo "1. 🏠 Full System (Primary Workstation)"
    echo "   - Complete Apex_Next with all projects"
    echo "   - Local LAN sync with other devices"
    echo "   - Full development environment"
    echo ""
    echo "2. 💼 Consulting Only (Travel/Mobile)"
    echo "   - Just consulting projects"
    echo "   - Lightweight, cloud-synced"
    echo ""
    echo "3. 👥 Multi-User (Shared Projects)"
    echo "   - Own user folder + shared projects"
    echo "   - Collaborative workspace"
    echo ""
    echo "4. 🎯 Project-Specific (Limited Access)"
    echo "   - Access to specific projects only"
    echo ""
    read -p "Enter choice [1-4]: " USE_CASE
    
    case $USE_CASE in
        1) SETUP_TYPE="full" ;;
        2) SETUP_TYPE="consulting" ;;
        3) SETUP_TYPE="multiuser" ;;
        4) SETUP_TYPE="project" ;;
        *) print_error "Invalid choice"; exit 1 ;;
    esac
    
    print_success "Setup type: $SETUP_TYPE"
    sleep 1
}

# Step 2: Platform Detection
detect_platform() {
    print_header
    print_info "Detecting platform..."
    
    OS_TYPE=$(uname -s)
    ARCH=$(uname -m)
    
    if [[ "$OS_TYPE" == "Darwin" ]]; then
        PLATFORM="macOS"
        if [[ "$ARCH" == "arm64" ]]; then
            PLATFORM_DETAIL="macOS (Apple Silicon)"
        else
            PLATFORM_DETAIL="macOS (Intel)"
        fi
    elif [[ "$OS_TYPE" == "Linux" ]]; then
        PLATFORM="Linux"
        PLATFORM_DETAIL="Linux ($ARCH)"
    else
        print_error "Unsupported platform: $OS_TYPE"
        exit 1
    fi
    
    print_success "Platform: $PLATFORM_DETAIL"
    sleep 1
}

# Step 3: Install Dependencies
install_dependencies() {
    print_header
    print_info "Installing dependencies..."
    echo ""
    
    # Check for Homebrew (macOS)
    if [[ "$PLATFORM" == "macOS" ]]; then
        if ! command -v brew &> /dev/null; then
            print_info "Installing Homebrew..."
            /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            
            # Add to PATH
            if [[ "$ARCH" == "arm64" ]]; then
                echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
                eval "$(/opt/homebrew/bin/brew shellenv)"
            else
                echo 'eval "$(/usr/local/bin/brew shellenv)"' >> ~/.zprofile
                eval "$(/usr/local/bin/brew shellenv)"
            fi
            print_success "Homebrew installed"
        else
            print_success "Homebrew already installed"
        fi
        
        # Install tools
        print_info "Installing Syncthing..."
        brew install syncthing 2>/dev/null || print_success "Syncthing already installed"
        
        print_info "Installing Python..."
        brew install python 2>/dev/null || print_success "Python already installed"
        
        print_info "Installing Git..."
        brew install git 2>/dev/null || print_success "Git already installed"
    fi
    
    sleep 1
}

# Step 4: Sync Configuration
configure_sync() {
    print_header
    echo "How will you sync Apex_Next?"
    echo ""
    echo "1. 🏠 Local LAN Only (Syncthing)"
    echo "2. ☁️ Cloud Sync (iCloud/Dropbox)"
    echo "3. 🔄 Hybrid (LAN + Cloud)"
    echo "4. 🌐 VPN/Tailscale (Remote LAN)"
    echo ""
    read -p "Enter choice [1-4]: " SYNC_CHOICE
    
    case $SYNC_CHOICE in
        1) SYNC_TYPE="lan" ;;
        2) SYNC_TYPE="cloud" ;;
        3) SYNC_TYPE="hybrid" ;;
        4) SYNC_TYPE="vpn" ;;
        *) print_error "Invalid choice"; exit 1 ;;
    esac
    
    print_success "Sync type: $SYNC_TYPE"
    sleep 1
}

# Step 5: User Configuration
configure_user() {
    print_header
    echo "User Setup:"
    echo ""
    echo "Are you:"
    echo "1. 👤 New User (Create new user folder)"
    echo "2. 🔄 Existing User (Sync from another device)"
    echo ""
    read -p "Enter choice [1-2]: " USER_CHOICE
    
    if [[ "$USER_CHOICE" == "1" ]]; then
        read -p "Enter your name: " USER_NAME
        USER_FOLDER="$APEX_DIR/Users/$USER_NAME"
        IS_NEW_USER=true
    else
        read -p "Enter your existing username: " USER_NAME
        USER_FOLDER="$APEX_DIR/Users/$USER_NAME"
        IS_NEW_USER=false
    fi
    
    print_success "User: $USER_NAME"
    sleep 1
}

# Step 6: Syncthing Setup
setup_syncthing() {
    if [[ "$SYNC_TYPE" == "lan" ]] || [[ "$SYNC_TYPE" == "hybrid" ]] || [[ "$SYNC_TYPE" == "vpn" ]]; then
        print_header
        print_info "Setting up Syncthing..."
        
        # Start Syncthing
        if [[ "$PLATFORM" == "macOS" ]]; then
            brew services start syncthing
        fi
        
        sleep 3
        
        echo ""
        read -p "Do you have another Apex device to sync with? [Y/n]: " HAS_DEVICE
        
        if [[ "$HAS_DEVICE" =~ ^[Yy]$ ]]; then
            read -p "Enter the IP address of your primary Apex device: " PRIMARY_IP
            
            print_info "Opening Syncthing web UI..."
            print_info "Please add device manually: http://localhost:8384"
            print_info "Primary device IP: $PRIMARY_IP"
            
            open http://localhost:8384 2>/dev/null || xdg-open http://localhost:8384 2>/dev/null
            
            echo ""
            read -p "Press Enter when you've connected the devices..."
        fi
    fi
}

# Step 7: Create Folder Structure
create_structure() {
    print_header
    print_info "Creating Apex folder structure..."
    
    if [[ "$SETUP_TYPE" == "full" ]]; then
        # Full system structure
        mkdir -p "$APEX_DIR"/{System/{Scripts,Documentation,Config,Context},Projects/{Home,Household},Users}
        mkdir -p "$USER_FOLDER"/{Projects,Voice,Session_History}
    elif [[ "$SETUP_TYPE" == "consulting" ]]; then
        # Consulting only
        mkdir -p "$APEX_DIR/Users/$USER_NAME/Projects/Consulting"
    fi
    
    print_success "Folder structure created"
    sleep 1
}

# Step 8: Install Obsidian (optional)
install_obsidian() {
    print_header
    read -p "Do you want to install Obsidian? [Y/n]: " INSTALL_OBS
    
    if [[ "$INSTALL_OBS" =~ ^[Yy]$ ]]; then
        if [[ "$PLATFORM" == "macOS" ]]; then
            brew install --cask obsidian
            print_success "Obsidian installed"
        else
            print_info "Please download Obsidian from: https://obsidian.md"
        fi
    fi
    
    sleep 1
}

# Step 9: Configure Shell
configure_shell() {
    print_header
    print_info "Configuring shell..."
    
    if [[ "$PLATFORM" == "macOS" ]]; then
        # Add Apex aliases to .zshrc
        if ! grep -q "# Apex Next" ~/.zshrc 2>/dev/null; then
            cat >> ~/.zshrc << 'EOF'

# ============================================================================
# Apex Next Configuration
# ============================================================================

# Apex directory
export APEX_DIR="$HOME/Apex_Next"

# Quick navigation
alias apex="cd $APEX_DIR"
alias apex-scripts="cd $APEX_DIR/System/Scripts"
alias apex-docs="cd $APEX_DIR/System/Documentation"

EOF
            print_success "Shell configured"
        else
            print_success "Shell already configured"
        fi
    fi
    
    sleep 1
}

# Step 10: Final Summary
show_summary() {
    print_header
    echo -e "${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║         Installation Complete!                         ║${NC}"
    echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo "Setup Summary:"
    echo "  Platform: $PLATFORM_DETAIL"
    echo "  Setup Type: $SETUP_TYPE"
    echo "  Sync Type: $SYNC_TYPE"
    echo "  User: $USER_NAME"
    echo "  Apex Directory: $APEX_DIR"
    echo ""
    echo "Next Steps:"
    echo "  1. Open Obsidian and select: $APEX_DIR as vault"
    echo "  2. Configure Syncthing (if needed): http://localhost:8384"
    echo "  3. Start working!"
    echo ""
    echo "Useful Commands:"
    echo "  apex          - Navigate to Apex directory"
    echo "  apex-scripts  - Navigate to Scripts"
    echo "  apex-docs     - Navigate to Documentation"
    echo ""
    print_info "Reload shell: source ~/.zshrc"
    echo ""
}

# Main Installation Flow
main() {
    select_use_case
    detect_platform
    install_dependencies
    configure_sync
    configure_user
    setup_syncthing
    create_structure
    install_obsidian
    configure_shell
    show_summary
}

# Run installer
main
