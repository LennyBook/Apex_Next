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
alias apex="cd $APEX_NEXT && ls -la"
alias apexnext="cd $APEX_NEXT && ls -la"
alias projects="cd $PROJECTS && ls -la"
alias work="cd $PROJECTS && ls -la"

# Project shortcuts
alias dsnnw="cd $PROJECTS/Games/Deep_Sea_NN_Wars && ls -la"
alias fpp="cd $PROJECTS/Games/Futures_Present_Past && ls -la"
alias social="cd $PROJECTS/Writing/Social_Media && ls -la"
alias articles="cd $PROJECTS/Writing/Articles && ls -la"
alias books="cd $PROJECTS/Writing/Books && ls -la"
alias games="cd $PROJECTS/Games && ls -la"
alias writing="cd $PROJECTS/Writing && ls -la"
alias clients="cd $PROJECTS/Clients && ls -la"
alias home="cd $PROJECTS/Home && ls -la"

# Subfolder shortcuts - DSNNW
alias dsnnw-design="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Design && ls -la"
alias dsnnw-code="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Code && ls -la"
alias dsnnw-narrative="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Narrative && ls -la"
alias dsnnw-tasks="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Tasks && ls -la"
alias dsnnw-docs="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Documentation && ls -la"
alias dsnnw-assets="cd $PROJECTS/Games/Deep_Sea_NN_Wars/Assets && ls -la"

# Subfolder shortcuts - FPP
alias fpp-design="cd $PROJECTS/Games/Futures_Present_Past/Design && ls -la"
alias fpp-code="cd $PROJECTS/Games/Futures_Present_Past/Code && ls -la"
alias fpp-tasks="cd $PROJECTS/Games/Futures_Present_Past/Tasks && ls -la"

# Subfolder shortcuts - Writing
alias articles-drafts="cd $PROJECTS/Writing/Articles/Drafts && ls -la"
alias articles-pub="cd $PROJECTS/Writing/Articles/Published && ls -la"
alias social-drafts="cd $PROJECTS/Writing/Social_Media/Drafts && ls -la"
alias books-drafts="cd $PROJECTS/Writing/Books/Drafts && ls -la"

# Generic subfolder navigation (works from any project)
alias design="cd Design && ls -la"
alias code="cd Code && ls -la"
alias narrative="cd Narrative && ls -la"
alias tasks="cd Tasks && ls -la"
alias sessions="cd Sessions && ls -la"
alias docs="cd Documentation && ls -la"
alias assets="cd Assets && ls -la"
alias drafts="cd Drafts && ls -la"
alias published="cd Published && ls -la"
alias archive="cd Archive && ls -la"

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
alias gaa="git add -A"
alias gc="git commit -m"
alias gcm="git commit -m"
alias gca="git commit --amend"
alias gco="git checkout"
alias gp="git push"
alias gl="git log --oneline -10"
alias gll="git log --oneline -20"
alias gd="git diff"
alias gb="git branch"
alias gba="git branch -a"

# --- File Operations ---
alias vhub="vim _Hub.md"
alias vtasks="vim Tasks/tasks.md"
alias vsummary="vim Sessions/\$(date +%Y-%m-%d)-*.md"

# --- Session Management ---
alias start-session="cat $APEX_NEXT/System/Prompts/session_start.md | less"
alias end-session="cat $APEX_NEXT/System/Prompts/session_end.md | less"
alias context-refresh="cat $APEX_NEXT/System/Prompts/context_refresh.md | less"
alias health-check="cat $APEX_NEXT/System/Prompts/health_check.md | less"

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
    cat $APEX_NEXT/System/Prompts/session_start.md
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
            cd $PROJECTS/Games/Deep_Sea_NN_Wars
            ;;
        fpp)
            cd $PROJECTS/Games/Futures_Present_Past
            ;;
        social)
            cd $PROJECTS/Writing/Social_Media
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

# List all custom aliases
list-aliases() {
    echo "=== Apex Next Aliases ==="
    echo ""
    echo "Navigation:"
    alias | grep "cd \$" | sort
    echo ""
    echo "Git:"
    alias | grep "git" | sort
    echo ""
    echo "Other:"
    alias | grep -v "cd \$" | grep -v "git" | sort
}

# Show recent work (last 5 commits)
recent-work() {
    echo "=== Recent Commits ==="
    git log --oneline -5
    echo ""
    echo "=== Current Status ==="
    git status -s
}

# Quick backup current work
backup-work() {
    local backup_msg="${1:-Quick backup $(date +%H:%M)}"
    git add -A
    git commit -m "$backup_msg"
    echo "✅ Work backed up: $backup_msg"
}

# Show session prompts
show-prompts() {
    echo "=== Available Session Prompts ==="
    echo ""
    echo "1. Session Start:"
    echo "   start-session (view full template)"
    echo "   ss (quick copy/paste with auto-filled date/time)"
    echo ""
    echo "2. Session End:"
    echo "   end-session (view full template)"
    echo "   se (quick copy/paste with auto-filled date/time)"
    echo ""
    echo "3. Context Refresh:"
    echo "   context-refresh (view full template)"
    echo "   cr (quick copy/paste with auto-filled time)"
    echo ""
    echo "4. Health Check:"
    echo "   health-check (view full template)"
    echo "   hc (quick copy/paste)"
}

# Quick session start - auto-filled and ready to copy
ss() {
    local current_time=$(date +"%H:%M")
    local current_date=$(date +"%d/%m/%Y")
    local focus="${1:-general}"
    local session_type="${2:-New session}"
    
    # Determine mode and project hub based on focus
    local mode_file=""
    local project_hub=""
    local task_file=""
    local context_file=""
    local focus_name="General"
    
    case $focus in
        apex|apex-dev|apex-system|system)
            mode_file="System/Prompts/technical_mode.txt"
            task_file="System/Tasks/apex_system_tasks.md"
            project_hub=""
            focus_name="Apex System Setup"
            ;;
        consulting|client|clients)
            mode_file="System/Prompts/technical_mode.txt"
            project_hub="Projects/Consulting/_Hub.md"
            task_file="System/Tasks/consulting_tasks.md"
            context_file="System/Prompts/consulting_workflow_context.md"
            focus_name="Consulting"
            ;;
        website|web)
            mode_file="System/Prompts/technical_mode.txt"
            task_file="System/Tasks/website_tasks.md"
            focus_name="Website Development"
            ;;
        writing-x|x-posts|social)
            mode_file="System/Prompts/social_media_mode.txt"
            project_hub="Projects/Writing/Social_Media/_Hub.md"
            focus_name="Writing - X Posts"
            ;;
        writing-article|articles)
            mode_file="System/Prompts/writing_mode.txt"
            project_hub="Projects/Writing/Articles/_Hub.md"
            focus_name="Writing - Articles"
            ;;
        client-*)
            mode_file="System/Prompts/technical_mode.txt"
            client_name="${focus#client-}"
            project_hub="Projects/Consulting/Clients/${client_name^}/_Hub.md"
            task_file="System/Tasks/consulting_tasks.md"
            context_file="System/Prompts/consulting_workflow_context.md"
            focus_name="Client - ${client_name^}"
            ;;
        dsnnw|game-dsnnw)
            mode_file="System/Prompts/game_design_mode.txt"
            project_hub="Projects/Games/Deep_Sea_NN_Wars/_Hub.md"
            focus_name="Game - DSNNW"
            ;;
        fpp|game-fpp)
            mode_file="System/Prompts/game_design_mode.txt"
            project_hub="Projects/Games/Futures_Present_Past/_Hub.md"
            focus_name="Game - FPP"
            ;;
        *)
            mode_file=""
            project_hub=""
            focus_name="General"
            ;;
    esac
    
    echo ""
    echo "=== 📋 COPY THIS BLOCK ==="
    echo ""
    cat << EOF
/start

Current time: ${current_time} Slovakia time
Current date: ${current_date}
Session type: ${session_type}
Focus: ${focus_name}

Read these files (FULL CONTENT):
1. /Users/len/Apex_Next/Quick_Context.md
2. /Users/len/Apex_Next/System/Documentation/Reference/AI_COLLABORATION_GUIDE.md
3. /Users/len/Apex_Next/Users/Len/Voice/voice_profile.md
4. /Users/len/Apex_Next/Users/Len/Voice/how_len_thinks.md
5. /Users/len/Apex_Next/Session_Summary_Latest.md
6. /Users/len/Apex_Next/PROJECT_STATUS.md
7. /Users/len/Apex_Next/DECISIONS.md
EOF

    local file_num=8
    
    if [ -n "$context_file" ]; then
        echo "${file_num}. /Users/len/Apex_Next/${context_file}"
        ((file_num++))
    fi
    
    if [ -n "$task_file" ]; then
        echo "${file_num}. /Users/len/Apex_Next/${task_file}"
        ((file_num++))
    fi
    
    if [ -n "$mode_file" ]; then
        echo "${file_num}. /Users/len/Apex_Next/${mode_file}"
        ((file_num++))
    fi
    
    if [ -n "$project_hub" ]; then
        echo "${file_num}. /Users/len/Apex_Next/${project_hub}"
        ((file_num++))
    fi
    
    cat << EOF

Please confirm (context health check):
- My name: [Len]
- Language: [British English]
- Date format: [DD/MM/YYYY]
- Current time & date: [${current_time} Slovakia time, ${current_date}]
- Icons to use: [✅ 🔨 📋 ⚠️ 💡 🎯 🔄]
- Current focus: [${focus_name}]
- What we accomplished last session: [brief summary]
- What we're working on today: [current task]

If any of the above is incorrect or missing, STOP and reload context files.

Ready to continue.
EOF
    echo ""
    echo "=== END COPY BLOCK ==="
    echo ""
    echo "💡 Usage:"
    echo "   ss                    - General session"
    echo "   ss apex               - Apex system setup (Obsidian, Bases, plugins)"
    echo "   ss consulting         - Consulting work (includes tasks + context)"
    echo "   ss website            - Website development (includes tasks)"
    echo "   ss writing-x          - X posts session"
    echo "   ss writing-article    - Articles session"
    echo "   ss client-bronwyn     - Client session"
    echo "   ss dsnnw              - DSNNW game session"
    echo ""
}

# Quick session end - auto-filled and ready to copy
se() {
    local current_time=$(date +"%H:%M")
    local current_date=$(date +"%d/%m/%Y")
    local today=$(date +"%Y-%m-%d")
    local focus="${1:-general}"
    
    # Determine task file based on focus
    local task_file=""
    case $focus in
        apex|apex-dev|apex-system|system)
            task_file="System/Tasks/apex_system_tasks.md"
            ;;
        consulting|client|clients)
            task_file="System/Tasks/consulting_tasks.md"
            ;;
        website|web)
            task_file="System/Tasks/website_tasks.md"
            ;;
        dsnnw|game-dsnnw)
            task_file="System/Tasks/dsnnw_tasks.md"
            ;;
        fpp|game-fpp)
            task_file="System/Tasks/fpp_tasks.md"
            ;;
    esac
    
    echo ""
    echo "=== 📋 COPY THIS BLOCK ==="
    echo ""
    cat << EOF
/end

Current time: ${current_time} Slovakia time
Current date: ${current_date}
Focus: ${focus}

Please complete session end protocol:

1. UPDATE TASKS:
EOF

    if [ -n "$task_file" ]; then
        echo "   - Open ${task_file}"
    fi
    
    cat << EOF
   - Mark completed tasks (move to ✅ Completed section with date)
   - Add new tasks discovered during session
   - Update in-progress tasks with current status
   - Note any blockers

2. CREATE CONTEXT FOR NEXT SESSION:
   - File: System/Session_History/${today}/context_for_next_session.md
   - Include: Where we are, what's completed, what's next, blockers, questions

3. CREATE SESSION SUMMARY:
   - File: System/Session_History/${today}/Session_Summary_${today}.md
   - Include: Accomplishments, files created/modified, decisions, next steps

4. UPDATE SESSION_SUMMARY_LATEST:
   - Copy: System/Session_History/${today}/Session_Summary_${today}.md
   - To: Session_Summary_Latest.md

5. UPDATE PROJECT_STATUS.md:
   - Update relevant project sections
   - Mark completed items
   - Update progress percentages

6. COMMIT TO GIT:
   - Command: git add -A && git commit -m "Session ${today}: [brief description]"
   - Include: What was accomplished, files created, what's next

7. CONFIRM COMPLETION:
   - ✅ Tasks updated
   - ✅ Context created
   - ✅ Summary created
   - ✅ Latest updated
   - ✅ PROJECT_STATUS updated
   - ✅ Git committed

Thank you!
EOF
    echo ""
    echo "=== END COPY BLOCK ==="
    echo ""
    echo "💡 AI will handle everything (tasks, context, summary, commit)"
    echo "💡 No manual commands needed"
    echo ""
}

# Quick context refresh - auto-filled
cr() {
    local current_time=$(date +"%H:%M")
    
    echo ""
    echo "=== 📋 COPY THIS BLOCK ==="
    echo ""
    cat << EOF
/refresh

Current time: ${current_time} Slovakia time

Context refresh requested. Please re-read:
1. /Users/len/Apex_Next/Quick_Context.md
2. /Users/len/windsurf_rules_for_len.md

Confirm you remember:
- My name and preferences
- Current project focus
- What we're working on

Ready to continue.
EOF
    echo ""
    echo "=== END COPY BLOCK ==="
    echo ""
}

# Quick health check
hc() {
    local current_time=$(date +"%H:%M")
    
    echo ""
    echo "=== 📋 COPY THIS BLOCK ==="
    echo ""
    cat << EOF
/health-check

Current time: ${current_time} Slovakia time

Quick verification (use icons in response):
- What's my name?
- What's my language preference?
- What date format do I use?
- What icons should you use?
- What's our current focus?
- What are we working on right now?
- What was the last thing we discussed?

If you can answer all of these correctly with icons, context is healthy.
If not, we need to refresh context.
EOF
    echo ""
    echo "=== END COPY BLOCK ==="
    echo ""
}

# Update Session_Summary_Latest.md to point to today's summary
update-latest() {
    local today=$(date +"%Y-%m-%d")
    local summary_file="$APEX_NEXT/System/Session_History/${today}/Session_Summary_${today}.md"
    local latest_link="$APEX_NEXT/Session_Summary_Latest.md"
    
    if [ -f "$summary_file" ]; then
        cp "$summary_file" "$latest_link"
        echo "✅ Updated Session_Summary_Latest.md → Session_Summary_${today}.md"
        echo ""
        echo "Source: System/Session_History/${today}/Session_Summary_${today}.md"
        echo "Next session will reference today's summary automatically."
    else
        echo "❌ Session_Summary_${today}.md not found in System/Session_History/${today}/"
        echo ""
        echo "Available summaries:"
        ls -1 "$APEX_NEXT/System/Session_History"/*/Session_Summary_*.md 2>/dev/null
    fi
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
    
    # Project abbreviations (show short names in prompt)
    if [[ $path =~ "Deep_Sea_NN_Wars" ]]; then
        path=${path//Deep_Sea_NN_Wars/%F{magenta}DSNNW%f}
    fi
    
    if [[ $path =~ "Futures_Present_Past" ]]; then
        path=${path//Futures_Present_Past/%F{magenta}FPP%f}
    fi
    
    if [[ $path =~ "Social_Media" ]]; then
        path=${path//Social_Media/%F{magenta}Social%f}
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
alias lsl='ls -la'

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
echo "  dsnnw         - Go to Deep Sea NN Wars"
echo "  lsl           - List files (ls -la)"
echo ""
echo "Session Management:"
echo "  ss            - Session start (copy/paste ready)"
echo "  se            - Session end (copy/paste ready)"
echo "  cr            - Context refresh"
echo "  hc            - Health check"
echo ""
echo "Git Shortcuts:"
echo "  gs            - git status"
echo "  gaa           - git add -A"
echo "  gc 'msg'      - git commit -m"
echo "  backup-work   - Quick commit backup"
echo "  recent-work   - Show recent commits"
echo ""
echo "Utilities:"
echo "  list-aliases  - Show all aliases"
echo "  show-prompts  - Show session commands"
echo "  work-on [project] - Open project in Windsurf"
echo ""
