---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Apex Next - Structure Explained (For Len)

**Created:** 2025-10-04 09:09  
**Purpose:** Clear explanation of Apex_Next folder structure and WHY it's organized this way  
**Audience:** You (Len) - to understand the logic

---

## 🎯 The Core Principle

**You work in TWO places:**
1. **Windsurf** - Code, AI assistance
2. **Obsidian** - Notes, projects, tasks

**You rarely/never directly access:**
- System files
- Documentation
- Configuration

**So why have them?**

---

## 📂 Structure Breakdown

```
/Users/len/Apex_Next/
│
├── README.md                    # Entry point (rarely read)
├── Quick_Context.md             # AI reads (you don't)
├── STRUCTURE.md                 # Reference (rarely read)
├── Session_Summary_Latest.md    # AI reads (you don't)
├── .gitignore                   # Git config (automatic)
│
├── System/                      # Behind-the-scenes files
│   ├── Documentation/          # Guides, references
│   ├── Config/                 # Shell, timezone
│   ├── Prompts/                # AI session prompts
│   ├── Templates/              # File templates
│   ├── Tasks/                  # System development tasks
│   └── Sessions/               # Session history archive
│
└── Projects/                    # YOUR OBSIDIAN VAULT ⭐
    ├── _Dashboard.md
    ├── Client_Work/
    ├── Websites/
    ├── Writing/
    ├── Games/
    ├── Home/
    └── Learning/
```

---

## 🎯 What Each Part Does

### **Root Level (5 Files)**

**README.md**
- **Purpose:** Overview of Apex Next
- **You use it:** Once when starting, rarely after
- **AI uses it:** Never
- **Why keep:** Documentation standard, GitHub convention

**Quick_Context.md**
- **Purpose:** AI loads your preferences at session start
- **You use it:** Never directly (edit if preferences change)
- **AI uses it:** Every session start (`ss` command)
- **Why in root:** Referenced by session_start.md prompt
- **Must stay in root:** Shell commands reference it

**STRUCTURE.md**
- **Purpose:** Explains folder structure
- **You use it:** Reference when confused (like now!)
- **AI uses it:** Rarely
- **Why keep:** Documentation, onboarding

**Session_Summary_Latest.md**
- **Purpose:** Points to most recent session summary
- **You use it:** Never directly
- **AI uses it:** Every session start (loads context)
- **Why in root:** Referenced by `ss` command
- **Must stay in root:** Shell commands reference it
- **Updated by:** `update-latest` command

**.gitignore**
- **Purpose:** Git configuration
- **You use it:** Never (automatic)
- **AI uses it:** Never
- **Why keep:** Git requires it

---

### **System/ (Behind-the-Scenes)**

**System/Documentation/**
- **Purpose:** Guides, strategies, references
- **You use it:** When learning or referencing
- **AI uses it:** Rarely (already knows content)
- **Why have:** Knowledge base, onboarding, reference

**System/Config/**
- **Purpose:** Shell configuration, timezone
- **You use it:** When changing settings
- **AI uses it:** Reads timezone_context.md
- **Why have:** System configuration, portability

**System/Prompts/**
- **Purpose:** AI session management prompts
- **You use it:** Via shell commands (`ss`, `se`, `cr`, `hc`)
- **AI uses it:** Never directly (you paste content)
- **Why have:** Templates for session management

**System/Templates/**
- **Purpose:** Reusable file templates
- **You use it:** When creating new hubs, articles, etc.
- **AI uses it:** References when creating files
- **Why have:** Consistency, speed, standards

**System/Tasks/**
- **Purpose:** Tasks for developing Apex Next itself
- **You use it:** When improving the system
- **AI uses it:** Tracks system development
- **Why have:** Meta-project management

**System/Sessions/**
- **Purpose:** Historical archive of session summaries
- **You use it:** Review past sessions
- **AI uses it:** Never (only loads Latest)
- **Why have:** History, learning, rollback

---

### **Projects/ (YOUR WORK) ⭐**

**This is your Obsidian vault!**

**You use it:** Daily, constantly
**AI uses it:** When helping with projects
**Why have:** This IS your work

---

## 🔄 Session Management Flow

### **Files Involved:**

**1. Session_Summary_Latest.md (Root)**
- **Type:** Copy of most recent session
- **Updated:** By `update-latest` command
- **Purpose:** AI loads at session start
- **Location:** Root (must stay - referenced by commands)

**2. System/Sessions/YYYY-MM-DD/ (Archive)**
- **Type:** Historical record
- **Updated:** By AI at session end
- **Purpose:** Archive, reference, rollback
- **Location:** System/Sessions/ (organized by date)

### **The Flow:**

**Session End:**
1. You run `se` → Get prompt
2. Paste into Windsurf
3. AI creates `Session_Summary_2025-10-04.md`
4. You run `update-latest` → Copies to `Session_Summary_Latest.md`
5. Original moves to `System/Sessions/2025-10-04/`

**Session Start:**
1. You run `ss` → Get prompt
2. Paste into Windsurf
3. AI reads `Session_Summary_Latest.md` (always current)
4. AI loads context, ready to work

**Why This Way:**
- `Session_Summary_Latest.md` = Always current (no date changes needed)
- `System/Sessions/` = Archive (organized, searchable)
- Shell commands work automatically (no manual path updates)

---

## 🤔 Why Not Put Everything in System/?

### **Current Structure:**
```
/Users/len/Apex_Next/
├── Quick_Context.md             # Must stay (ss command)
├── Session_Summary_Latest.md    # Must stay (ss command)
├── System/
│   ├── Documentation/
│   ├── Config/
│   ├── Prompts/
│   ├── Templates/
│   ├── Tasks/
│   └── Sessions/
└── Projects/
```

### **Why Quick_Context.md and Session_Summary_Latest.md Stay in Root:**

**Shell commands reference them:**
```bash
# In session_start.md (loaded by ss command)
Read these files (FULL CONTENT):
1. /Users/len/Apex_Next/Quick_Context.md
2. /Users/len/windsurf_rules_for_len.md

For reference (if needed):
3. /Users/len/Apex_Next/Session_Summary_Latest.md
```

**If we move them:**
- Must update session_start.md
- Must update ss() function in zshrc_master.sh
- More complex, more fragile
- No real benefit

**Tradeoff:**
- ✅ Keep in root: Simple, works, no changes needed
- ❌ Move to System/: Cleaner root, but requires updates

**Recommendation:** Keep in root (functional > aesthetic)

---

## 📜 setup_structure.sh - Should It Move?

**Current:** `/Users/len/Apex_Next/setup_structure.sh`

**Purpose:**
- Created initial folder structure
- Used once
- Now reference/maintenance

**Recommendation:** Move to `System/Scripts/`

```
System/
└── Scripts/
    └── setup_structure.sh
```

**Why:**
- Not needed in root
- Rarely used
- System maintenance tool
- Cleaner root

---

## 🎯 Final Recommended Structure

```
/Users/len/Apex_Next/
│
├── README.md                    # Overview (rarely read)
├── Quick_Context.md             # AI context (you don't read)
├── STRUCTURE.md                 # Reference (when confused)
├── Session_Summary_Latest.md    # AI context (you don't read)
├── .gitignore                   # Git config (automatic)
│
├── System/                      # Behind-the-scenes
│   ├── Documentation/
│   │   ├── Guides/
│   │   ├── Strategy/
│   │   └── Reference/
│   ├── Config/
│   │   ├── shell/
│   │   └── timezone_context.md
│   ├── Prompts/
│   │   ├── session_start.md
│   │   ├── session_end.md
│   │   ├── context_refresh.md
│   │   └── health_check.md
│   ├── Templates/
│   │   ├── hub_template.md
│   │   ├── article_template.md
│   │   └── invoice_template.md
│   ├── Scripts/
│   │   └── setup_structure.sh
│   ├── Tasks/
│   │   └── setup_tasks.md
│   └── Sessions/
│       ├── 2025-10-01/
│       ├── 2025-10-02/
│       └── 2025-10-04/
│
└── Projects/                    # YOUR OBSIDIAN VAULT ⭐
    └── [Your work here]
```

**Root:** 5 essential files (minimal, functional)  
**System:** Everything else (organized, out of sight)  
**Projects:** Your work (Obsidian vault)

---

## 💡 Key Insights

### **1. You Don't Need to Understand System/**
- It's infrastructure
- Works behind the scenes
- Rarely accessed directly
- Like your Mac's /System/ folder

### **2. You Work in Projects/**
- This is your Obsidian vault
- This is what you see daily
- This is what matters

### **3. Root Files Are Functional**
- Quick_Context.md and Session_Summary_Latest.md must stay
- Referenced by shell commands
- AI loads them automatically
- You never touch them

### **4. Sessions/ Is Archive**
- Historical record
- Not active work
- Reference when needed
- Organized by date

---

## 🎯 Mental Model

**Think of Apex_Next like macOS:**

```
/System/                # macOS system files (you don't touch)
/Applications/          # Apps (you use)
/Users/len/             # Your work (you use daily)
```

**Apex_Next equivalent:**

```
/System/                # Apex system files (you don't touch)
/Quick_Context.md       # Config (automatic)
/Projects/              # Your work (you use daily) ⭐
```

**You work in Projects/, everything else is infrastructure.**

---

## ✅ Summary

**Root (5 files):**
- Minimal, functional
- AI automation files
- Rarely accessed by you

**System/ (organized):**
- Documentation, config, prompts
- Behind-the-scenes
- Reference when needed

**Projects/ (your vault):**
- **THIS IS WHERE YOU WORK**
- Obsidian opens here
- Daily access
- Your actual content

**The structure exists to support your work, not to be understood in detail.**

**You interact with Projects/ in Obsidian. Everything else "just works."**

---

**Does this clarify the logic, Len?**
