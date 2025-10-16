# Jana's Apex_Next Workspace

**Status:** Not yet onboarded  
**Created:** 16/10/2025  
**Purpose:** Future workspace for Jana when she starts using Apex_Next

---

## Current Situation

**Jana is Len's wife** and will be onboarded to use Apex_Next at some point in the future.

**This folder exists to:**
1. Prepare for multi-user support
2. Keep user-specific files separate
3. Ensure Len's and Jana's work don't mix

---

## What Will Go Here (When Jana Starts)

### Session_History/
Jana's AI session summaries and history (separate from Len's)

### Voice/
Jana's voice profile, writing style, preferences (if she uses AI for writing)

### Quick_Context/
Jana's personal context file (like Len_Quick_Context.md)

### Projects/ (maybe)
If Jana has her own projects that don't overlap with Len's

---

## How This Works

**Users/ folder structure:**
```
Users/
├── Len/                    # Len's user-specific files
│   ├── Session_History/    # All Len's AI sessions
│   ├── Voice/              # Len's voice profile
│   └── Len_Quick_Context.md
│
└── Jana/                   # Jana's user-specific files (when onboarded)
    ├── Session_History/    # Jana's AI sessions
    ├── Voice/              # Jana's voice profile (if needed)
    └── Jana_Quick_Context.md
```

**Why separate users?**
- Different session histories
- Different voice profiles
- Different AI preferences
- Different context needs
- Prevents confusion when AI loads context

---

## When Jana Gets Onboarded

**Steps to take:**
1. Create `Jana_Quick_Context.md` (like Len's)
2. Create `Session_History/` folder
3. If Jana writes: Create `Voice/` folder with her voice profile
4. Update session start scripts to support user selection
5. Create Jana-specific prompts if needed

**What NOT to do:**
- Don't mix Jana's sessions with Len's
- Don't assume Jana wants the same AI behavior as Len
- Don't share voice profiles (they're personal)

---

## Current Status

**Jana has NOT been onboarded yet.**

This folder exists as a placeholder to:
- Demonstrate multi-user architecture
- Prepare for future expansion
- Keep the system organized from the start

**When Jana is ready to use Apex_Next, this README will be updated with her actual setup.**

---

**Last Updated:** 16/10/2025  
**Next Action:** Wait for Jana to express interest in using Apex_Next
