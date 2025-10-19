---
doc_type: apex_user
topics: ['commands', 'quick-reference', 'guide']
audience: user
status: complete
---

# Apex Next - Quick Command Reference

**Last Updated:** 01/10/2025 16:31

---

## 🚀 Session Management (Most Used)

### **Quick Commands (Auto-Filled, Copy/Paste Ready)**

```bash
ss              # Session start - auto-fills time/date
se              # Session end - auto-fills time/date
cr              # Context refresh - auto-fills time
hc              # Health check - quick verification
```

**Usage:**
```bash
# Start new session
ss

# Start continuing session
ss "Continuing from yesterday"

# End session
se

# Refresh context during long session
cr

# Quick health check
hc
```

**What they do:**
- Generate ready-to-copy blocks with current time/date
- Clear visual markers (=== COPY THIS BLOCK ===)
- No manual editing needed
- Perfect for quick session management

---

### **Full Templates (Paginated with `less`)**

```bash
start-session       # View full session start template
end-session         # View full session end template
refresh-context     # View full context refresh template
health-check        # View full health check template
```

**Navigation in `less`:**
- `Space` or `f` - Next page
- `b` - Previous page
- `/search` - Search for text
- `q` - Quit

---

## 📂 Navigation

```bash
apex                # Go to /Users/len/Apex_Next
apexnext            # Same as apex
projects            # Go to /Users/len/Apex_Next/Projects
work                # Same as projects
```

### **Project Shortcuts**

```bash
# Games
dsnnw               # Deep Sea NN Wars
fpp                 # Futures Present Past
games               # Games folder

# Writing
social              # Social Media
articles            # Articles
books               # Books
writing             # Writing folder

# Other
clients             # Client work
home                # Home projects
```

---

## 🎯 Windsurf Integration

```bash
ws                  # Open Windsurf in current directory
wsapex              # Open Windsurf in Apex_Next
wsprojects          # Open Windsurf in Projects

apex-start          # Go to Apex_Next, show session prompt, open Windsurf
work-on [project]   # Go to project and open Windsurf
```

**Examples:**
```bash
work-on dsnnw       # Open DSNNW in Windsurf
work-on social      # Open Social Media in Windsurf
work-on articles    # Open Articles in Windsurf
```

---

## 📝 Obsidian Integration

```bash
obs                 # Open Obsidian
obsdash             # Open Obsidian to Dashboard
obshub              # Open Obsidian to Projects folder
```

---

## 🔧 Git Shortcuts

```bash
gs                  # git status
ga                  # git add
gc "message"        # git commit -m "message"
gp                  # git push
gl                  # git log --oneline -10
gd                  # git diff

quick-commit "msg"  # git add . && commit with timestamp
```

**Example:**
```bash
quick-commit "Updated article template"
# Creates commit: "2025-10-01: Updated article template"
```

---

## 📋 File Operations

```bash
vhub                # vim _Hub.md (in current project)
vtasks              # vim Tasks/tasks.md
vsummary            # vim today's session summary
```

---

## 💡 Help & Information

```bash
show-prompts        # Show all session management commands
```

---

## 🎨 Typical Workflows

### **Starting Your Day**

```bash
# Open terminal
apex                # Go to Apex_Next
ss                  # Get session start prompt
# Copy/paste into Windsurf
apex-start          # Open Windsurf
```

### **Working on a Project**

```bash
work-on dsnnw       # Opens DSNNW in Windsurf
# Do your work
gs                  # Check git status
quick-commit "Added combat system"
```

### **Switching Projects**

```bash
social              # Go to social media project
ws                  # Open Windsurf here
```

### **Long Session Context Refresh**

```bash
cr                  # Get context refresh prompt
# Copy/paste into Windsurf
```

### **Ending Your Day**

```bash
apex                # Go to Apex_Next
se                  # Get session end prompt
# Copy/paste into Windsurf
gs                  # Check git status
quick-commit "End of day commit"
```

---

## 🔥 Pro Tips

### **Command Chaining**
```bash
apex && ss          # Go to apex and show session start
projects && ls      # Go to projects and list contents
dsnnw && gs         # Go to DSNNW and check git status
```

### **Quick Navigation**
```bash
# From anywhere, jump to project and start working
work-on articles
```

### **Session Management**
```bash
# Quick check during long session
hc                  # Copy/paste to verify AI context

# After 4+ hours
cr                  # Refresh AI context
```

### **Git Workflow**
```bash
gs                  # Check status
ga .                # Add all
gc "Your message"   # Commit
gp                  # Push (when remote configured)
```

---

## 📖 Where to Find More

- **Full documentation:** `~/Apex_Next/README.md`
- **Quick context:** `~/Apex_Next/Quick_Context.md`
- **Quick start guide:** `~/Apex_Next/Quick_Start_Guide.md`
- **Structure guide:** `~/Apex_Next/STRUCTURE.md`
- **Session prompts:** `~/Apex_Next/Prompts/`

---

## 🆘 If Something Breaks

### **Shell config not working:**
```bash
# Restore from backup
cp ~/.zshrc.backup ~/.zshrc
source ~/.zshrc
```

### **Lost in directories:**
```bash
apex                # Always gets you back to Apex_Next
projects            # Always gets you to Projects
```

### **Git issues:**
```bash
apex
gs                  # Check status
gl                  # Check recent commits
```

### **Need help:**
```bash
show-prompts        # Show all commands
```

---

**Remember:** You can always type `show-prompts` to see available session commands!
