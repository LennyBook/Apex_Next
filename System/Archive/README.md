# Chat Archive System

**Purpose:** Extract and preserve valuable thinking from AI chat sessions

---

## Quick Start: Save Windsurf Chats

### Method 1: Manual Extract (Recommended for now)

```bash
# Run the extraction script
./extract_windsurf_chat.sh

# Follow prompts:
# 1. Give chat a name
# 2. Paste chat content
# 3. Press Ctrl+D when done
```

### Method 2: Direct Copy-Paste

1. In Windsurf, scroll to top of chat (load all)
2. Select all (Cmd+A in chat panel)
3. Copy (Cmd+C)
4. Create file: `raw_chats/windsurf/YYYY-MM-DD_description.txt`
5. Paste and save

---

## Chat Storage Investigation

**Windsurf stores data in:**
- `~/Library/Application Support/Windsurf/User/globalStorage/state.vscdb`
- `~/Library/Application Support/Windsurf/User/workspaceStorage/*/state.vscdb`

**Format:** SQLite database

**Chat keys found:**
- `chat.ChatSessionStore.index` (currently empty)
- `windsurf.cascadeViewContainerId.state`

**Status:** Chat data location unclear - may be:
- Stored remotely (cloud)
- Cleared on close
- In different database
- Requires active session

**Current approach:** Manual copy-paste until we find automated method

---

## What to Save

**Priority chats:**
1. **This session** (Intelligence System design)
2. **Recent Apex work** (file organization, validation)
3. **DSNNW discussions** (game mechanics, design)
4. **Consulting setup** (invoice system, workflows)
5. **Old Grok chats** (Apex evolution, failed attempts)

---

## File Organization

```
System/Archive/
├── extract_windsurf_chat.sh   # Extraction tool
├── README.md                   # This file
│
├── raw_chats/                  # Original exports
│   ├── windsurf/
│   │   └── YYYYMMDD_HHMMSS_description.txt
│   ├── grok/
│   └── other/
│
├── parsed/                     # (Future) Structured data
├── indexed/                    # (Future) Searchable
└── artifacts/                  # (Future) Useful outputs
```

---

## Next Steps

1. **Save this session** (Intelligence System discussion)
2. **Save recent sessions** (while fresh in memory)
3. **Build parser** (when we have sample data)
4. **Create analysis tools** (after parser works)

---

## Technical Notes

**SQLite queries used:**
```bash
# List tables
sqlite3 state.vscdb ".tables"

# Find chat keys
sqlite3 state.vscdb "SELECT key FROM ItemTable WHERE key LIKE '%chat%'"

# Extract chat data
sqlite3 state.vscdb "SELECT value FROM ItemTable WHERE key = 'chat.ChatSessionStore.index'"
```

**Findings:**
- Chat index exists but empty
- May need active session to access
- Manual extraction works reliably
- Automated extraction: TBD

---

**Created:** 17/10/2025  
**Status:** Extraction method ready, parser not built yet  
**See also:** `System/Tasks/Planned/Chat_Archive_System.md`
