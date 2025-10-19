# Apex Next - Guided Installer for Windows
# Interactive setup wizard for new Apex installations

$ErrorActionPreference = "Stop"

# Configuration
$APEX_VERSION = "1.0.0"
$APEX_DIR = "$env:USERPROFILE\Apex_Next"

# Functions
function Print-Header {
    Clear-Host
    Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Blue
    Write-Host "║         Apex Next Setup v$APEX_VERSION                      ║" -ForegroundColor Blue
    Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Blue
    Write-Host ""
}

function Print-Success {
    param([string]$Message)
    Write-Host "✅ $Message" -ForegroundColor Green
}

function Print-Error {
    param([string]$Message)
    Write-Host "❌ $Message" -ForegroundColor Red
}

function Print-Info {
    param([string]$Message)
    Write-Host "ℹ️  $Message" -ForegroundColor Cyan
}

function Print-Warning {
    param([string]$Message)
    Write-Host "⚠️  $Message" -ForegroundColor Yellow
}

# Step 1: Welcome & Use Case Selection
function Select-UseCase {
    Print-Header
    Write-Host "What type of setup do you want?"
    Write-Host ""
    Write-Host "1. 🏠 Full System (Primary Workstation)"
    Write-Host "   - Complete Apex_Next with all projects"
    Write-Host "   - Local LAN sync with other devices"
    Write-Host "   - Full development environment"
    Write-Host ""
    Write-Host "2. 💼 Consulting Only (Travel/Mobile)"
    Write-Host "   - Just consulting projects"
    Write-Host "   - Lightweight, cloud-synced"
    Write-Host ""
    Write-Host "3. 👥 Multi-User (Shared Projects)"
    Write-Host "   - Own user folder + shared projects"
    Write-Host "   - Collaborative workspace"
    Write-Host ""
    Write-Host "4. 🎯 Project-Specific (Limited Access)"
    Write-Host "   - Access to specific projects only"
    Write-Host ""
    
    $choice = Read-Host "Enter choice [1-4]"
    
    switch ($choice) {
        "1" { $script:SETUP_TYPE = "full" }
        "2" { $script:SETUP_TYPE = "consulting" }
        "3" { $script:SETUP_TYPE = "multiuser" }
        "4" { $script:SETUP_TYPE = "project" }
        default { Print-Error "Invalid choice"; exit 1 }
    }
    
    Print-Success "Setup type: $script:SETUP_TYPE"
    Start-Sleep -Seconds 1
}

# Step 2: Platform Detection
function Detect-Platform {
    Print-Header
    Print-Info "Detecting platform..."
    
    $script:PLATFORM = "Windows"
    $script:ARCH = $env:PROCESSOR_ARCHITECTURE
    $script:PLATFORM_DETAIL = "Windows ($script:ARCH)"
    
    Print-Success "Platform: $script:PLATFORM_DETAIL"
    Start-Sleep -Seconds 1
}

# Step 3: Install Dependencies
function Install-Dependencies {
    Print-Header
    Print-Info "Installing dependencies..."
    Write-Host ""
    
    # Check for Chocolatey
    if (!(Get-Command choco -ErrorAction SilentlyContinue)) {
        Print-Info "Installing Chocolatey..."
        Set-ExecutionPolicy Bypass -Scope Process -Force
        [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
        Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
        Print-Success "Chocolatey installed"
    } else {
        Print-Success "Chocolatey already installed"
    }
    
    # Install Syncthing
    Print-Info "Installing Syncthing..."
    try {
        choco install syncthing -y
        Print-Success "Syncthing installed"
    } catch {
        Print-Warning "Syncthing installation skipped (may already be installed)"
    }
    
    # Install Python
    Print-Info "Installing Python..."
    try {
        choco install python -y
        Print-Success "Python installed"
    } catch {
        Print-Warning "Python installation skipped (may already be installed)"
    }
    
    # Install Git
    Print-Info "Installing Git..."
    try {
        choco install git -y
        Print-Success "Git installed"
    } catch {
        Print-Warning "Git installation skipped (may already be installed)"
    }
    
    Start-Sleep -Seconds 1
}

# Step 4: Sync Configuration
function Configure-Sync {
    Print-Header
    Write-Host "How will you sync Apex_Next?"
    Write-Host ""
    Write-Host "1. 🏠 Local LAN Only (Syncthing)"
    Write-Host "2. ☁️ Cloud Sync (OneDrive/Dropbox)"
    Write-Host "3. 🔄 Hybrid (LAN + Cloud)"
    Write-Host "4. 🌐 VPN/Tailscale (Remote LAN)"
    Write-Host ""
    
    $choice = Read-Host "Enter choice [1-4]"
    
    switch ($choice) {
        "1" { $script:SYNC_TYPE = "lan" }
        "2" { $script:SYNC_TYPE = "cloud" }
        "3" { $script:SYNC_TYPE = "hybrid" }
        "4" { $script:SYNC_TYPE = "vpn" }
        default { Print-Error "Invalid choice"; exit 1 }
    }
    
    Print-Success "Sync type: $script:SYNC_TYPE"
    Start-Sleep -Seconds 1
}

# Step 5: User Configuration
function Configure-User {
    Print-Header
    Write-Host "User Setup:"
    Write-Host ""
    Write-Host "Are you:"
    Write-Host "1. 👤 New User (Create new user folder)"
    Write-Host "2. 🔄 Existing User (Sync from another device)"
    Write-Host ""
    
    $choice = Read-Host "Enter choice [1-2]"
    
    if ($choice -eq "1") {
        $script:USER_NAME = Read-Host "Enter your name"
        $script:IS_NEW_USER = $true
    } else {
        $script:USER_NAME = Read-Host "Enter your existing username"
        $script:IS_NEW_USER = $false
    }
    
    $script:USER_FOLDER = "$APEX_DIR\Users\$script:USER_NAME"
    
    Print-Success "User: $script:USER_NAME"
    Start-Sleep -Seconds 1
}

# Step 6: Syncthing Setup
function Setup-Syncthing {
    if ($script:SYNC_TYPE -in @("lan", "hybrid", "vpn")) {
        Print-Header
        Print-Info "Setting up Syncthing..."
        
        # Start Syncthing service
        Start-Service -Name "Syncthing" -ErrorAction SilentlyContinue
        
        Start-Sleep -Seconds 3
        
        Write-Host ""
        $hasDevice = Read-Host "Do you have another Apex device to sync with? [Y/n]"
        
        if ($hasDevice -match "^[Yy]") {
            $primaryIP = Read-Host "Enter the IP address of your primary Apex device"
            
            Print-Info "Opening Syncthing web UI..."
            Print-Info "Please add device manually: http://localhost:8384"
            Print-Info "Primary device IP: $primaryIP"
            
            Start-Process "http://localhost:8384"
            
            Write-Host ""
            Read-Host "Press Enter when you've connected the devices..."
        }
    }
}

# Step 7: Create Folder Structure
function Create-Structure {
    Print-Header
    Print-Info "Creating Apex folder structure..."
    
    if ($script:SETUP_TYPE -eq "full") {
        # Full system structure
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\System\Scripts" | Out-Null
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\System\Documentation" | Out-Null
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\System\Config" | Out-Null
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\System\Context" | Out-Null
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\Projects\Home" | Out-Null
        New-Item -ItemType Directory -Force -Path "$APEX_DIR\Projects\Household" | Out-Null
        New-Item -ItemType Directory -Force -Path "$script:USER_FOLDER\Projects" | Out-Null
        New-Item -ItemType Directory -Force -Path "$script:USER_FOLDER\Voice" | Out-Null
        New-Item -ItemType Directory -Force -Path "$script:USER_FOLDER\Session_History" | Out-Null
    } elseif ($script:SETUP_TYPE -eq "consulting") {
        # Consulting only
        New-Item -ItemType Directory -Force -Path "$script:USER_FOLDER\Projects\Consulting" | Out-Null
    }
    
    Print-Success "Folder structure created"
    Start-Sleep -Seconds 1
}

# Step 8: Install Obsidian (optional)
function Install-Obsidian {
    Print-Header
    $installObs = Read-Host "Do you want to install Obsidian? [Y/n]"
    
    if ($installObs -match "^[Yy]") {
        try {
            choco install obsidian -y
            Print-Success "Obsidian installed"
        } catch {
            Print-Info "Please download Obsidian from: https://obsidian.md"
        }
    }
    
    Start-Sleep -Seconds 1
}

# Step 9: Configure PowerShell Profile
function Configure-Shell {
    Print-Header
    Print-Info "Configuring PowerShell..."
    
    $profilePath = $PROFILE
    $apexConfig = @"

# ============================================================================
# Apex Next Configuration
# ============================================================================

# Apex directory
`$env:APEX_DIR = "$APEX_DIR"

# Quick navigation
function apex { Set-Location `$env:APEX_DIR }
function apex-scripts { Set-Location "`$env:APEX_DIR\System\Scripts" }
function apex-docs { Set-Location "`$env:APEX_DIR\System\Documentation" }

"@
    
    if (!(Test-Path $profilePath)) {
        New-Item -ItemType File -Path $profilePath -Force | Out-Null
    }
    
    if (!(Select-String -Path $profilePath -Pattern "Apex Next" -Quiet)) {
        Add-Content -Path $profilePath -Value $apexConfig
        Print-Success "PowerShell configured"
    } else {
        Print-Success "PowerShell already configured"
    }
    
    Start-Sleep -Seconds 1
}

# Step 10: Final Summary
function Show-Summary {
    Print-Header
    Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Green
    Write-Host "║         Installation Complete!                         ║" -ForegroundColor Green
    Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Green
    Write-Host ""
    Write-Host "Setup Summary:"
    Write-Host "  Platform: $script:PLATFORM_DETAIL"
    Write-Host "  Setup Type: $script:SETUP_TYPE"
    Write-Host "  Sync Type: $script:SYNC_TYPE"
    Write-Host "  User: $script:USER_NAME"
    Write-Host "  Apex Directory: $APEX_DIR"
    Write-Host ""
    Write-Host "Next Steps:"
    Write-Host "  1. Open Obsidian and select: $APEX_DIR as vault"
    Write-Host "  2. Configure Syncthing (if needed): http://localhost:8384"
    Write-Host "  3. Start working!"
    Write-Host ""
    Write-Host "Useful Commands:"
    Write-Host "  apex          - Navigate to Apex directory"
    Write-Host "  apex-scripts  - Navigate to Scripts"
    Write-Host "  apex-docs     - Navigate to Documentation"
    Write-Host ""
    Print-Info "Reload PowerShell to use new commands"
    Write-Host ""
}

# Main Installation Flow
function Main {
    Select-UseCase
    Detect-Platform
    Install-Dependencies
    Configure-Sync
    Configure-User
    Setup-Syncthing
    Create-Structure
    Install-Obsidian
    Configure-Shell
    Show-Summary
}

# Run installer
Main
