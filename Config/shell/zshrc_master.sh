# =============================================
# ZSH Configuration - Apex Next Master
# =============================================
# This is the master copy - keep in Apex_Next/Config/shell/
# Install with: cp Apex_Next/Config/shell/zshrc_master.sh ~/.zshrc

# --- Vi Mode Configuration ---
bindkey -v
export KEYTIMEOUT=1

# Vi mode key bindings
bindkey '^R' history-incremental-search-backward
bindkey -M vicmd 'u' undo
bindkey -M vicmd '/' history-incremental-search-backward
bindkey -M vicmd 'dw' kill-word
bindkey -M vicmd 'cw' vi-change-word
bindkey -M vicmd 'dd' kill-whole-line
bindkey -M vicmd 'yy' vi-yank-whole-line
bindkey -M vicmd 'h' backward-char
bindkey -M vicmd 'l' forward-char
bindkey -M vicmd 'b' vi-backward-word
bindkey -M vicmd 'w' vi-forward-word

# =============================================
# Apex Next System Configuration
# =============================================

# --- Core Paths ---
export APEX_NEXT="/Users/len/Apex_Next"
export APEX_ARCHIVE="/Users/len/Apex"
export PROJECTS="$APEX_NEXT/Projects"

# --- Path Configuration ---
export PATH="/Users/len/.codeium/windsurf/bin:$PATH"

# --- Editor Settings ---
export EDITOR="vim"
export PAGER="less -R"

# =============================================
# Apex Next Aliases
# =============================================

# --- Navigation ---
alias apex="cd $APEX_NEXT"
alias apexnext="cd $APEX_NEXT"
alias projects="cd $PROJECTS"
alias work="cd $PROJECTS"

# Project shortcuts
alias dsnnw="cd $PROJECTS/Games/DSNNW"
alias fpp="cd $PROJECTS/Games/FuturesPresentPast"
alias social="cd $PROJECTS/Writing/SocialMedia"
alias articles="cd $PROJECTS/Writing/Articles"
alias books="cd $PROJECTS/Writing/Books"
alias games="cd $PROJECTS/Games"
alias writing="cd $PROJECTS/Writing"
alias clients="cd $PROJECTS/Clients"
alias home="cd $PROJECTS/Home"

# --- Windsurf ---
alias ws="windsurf ."
alias wsapex="cd $APEX_NEXT && windsurf ."
alias wsprojects="cd $PROJECTS && windsurf ."

# --- Obsidian ---
alias obs="open -a Obsidian"
alias obsdash="open -a Obsidian $PROJECTS/_Dashboard.md"
alias obshub="open -a Obsidian $PROJECTS"

# --- Git ---
alias gs="git status"
alias ga="git add"
alias gc="git commit -m"
alias gp="git push"
alias gl="git log --oneline -10"
alias gd="git diff"

# --- File Operations ---
alias vhub="vim _Hub.md"
alias vtasks="vim Tasks/tasks.md"
alias vsummary="vim Sessions/\$(date +%Y-%m-%d)-*.md"

# --- Session Management ---
alias start-session="cat $APEX_NEXT/Prompts/session_start.md"
alias end-session="cat $APEX_NEXT/Prompts/session_end.md"
alias refresh-context="cat $APEX_NEXT/Prompts/context_refresh.md"
alias health-check="cat $APEX_NEXT/Prompts/health_check.md"

# =============================================
# Apex Next Functions
# =============================================

# Start Windsurf with Apex Next
apex-start() {
    cd $APEX_NEXT
    echo "Opening Apex Next in Windsurf..."
    echo ""
    echo "Copy this to start session:"
    echo "---"
    cat $APEX_NEXT/Prompts/session_start.md
    echo "---"
    windsurf .
}

# Start working on a project
work-on() {
    if [ -z "$1" ]; then
        echo "Usage: work-on [project-name]"
        echo "Available: dsnnw, fpp, social, articles, books, games, writing, clients, home"
        return 1
    fi
    
    case $1 in
        dsnnw)
            cd $PROJECTS/Games/DSNNW
            ;;
        fpp)
            cd $PROJECTS/Games/FuturesPresentPast
            ;;
        social)
            cd $PROJECTS/Writing/SocialMedia
            ;;
        articles)
            cd $PROJECTS/Writing/Articles
            ;;
        books)
            cd $PROJECTS/Writing/Books
            ;;
        games)
            cd $PROJECTS/Games
            ;;
        writing)
            cd $PROJECTS/Writing
            ;;
        clients)
            cd $PROJECTS/Clients
            ;;
        home)
            cd $PROJECTS/Home
            ;;
        *)
            echo "Unknown project: $1"
            return 1
            ;;
    esac
    
    echo "Opening $1 in Windsurf..."
    windsurf .
}

# Quick git commit with timestamp
quick-commit() {
    if [ -z "$1" ]; then
        echo "Usage: quick-commit 'commit message'"
        return 1
    fi
    
    git add .
    git commit -m "$(date +%Y-%m-%d): $1"
    echo "Committed: $(date +%Y-%m-%d): $1"
}

# Show session prompts
show-prompts() {
    echo "=== Available Session Prompts ==="
    echo ""
    echo "1. Session Start:"
    echo "   start-session"
    echo ""
    echo "2. Session End:"
    echo "   end-session"
    echo ""
    echo "3. Context Refresh:"
    echo "   refresh-context"
    echo ""
    echo "4. Health Check:"
    echo "   health-check"
}

# =============================================
# Custom Prompt
# =============================================

# Function to format path with project abbreviations
format_path() {
    local path=${PWD/$HOME/\~}
    
    # Apex Next abbreviation
    if [[ $path == *"Apex_Next"* ]]; then
        path=${path//Apex_Next/%F{cyan}ApexNext%f}
    fi
    
    # Projects abbreviation
    if [[ $path == *"/Projects"* ]]; then
        path=${path//\/Projects/%F{blue}\/Projects%f}
    fi
    
    # Project abbreviations
    if [[ $path =~ "Deep_Sea_NN_Wars" ]]; then
        path=${path//Deep_Sea_NN_Wars/%F{white}DSNNW%f}
    fi
    
    if [[ $path =~ "Futures_Present_Past" ]]; then
        path=${path//Futures_Present_Past/%F{white}FPP%f}
    fi
    
    # Color the rest in green
    echo "%F{green}$path%f"
}

# Set the prompt
setopt PROMPT_SUBST
PROMPT='%F{yellow}%n@Len: $(format_path) %# %f'

# =============================================
# Additional Customizations
# =============================================

# Set up command completion
autoload -Uz compinit
compinit

# Enable color support for ls (macOS)
export CLICOLOR=1
export LSCOLORS=ExGxBxDxCxEgEdxbxgxcxd

# Aliases for ls
alias ls='ls -G'
alias ll='ls -lh'
alias la='ls -lah'

# History configuration
HISTSIZE=10000
SAVEHIST=10000
HISTFILE=~/.zsh_history
setopt HIST_IGNORE_ALL_DUPS
setopt HIST_FIND_NO_DUPS
setopt SHARE_HISTORY

# Allow comments in interactive shells
setopt interactivecomments

# =============================================
# Startup Message
# =============================================

# Show helpful info on terminal start
echo ""
echo "🚀 Apex Next Environment Loaded"
echo ""
echo "Quick Commands:"
echo "  apex          - Go to Apex Next"
echo "  projects      - Go to Projects"
echo "  apex-start    - Start Windsurf with Apex Next"
echo "  work-on [project] - Start working on project"
echo "  show-prompts  - Show session management prompts"
echo ""
echo "Session Management:"
echo "  start-session    - Show session start prompt"
echo "  end-session      - Show session end prompt"
echo "  refresh-context  - Show context refresh prompt"
echo "  health-check     - Show health check prompt"
echo ""
