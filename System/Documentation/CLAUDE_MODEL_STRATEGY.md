---
doc_type: reference
topics: [claude-models, context-management, token-usage, strategy]
status: active
created: 2025-10-24
---

# Claude Model Selection Strategy

**Purpose:** Know which model to use for which task and when to switch
**Updated:** 2025-10-24
**Applies to:** VS Code Claude Code, Continue extension, any Anthropic API access

---

## Model Overview

### **Haiku (Fastest, Cheapest)**
- **Cost:** ~$0.80 / 1M tokens input
- **Speed:** Fastest
- **Capability:** Good for straightforward tasks
- **Context window:** 200K tokens
- **Best for:** Quick tasks, simple operations

### **Sonnet (Balanced, Recommended for Most Work)**
- **Cost:** ~$3 / 1M tokens input
- **Speed:** Medium
- **Capability:** Excellent reasoning, code generation, analysis
- **Context window:** 200K tokens
- **Best for:** Most actual work, consulting, complex problems

### **Opus (Most Capable, Slowest, Most Expensive)**
- **Cost:** ~$15 / 1M tokens input
- **Speed:** Slowest
- **Capability:** Best reasoning, most complex tasks
- **Context window:** 200K tokens
- **Best for:** Only when Sonnet hits a wall (rare)

---

## Model Selection Guide

### **Use Haiku For:**

**Session Start**
- Loading context files
- Reading priorities list
- Confirming understanding
- "Show me what we're working on"
- **Why:** Just file reading, no reasoning needed

**Simple Operations**
- Straightforward file edits
- Following established patterns
- Formatting/reformatting
- Creating from templates
- **Why:** Already defined, no creativity needed

**Verification**
- "Does this look right?"
- "Check syntax"
- "Format this"
- **Why:** Quick yes/no checks

**Status Checks**
- Git status
- File lists
- Summary of what's where
- **Why:** Information retrieval, not reasoning

**Examples:**
```
"Load QUICK_INDEX.md and tell me what's active"
"Format this Python code"
"Is this filename correct?"
```

**Estimate:** 70% of your sessions could be Haiku

---

### **Use Sonnet For:**

**Actual Work**
- Consulting invoicing logic
- Script debugging
- System design discussions
- File reorganization planning
- **Why:** Requires reasoning and problem-solving

**Code Generation**
- New scripts
- Dashboard improvements
- Automation logic
- **Why:** Needs thoughtful design

**Analysis & Planning**
- "How should we approach X?"
- "What's the best way to...?"
- Architectural decisions
- **Why:** Reasoning required

**Complex Debugging**
- "Why is this not working?"
- Error investigation
- Performance optimization
- **Why:** Multiple factors to consider

**Context-Heavy Work**
- Multiple files loaded
- Project history loaded
- Comparing approaches
- **Why:** Needs better reasoning with complex context

**Examples:**
```
"Debug why invoice generator only finds 1 session"
"Design Tim's client dashboard based on Bronwyn's"
"How should we handle historical invoice data?"
"Write a script to consolidate documentation files"
```

**Estimate:** 25-30% of your sessions need Sonnet

---

### **Use Opus For:**

**When Sonnet Fails**
- Complex architectural redesign
- Multi-layered problem solving
- Highly novel situation
- **Why:** If Sonnet can't solve it, try Opus

**Example:**
```
"Sonnet couldn't figure out the invoice issue.
Full context: [detailed explanation]. Any ideas?"
```

**Estimate:** <5% of sessions (if ever)

---

## Decision Tree

```
Starting session?
├─ YES → Use Haiku (load context, confirm understanding)
└─ NO → Continue

Already understand what we're doing?
├─ YES → Use Haiku (if task is simple/straightforward)
└─ NO → Use Sonnet

Task involves reasoning/design/debugging?
├─ YES → Use Sonnet
└─ NO → Use Haiku

Multiple files / complex context?
├─ YES → Use Sonnet
└─ NO → Use Haiku

Sonnet couldn't solve it after 2-3 tries?
├─ YES → Try Opus
└─ NO → Stay with Sonnet
```

---

## How to Switch Models

### **In VS Code Claude Code**

**Option 1: Settings (Global)**
```json
"claudeCode.selectedModel": "sonnet"
```
Edit `settings.json` and restart VS Code.

**Option 2: Per-Task (Recommended)**
Tell me directly:
- "Switch to Sonnet for this"
- "Use Haiku for this"
- "This might need Opus"

I'll remember within the conversation.

### **In Continue Extension**
Configuration in `.continue/config.json` - specify model per request type if needed.

---

## Context Management Per Model

### **Haiku Sessions**
- Load minimal context
- Just QUICK_INDEX + git log
- Fast feedback
- Use for: Confirmation, status, simple edits

### **Sonnet Sessions**
- Load specific task context
- Project files as needed
- Related documentation
- Use for: Actual work, problem-solving

### **Context Loading Strategy**

**Pattern 1: Session Start (Haiku)**
```
You: "Starting session"
Me:
  - Load QUICK_INDEX.md
  - Load APEX_PRIORITIES_2025-10-24.md (task list)
  - Show git log (last 5 commits)
  - Ask: "What would you like to work on?"
You: "Let's do consulting invoices"
Me: "Switching to Sonnet. Loading specific files..."
```

**Pattern 2: Mid-Session Switch**
```
You: "This is getting complex"
Me: "Ready to switch to Sonnet. [loads more context]"
```

**Pattern 3: Opus Escalation**
```
Me: "Sonnet and I tried [X], [Y], [Z]. Might need Opus."
You: "Okay, try Opus"
Me: "Loading full context for Opus..."
```

---

## Token Budget Per Session

### **Haiku Budget**
- Input: ~50,000 tokens per session (plenty for files + git log)
- Output: ~5,000 tokens per response
- Cost: ~$0.05 per 1000 token exchange

### **Sonnet Budget**
- Input: ~100,000 tokens (full project context)
- Output: ~10,000 tokens per response
- Cost: ~$0.30 per 1000 token exchange

### **Token Tracking**
- Claude Code shows token usage
- Watch for "approaching limit" warnings
- If >150k input tokens, consider breaking into 2 sessions
- Commit and summarize progress between sessions

---

## Cost Optimization

### **Current Pricing (Anthropic Direct)**
- Haiku: $0.80 / 1M input, $2.40 / 1M output
- Sonnet: $3 / 1M input, $15 / 1M output
- Opus: $15 / 1M input, $45 / 1M output

### **Examples**
- Session: 1 hour, mostly Haiku = ~$0.10
- Session: 2 hours, mixed Haiku+Sonnet = ~$0.30-0.50
- Session: 4 hours, mostly Sonnet = ~$1.00-1.50

### **Budget for Month**
- Heavy work month: ~$20-30
- Light month: ~$5-10
- Opus experimentation: +$10-20

---

## When Context Matters Most

### **Load Full Context → Use Sonnet**
- Complex consulting invoicing logic
- Obsidian integration work
- System architecture decisions
- Debugging multi-file issues

### **Load Minimal Context → Use Haiku**
- File formatting
- Status checks
- Simple edits
- Git operations
- Verification

---

## Decision Rules

**Rule 1:** Session start always uses Haiku until direction is clear

**Rule 2:** If task involves multiple files, use Sonnet

**Rule 3:** If task involves debugging, use Sonnet

**Rule 4:** If task involves design/planning, use Sonnet

**Rule 5:** If Haiku can do it, use Haiku (save money)

**Rule 6:** If you're unsure, start with Sonnet (better results worth extra cost)

---

## Knowledge Preservation

### **When to Capture**
- Discoveries about which model works best for what
- Token usage patterns you notice
- Cost per session type
- Quality differences you observe

### **Where to Capture**
- This file (CLAUDE_MODEL_STRATEGY.md)
- COMMIT_CONTEXT.md (session notes)
- DECISIONS.md (major decisions)

### **Example Entry (Add to This File)**
```markdown
## Learned Pattern - Oct 2025

**Discovery:** Consulting invoice debugging needs Sonnet
- Haiku tried but couldn't understand the issue
- Sonnet immediately saw the problem
- Cost difference: Negligible ($0.50 vs $0.05)
- Recommend: Always use Sonnet for invoice work
```

---

## Future Improvements

- [ ] Track actual token usage per task type
- [ ] Measure quality differences in output
- [ ] Build cost estimates based on historical data
- [ ] Create per-project model preferences
- [ ] Automated model selection based on task type?

---

## Current Settings

**VS Code settings.json:**
```json
"claudeCode.selectedModel": "haiku"
```

**Strategy:** Start with Haiku, switch to Sonnet when needed

**Decision:** Why not start with Sonnet?
- Cost: 3.75x more expensive
- Speed: Slower responses
- Overkill: 70% of tasks are straightforward
- Better: Save Sonnet for when you need it

**Risk:** Miss out on Sonnet's better reasoning
**Mitigation:** Easy to switch when needed, use for complex work

---

## Questions for Future

1. **Should we document per-project model preferences?**
   - Example: Consulting always Sonnet, System tasks mostly Haiku?

2. **Should we automate model selection?**
   - Example: File size > 10k lines → auto switch to Sonnet?

3. **Should we set budget limits?**
   - Example: $5/week, switch to Haiku if approaching limit?

4. **How to handle Opus?**
   - Ever needed? Worth keeping as option?
   - Who decides when to try Opus?

---

**TL;DR:**
- **Session start:** Haiku
- **Real work:** Sonnet
- **Stuck:** Try Opus
- **Cost:** Save $$ by using Haiku for simple stuff

**Next Review:** After 2 weeks of actual usage
