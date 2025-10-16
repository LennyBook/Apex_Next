---
doc_type: apex_system
topics: ['knowledge', 'reference', 'guide']
audience: developer
status: archived
---

# Apex Knowledge Base

**Last Updated:** 15/10/2025  
**Purpose:** What we've learned - successes, failures, patterns

---

## How to Use This File

**AI: Read this when:**
- ⚠️ User suggests approach that failed before
- ⚠️ Similar problem to one we've solved
- ⚠️ Considering new abstraction/system

**Update this when:**
- ✅ We solve a problem (document solution)
- ❌ We try something that fails (document why)
- 💡 We learn a pattern (document insight)

---

## Successes (What Worked)

### Session Management via .zshrc
**Problem:** Context loading was manual and error-prone  
**Solution:** Shell functions (ss, se, cr, hc) generate session prompts  
**Why it worked:** 
- Automated date/time insertion
- Consistent file loading
- Easy to use (one command)

**Applied to:** All session types  
**Date:** 2025-10-11

---

### Implementation Logs for Continuity
**Problem:** LLMs start from scratch each session  
**Solution:** Implementation Logs with "Session Handoff" sections  
**Why it worked:**
- Explicit "start here" for next session
- Documents decisions and rationale
- Prevents re-debating settled questions

**Applied to:** Complex, multi-session work  
**Date:** 2025-10-14

---

### Invoice Generation (HTML + Browser PDF)
**Problem:** Need professional invoices without complex tools  
**Solution:** Python generates HTML, Safari prints to PDF  
**Why it worked:**
- Simple tech stack (HTML/CSS)
- Browser handles PDF generation
- Easy to customize styling

**Applied to:** Consulting invoicing  
**Date:** 2025-10-14

---

## Failures (What Didn't Work)

### Over-Planning Before Testing
**Problem:** Spent hours designing systems without testing  
**Result:** Built complex solutions to non-existent problems  
**Why it failed:** 
- Assumptions about needs were wrong
- Complexity added without clear benefit
- No feedback loop to validate approach

**Lesson:** Build smallest testable unit, test immediately, iterate  
**Date:** Multiple sessions

---

### Hub Files (Old Apex)
**Problem:** Created _Hub.md files for navigation  
**Result:** Replaced by Obsidian Dashboards  
**Why it failed:**
- Dashboards do same thing better
- Obsidian-native features > custom files
- Hub concept was right, implementation was wrong

**Lesson:** Use platform features before building custom solutions  
**Date:** 2025-10-15

---

### Generic AI Praise
**Problem:** AI saying "Perfect!" "Great!" after every exchange  
**Result:** Annoying, not helpful  
**Why it failed:**
- Len doesn't need validation
- Wastes tokens and time
- Feels servile, not collaborative

**Lesson:** Skip generic praise, focus on substance  
**Date:** 2025-10-15

---

## Patterns (Recurring Insights)

### Single Source of Truth
**Pattern:** One file/location for each piece of information  
**Why it matters:** Prevents sync issues, reduces maintenance  
**Examples:**
- Client work log in one task file (not scattered)
- Invoice metadata in invoice file (not separate tracking)
- Properties in file itself (not external database)

---

### Modular Files with Properties
**Pattern:** Self-contained files with metadata (YAML frontmatter)  
**Why it matters:** Files are portable, queryable, standalone  
**Examples:**
- Client task files with properties (status, hours, rate)
- Invoice files with properties (amount, status, date)
- Article files with properties (topic, word_count, status)

---

### Context Precedence
**Pattern:** File-specific > Project-specific > User-general  
**Why it matters:** Prevents wrong context in specific work  
**Examples:**
- Bronwyn's invoice uses $AUD (file context)
- Even though Len lives in Slovakia with € (user context)
- Consulting project uses Australian conventions (project context)

---

### Build-Test-Document Cycles
**Pattern:** Small change → Test → Document → Next change  
**Why it matters:** Prevents over-engineering, maintains continuity  
**Examples:**
- Add properties to one file → Test Bases → Document result
- Not: Design entire Bases system → Implement → Hope it works

---

## Anti-Patterns (What to Avoid)

### Starting from Scratch
**Anti-pattern:** LLM suggests rebuilding working systems  
**Why it's bad:** Loses continuity, wastes time, ignores learnings  
**How to avoid:** Read Implementation Logs and DECISIONS.md first

---

### Solving Hypothetical Problems
**Anti-pattern:** Building features for imagined future needs  
**Why it's bad:** Adds complexity without clear benefit  
**How to avoid:** Only solve problems you have right now

---

### Abstraction Without Simplification
**Anti-pattern:** Adding new concepts that don't reduce complexity  
**Why it's bad:** Makes system harder to understand and maintain  
**How to avoid:** Test: Complexity Removed > Complexity Added?

---

### Multiple Sources of Truth
**Anti-pattern:** Same information in multiple places  
**Why it's bad:** Sync issues, maintenance burden, errors  
**How to avoid:** One canonical location, link to it from elsewhere

---

## Decision Framework

### When to Create New System
1. **Problem exists** (not hypothetical)
2. **Current approach is painful** (clear pain point)
3. **Simpler solutions tried** (exhausted simple options)
4. **Clear success criteria** (know what "working" looks like)
5. **Rollback plan exists** (can undo if it fails)

### When to Push Back
- User suggests rebuilding working system
- Proposed solution more complex than problem
- Similar approach failed before (check Failures section)
- Abstraction doesn't simplify
- Planning instead of testing

### When to Amplify
- Creative work (writing, narrative, design)
- Exploring possibilities (brainstorming)
- User explicitly in creative mode
- Idea has clear potential

---

**This file is living documentation. Update continuously as we learn.**
