---
doc_type: session
topics: [recovery, crashes, continuity, windsurf]
audience: both
status: complete
---

# Windsurf Recovery & Continuity Guide

**Created:** 16/10/2025  
**Purpose:** Document how to recover from chat crashes and maintain long-running project conversations

---

## Understanding Windsurf's Memory System

### What Actually Exists

**Chat Storage:**
- Location: `~/.codeium/windsurf/cascade/`
- Format: `.pb` files (Protocol Buffer - binary format)
- Each file = one chat session (this current chat is 8.8MB)
- **Cannot be edited manually** (binary format)

**Memory Storage:**
- Location: `~/.codeium/windsurf/memories/`
- Format: `.pb` files (also binary - not human readable)
- 17 memory files created automatically (Sep 16 - Sep 25)
- Also contains `global_rules.md` (currently empty)

### Why You Can't See Memories in UI

**The Problem:**
- Windsurf creates memories automatically (you have 17 of them)
- They're stored as binary `.pb` files (not markdown)
- The UI "Customizations" section expects markdown files
- **This appears to be a UI limitation** - the memories exist but aren't surfaced

**What This Means:**
- Memories ARE being created (evidence: 17 .pb files)
- They're just not accessible through the UI
- You can't manually edit or view them
- This is likely a feature still in development

---

## How We Recovered From UTF-8 Crash

### What Happened
1. Previous chat crashed with "marshal message: string field contains invalid UTF-8"
2. Chat session was lost (couldn't continue)
3. BUT: All git commits were preserved

### How We Recovered
1. **Started new chat** (this one)
2. **Loaded minimal context:**
   - Checkpoint summary (provided automatically)
   - Git log (showed recent commits)
   - COMMIT_CONTEXT.md (our manual documentation)
   - NEXT_ACTION.md (handoff file)

3. **Reconstructed what was done:**
   - Read git commit messages
   - Read COMMIT_CONTEXT.md for nuance
   - Continued work from NEXT_ACTION.md

### Why This Worked
- **Git commits = source of truth** (work is never lost)
- **COMMIT_CONTEXT.md = nuance layer** (explains WHY decisions were made)
- **NEXT_ACTION.md = handoff** (clear next steps)
- **No dependency on chat history** (can start fresh anytime)

---

## Deleting Troublesome Messages

### Can You Delete Messages?

**Short answer:** Not directly in Windsurf (as far as I know)

**What you CAN do:**
1. **Start a new chat** (preserves work via git)
2. **Load context from files** (not from previous chat)
3. **Continue work** (using COMMIT_CONTEXT.md + NEXT_ACTION.md)

**What you CANNOT do:**
- Edit the `.pb` chat files (binary format)
- Delete individual messages from a chat
- Resume a crashed chat session

### Better Approach: Graceful Session Ending

**Before ending ANY session:**
1. Run `/milestone` (document what was done)
2. Commit all work with detailed messages
3. Update NEXT_ACTION.md (clear handoff)
4. Run `/end_session` (wrap up properly)

**If chat crashes before you can end:**
1. Start new chat
2. Run milestone script retroactively: `bash System/Scripts/prompts/milestone.sh`
3. Paste output to new chat
4. AI will document the work from git commits
5. Continue from there

---

## Using the Nuance Mode

### What Is Nuance Mode?

**Purpose:** Add context to commits that doesn't fit in commit messages

**When to use:**
- After completing a milestone
- When you want to add "why we did it this way" context
- To document what didn't work (failed approaches)
- To record user preferences (font sizes, layout choices, etc.)

### How to Use It

**Method 1: During Active Chat**
1. Complete some work
2. Run `/milestone` (AI documents what was done)
3. AI asks: "Review my documentation and add any nuance I'm missing"
4. You add details about:
   - Why certain decisions were made
   - What was tried and failed
   - User preferences that influenced choices
   - Technical details that matter for next session

**Method 2: Retroactively**
1. Run: `bash System/Scripts/prompts/add_nuance.sh`
2. Paste output to AI
3. AI reads recent commits
4. You provide nuance
5. AI updates COMMIT_CONTEXT.md

### What Gets Captured

**In COMMIT_CONTEXT.md:**
- What we built (features, fixes, improvements)
- Why this approach (problem → solution)
- Key decisions (with rationale)
- What worked / didn't work
- Technical details (code patterns, file locations)
- Nuance for next session (preferences, gotchas, limitations)

**Example from this session:**
- "Font sizes: Kept at 22px/14px (user rejected 20px/13px as 'way too small')"
- "35/65 split: Tested 45/55, 42/58, 35/65 - final choice gives max space"
- "Bronwyn's email is longest: If it fits, all others will"

---

## Establishing Context for Long Chats

### Current System (What We Built)

**Minimal Load at Start:**
1. Len_Quick_Context.md (user preferences)
2. voice_profile.md (communication style)
3. how_len_thinks.md (problem-solving approach)
4. NEXT_ACTION.md (what to do next)

**Git Commits as Context:**
- Detailed commit messages (what changed, why, impact)
- COMMIT_CONTEXT.md (nuance that doesn't fit in commits)
- Read last 3-5 commits at session start

**Trigger-Based Loading:**
- Don't load everything upfront
- Load additional context when needed
- User says "check knowledge base" or "@mentions a file"

### Why This Works Better Than Windsurf's Auto-Memory

**Problem with auto-memory:**
- Creates memories you can't see or edit
- No control over what gets remembered
- Binary format (not human readable)
- UI doesn't surface them properly

**Advantage of our system:**
- **You control what's documented** (via nuance mode)
- **Human readable** (markdown files)
- **Git versioned** (can see history, revert changes)
- **Explicit loading** (you know what context AI has)
- **Works across chats** (not tied to one session)

---

## Managing Chat History

### Current Chat Structure

**Your chats are stored as:**
- Binary `.pb` files in `~/.codeium/windsurf/cascade/`
- One file per chat session
- Current chat: `4537c3df-21a5-40be-9a1a-eba2c7eab630.pb` (8.8MB)
- Previous crashed chat: `ea2cd759-92e2-4498-997a-4d312e48073b.pb` (17MB)

**You have 19 chat sessions total** (Sep 16 - Oct 16)

### Organizing Chats by Project

**Option 1: Current Approach (Single Workspace)**
- All chats in one workspace
- Organize by starting each chat with project context
- Use file-based context (NEXT_ACTION.md, COMMIT_CONTEXT.md)
- **Advantage:** Simple, everything in one place
- **Disadvantage:** No visual separation between projects

**Option 2: Multiple Workspaces (Untested)**
- Create separate workspace per project
- Each workspace has its own chat history
- **Advantage:** Visual separation, cleaner organization
- **Disadvantage:** Unknown if Windsurf supports this well
- **Risk:** Might complicate context loading

### Recommendation: Stick with Current Approach

**Why:**
1. **Your Apex system IS the organization** (not Windsurf workspaces)
2. **File-based context works** (proven in this session)
3. **Git commits are portable** (work across any workspace)
4. **Windsurf workspaces are untested** (might not work as expected)

**How to maintain long chats:**
1. **Start each chat with clear project context:**
   - "Working on Apex_Next project"
   - "Focus: Invoice system for consulting clients"
   - Load relevant context files

2. **Use milestone commits frequently:**
   - Every 30-60 minutes of work
   - Before switching tasks
   - Before ending session

3. **Keep NEXT_ACTION.md updated:**
   - Clear handoff for next session
   - Specific next steps
   - Files to check

4. **End sessions gracefully:**
   - Run `/end_session`
   - Commit all work
   - Update documentation

---

## What Anthropic Is Building

### Claude's Extended Context

**What's coming:**
- Longer context windows (already at 200K tokens)
- Better context management (intelligent culling)
- Persistent memory across conversations
- **But:** Still in development, not available yet

### Should You Wait for It?

**No - keep using current system because:**

1. **Your system works NOW:**
   - Proven recovery from crashes
   - Clear documentation trail
   - Git-based (portable, versionable)

2. **Your system is MORE controllable:**
   - You decide what gets remembered
   - You can edit/update documentation
   - You can see what context AI has

3. **Your system is transferable:**
   - Works with any AI (Claude, GPT, etc.)
   - Not locked to one platform
   - Git commits work everywhere

4. **When Anthropic's system arrives:**
   - You can integrate it (not replace yours)
   - Use it for auto-capture, your system for curation
   - Best of both worlds

---

## Formal Process for Starting Project Chats

### Session Start Protocol

**1. Open Windsurf in Project Directory**
```bash
cd /Users/len/Apex_Next
code .  # or however you launch Windsurf
```

**2. Start New Chat with Context Load**
```
I'm working on [PROJECT NAME].

Please load:
- /Users/len/Apex_Next/NEXT_ACTION.md
- /Users/len/Apex_Next/COMMIT_CONTEXT.md (last entry only)
- Recent git commits (last 3-5)

Current focus: [WHAT YOU'RE WORKING ON]
```

**3. AI Confirms Context**
- AI reads files
- AI summarizes what was last done
- AI states next action from NEXT_ACTION.md
- You confirm or redirect

**4. Work Session**
- Make changes
- Commit frequently (every 30-60 min)
- Run `/milestone` when completing major work

**5. Session End**
- Run `/end_session`
- AI updates COMMIT_CONTEXT.md
- AI updates NEXT_ACTION.md
- Commit documentation
- Close chat

### If Chat Crashes Mid-Session

**Recovery Protocol:**
1. **Don't panic** - work is in git
2. **Start new chat**
3. **Load context** (same as session start)
4. **Run milestone retroactively:**
   ```bash
   bash System/Scripts/prompts/milestone.sh
   ```
5. **Paste output to new chat**
6. **AI documents from git commits**
7. **Continue work**

---

## Your Actual Options

### What Works NOW

**✅ File-based context system (what we built):**
- COMMIT_CONTEXT.md for nuance
- NEXT_ACTION.md for handoffs
- Git commits for work history
- Milestone scripts for documentation

**✅ Windsurf's auto-memory (limited):**
- Creates memories automatically
- Stored as binary .pb files
- Not accessible through UI
- Can't edit or view them
- **Use it passively, don't rely on it**

### What Doesn't Work Yet

**❌ Editing Windsurf memories:**
- Binary format (not editable)
- UI doesn't surface them
- Can't manually create/update

**❌ Deleting individual messages:**
- Can't edit .pb chat files
- Can't remove troublesome messages
- Must start new chat if needed

**❌ Multiple workspaces for projects:**
- Untested in Windsurf
- Unclear if it helps
- Your Apex system already provides organization

### What's Coming (Don't Wait For)

**⏳ Anthropic's extended context:**
- Better auto-memory
- Intelligent context culling
- Persistent memory
- **Timeline:** Unknown
- **Your action:** Keep using current system

---

## Recommendations

### For Long-Running Chats

1. **Use your current system** (it works)
2. **Commit every 30-60 minutes** (frequent milestones)
3. **Update NEXT_ACTION.md before ending** (clear handoff)
4. **Don't rely on Windsurf's auto-memory** (use it passively)
5. **End sessions gracefully** (run /end_session)

### For Project Organization

1. **Stick with single workspace** (simpler)
2. **Use Apex directory structure** (your organization)
3. **Start chats with project context** (explicit loading)
4. **Use @mentions for files** (trigger-based loading)

### For Recovery

1. **Git commits are source of truth** (always commit)
2. **COMMIT_CONTEXT.md is your safety net** (document nuance)
3. **NEXT_ACTION.md is your handoff** (clear next steps)
4. **New chat = fresh start** (load context from files)

---

## Summary

**Your Questions Answered:**

1. **How to recover from crashes?**
   - Start new chat, load context from files, continue work

2. **How to use nuance mode?**
   - Run `/milestone`, AI asks for nuance, you provide details

3. **Why can't you see memories in UI?**
   - Binary format, UI limitation, feature in development

4. **Can you delete troublesome messages?**
   - No, but you can start new chat and load context

5. **Should you use multiple workspaces?**
   - No, your Apex system already provides organization

6. **Should you wait for Anthropic's system?**
   - No, your system works now and is more controllable

7. **How to maintain long chats?**
   - Frequent commits, clear handoffs, graceful endings

**Bottom Line:**
Your file-based system is MORE robust than Windsurf's auto-memory because:
- You control what's documented
- It's human readable (markdown)
- It's git versioned (portable, editable)
- It works across chats and platforms
- It has proven recovery capability

Keep using it. Enhance it. Don't wait for AI companies to build something "better" - you already have something that works.
