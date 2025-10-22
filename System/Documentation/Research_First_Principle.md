---
doc_type: principle
status: active
topics: [development-philosophy, research, industry-standards, best-practices]
priority: high
created: 2025-10-22
related: [Intelligence_System_Development.md, Multi_User_Multi_Platform_Strategy.md]
---

# Research First Principle

**Created:** 2025-10-22  
**Status:** Active Development Philosophy  
**Priority:** High

---

## Core Principle

**Before building anything, research what industry solutions already exist for solving the problem.**

This prevents wasted time and ensures we leverage existing knowledge and best practices.

---

## The Problem: "What We Don't Know"

### For Len (User)
- May not know what solutions already exist
- May not know industry best practices
- May not know what's possible with current technology
- May not know the pitfalls others have encountered

### For AI (Assistant)
- Training data has cutoff dates
- May not have context on latest solutions
- May not know user's specific constraints
- May suggest building from scratch when solutions exist

### The Danger
When Len says "I want to do X" and AI says "Great! Let's build that now!" without context:
- ❌ Waste time reinventing the wheel
- ❌ Miss better existing solutions
- ❌ Ignore industry standards
- ❌ Create maintenance burden
- ❌ Build platform-specific when platform-agnostic exists

---

## The Solution: Research First Workflow

### Step 1: Identify the Problem
**What are we trying to solve?**
- Be specific about the actual problem
- Separate the problem from potential solutions
- Understand constraints and requirements

### Step 2: Research Industry Solutions
**What already exists?**
- Search for existing tools/frameworks
- Look for industry standards
- Check what major players use
- Find open-source solutions
- Review academic research

### Step 3: Evaluate Options
**What's the best approach?**
- Compare existing solutions
- Assess pros/cons
- Consider platform-agnosticism
- Evaluate maintenance burden
- Check community support

### Step 4: Decide: Build, Adapt, or Adopt
**What should we do?**
- **Adopt:** Use existing solution as-is
- **Adapt:** Modify existing solution for our needs
- **Build:** Create custom solution (only if necessary)

### Step 5: Document Decision
**Why did we choose this approach?**
- Record research findings
- Document decision rationale
- Note alternatives considered
- Track for future reference

---

## Real-World Examples

### Example 1: Context Management (Intelligence System)

**Problem:** Need to maintain context across AI sessions

**Research:**
- Anthropic's Claude Skills (platform-specific)
- OpenAI's GPT Memory (platform-specific)
- Cursor's .cursorrules (IDE-specific)
- Windsurf's Memories (platform-specific, unreliable)

**Decision:** Build platform-agnostic context bundles
- **Why:** All existing solutions are vendor-locked
- **Advantage:** Works with any LLM, any IDE, any platform
- **Trade-off:** More work upfront, but future-proof

**Documented in:** `Intelligence_System_Development.md`

---

### Example 2: Task Management Enhancement

**Problem:** Need better task tracking across projects

**Current Implementation:** Checkbox system with date-based movement (Bronwyn Dashboard)

**Before Building System-Wide:**
1. ✅ Research existing task management systems
2. ✅ Check Obsidian plugins (Tasks, Dataview, etc.)
3. ✅ Review industry approaches (GTD, Kanban, etc.)
4. ✅ Evaluate what works in current implementation
5. ⏳ Decide: Build custom, adapt existing, or hybrid

**Status:** Research phase - not yet building

**Documented in:** `Intelligence_System_Development.md` (Task Management Enhancement section)

---

### Example 3: Windsurf Memories Investigation

**Problem:** Windsurf claims to create memories, but they're not accessible

**Research Needed:**
1. ✅ Find where memories are stored (SQLite databases)
2. ⏳ Check Windsurf documentation/release notes
3. ⏳ Investigate trigger phrases
4. ⏳ Determine if accessible via API
5. ⏳ Evaluate if worth using vs our own system

**Current Findings:**
- Memories stored in: `/Users/len/Library/Application Support/Windsurf/`
- Database format: SQLite (state.vscdb)
- UI shows "No auto-generated memories" despite creation claims
- Trigger phrases: "document", "remember", "intent", "note for future"
- **Conclusion:** Unreliable, platform-locked, not accessible

**Decision:** Use our own Intelligence System (platform-agnostic, Git-tracked)

---

## When to Skip Research

**Research first doesn't mean research forever.**

Skip or minimize research when:
- ✅ Problem is unique to your specific workflow
- ✅ Existing solutions are all platform-locked and you need agnostic
- ✅ You've already researched similar problems recently
- ✅ It's a quick experiment/prototype (< 1 hour)
- ✅ You're learning by doing (educational purpose)

**But still document:**
- Why you skipped research
- What you built
- What you learned
- Whether it should be replaced later

---

## Implementation Guidelines

### For Len (User)

**When requesting something new:**
1. State the problem, not just the solution
2. Ask: "What exists for this already?"
3. Request research before building
4. Be open to existing solutions

**Example:**
- ❌ "Let's build a task tracking system"
- ✅ "I need better task tracking. What solutions exist? Should we build or adapt?"

---

### For AI (Assistant)

**When user requests something:**
1. Identify if it's a new problem or existing need
2. If new: Suggest research first
3. If exists: Reference industry solutions
4. Present options: Build vs Adapt vs Adopt
5. Document the decision

**Response Template:**
```markdown
## Problem Identified
[Restate the problem]

## Research Needed
Before building, let's research:
1. [What to research]
2. [Where to look]
3. [What to compare]

## Existing Solutions
[List known solutions]

## Recommendation
[Build/Adapt/Adopt with rationale]

## Next Steps
[What to do next]
```

---

## Persistence Problem Context

### The Challenge
AI assistants (including me) don't persist context between sessions naturally.

### Industry Approaches

**Platform-Specific Solutions:**
- **Claude Projects:** Anthropic's approach (Claude-only)
- **GPT Memory:** OpenAI's approach (GPT-only)
- **Cursor Rules:** IDE-specific (.cursorrules files)
- **Windsurf Memories:** Platform-specific (unreliable)

**Problems with Platform-Specific:**
- ❌ Vendor lock-in
- ❌ Not portable
- ❌ Can't switch tools
- ❌ Not shareable across platforms
- ❌ Lost if platform changes

**Our Approach (Platform-Agnostic):**
- ✅ Markdown-based documentation
- ✅ Git version control
- ✅ Context bundles (.apex files)
- ✅ Works with any LLM
- ✅ Works with any IDE
- ✅ Human-readable
- ✅ Shareable

**Trade-off:**
- More manual (no auto-loading yet)
- Requires discipline to maintain
- But: Complete control and portability

---

## Documentation Strategy

### Where to Document

**Research Findings:**
- `System/Documentation/Research_Notes/`
- Include: What was researched, findings, decision

**Decisions:**
- Relevant task/project documentation
- Include: Why this approach, alternatives considered

**Principles:**
- `System/Documentation/` (like this file)
- Include: General guidelines, philosophy

**Implementation:**
- Code comments
- README files
- Technical documentation

---

## Success Metrics

**How do we know this principle is working?**

✅ **Fewer "we should have researched first" moments**
✅ **Better decisions (informed by industry knowledge)**
✅ **Less rework (didn't build wrong thing)**
✅ **More reuse (leveraging existing solutions)**
✅ **Faster development (not reinventing wheel)**

---

## Related Principles

- **Platform Agnostic First:** Prefer solutions that work everywhere
- **Document Everything:** Capture decisions and rationale
- **Own Your Intelligence:** Don't rely on vendor-specific systems
- **Simple Over Complex:** Start with simplest solution that works

---

## Next Actions

1. ✅ Document this principle (this file)
2. ⏳ Research Windsurf memory system thoroughly
3. ⏳ Create research template for future investigations
4. ⏳ Add research phase to project workflow
5. ⏳ Build research notes repository

---

## Notes

**Key Insight:** The time spent researching is almost always less than the time wasted building the wrong thing.

**Philosophy:** Stand on the shoulders of giants, but know which giants to stand on.

**Vision:** Make informed decisions based on industry knowledge, not just enthusiasm.

---

**Status:** Active principle - apply to all new development
