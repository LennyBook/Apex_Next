---
doc_type: research-agenda
created: 2025-10-23
status: active
priority: high
topics: [intelligence-system, tokens, context, llm-optimization, documentation-strategy, mcp]
---

# Intelligence System Research Topics

**Created:** 23 October 2025  
**Purpose:** Document key research areas for Intelligence System design and optimization  
**Session:** To be explored in first VS Code/Claude session

---

## 🎯 Research Areas

### 1. Token Economics & Context Optimization

**Questions to Answer:**
- How do tokens work? (Input vs output, pricing, limits)
- What is the actual cost difference: images vs text?
- Image-as-text compression: Is it really 10x more efficient?
- When should we use images vs text for context sharing?
- Screenshot of typed prompt vs pasted text: processing cost comparison?

**Why This Matters:**
- Optimize API costs ($5 credit needs to last)
- Understand trade-offs for different context types
- Design Intelligence System to use most efficient method based on intent

**Research Tasks:**
- [ ] Document Claude's token pricing (Sonnet 4, Haiku, Opus)
- [ ] Test: Screenshot vs text for same content (measure tokens used)
- [ ] Research: Image-as-text compression papers/techniques
- [ ] Create decision matrix: When to use images vs text
- [ ] Calculate: Cost per interaction for different approaches

**Observations So Far:**
- Images require less explanation from user (context saving)
- But what's the processing cost on AI side?
- Need empirical data, not assumptions

---

### 2. LLM Model Selection Strategy

**Questions to Answer:**
- What are the differences between Claude models? (Sonnet 4, 3.7, 3.5, Haiku, Opus)
- Which model for which task in Apex?
- Cost vs capability trade-offs?
- When to use cheaper models (Haiku) vs expensive (Opus)?
- Model selection during development vs production?

**Why This Matters:**
- Different tasks need different capabilities
- Cost optimization without sacrificing quality
- Right tool for the right job

**Research Tasks:**
- [ ] Document all Claude model capabilities and pricing
- [ ] Map Apex tasks to appropriate models:
  - Pre-commit validation (needs speed)
  - Code generation (needs accuracy)
  - Documentation writing (needs clarity)
  - Planning/architecture (needs reasoning)
  - Quick questions (needs speed)
- [ ] Create model selection decision tree
- [ ] Test: Same task across different models (compare results + cost)
- [ ] Design: Automatic model selection based on task type

**Initial Thoughts:**
- Sonnet 4: General purpose, good balance
- Haiku: Fast validation, quick checks
- Opus: Complex reasoning, architecture decisions
- But need data to validate assumptions

---

### 3. Documentation Architecture: AI vs User

**Questions to Answer:**
- How to differentiate AI-facing vs user-facing documentation?
- Where should each type live in file structure?
- How to prevent AI from creating new docs when existing ones exist?
- How to make documentation "discoverable" for AI?
- How to ensure documentation evolves without fragmenting?

**Why This Matters:**
- AI keeps recreating what already exists
- Documentation fragments across multiple files
- Hard to maintain single source of truth
- Need clear classification system

**Current Issues:**
- AI_Instructions.md vs user documentation (overlap?)
- Session_Protocol.md vs actual session scripts (duplication?)
- Multiple files saying similar things
- AI doesn't always check what exists before creating

**Research Tasks:**
- [ ] Audit all current documentation (what exists, where, purpose)
- [ ] Create classification system:
  - AI Instructions (how AI should behave)
  - AI Reference (what AI should know about system)
  - User Documentation (how user should use system)
  - Technical Documentation (how system works)
  - Planning Documentation (what we're building)
- [ ] Design file naming convention that indicates audience
- [ ] Create master index/registry of all documentation
- [ ] Design: How AI checks registry before creating new docs
- [ ] Implement: Documentation lifecycle (create → update → archive)

**Potential Solutions:**
- Master documentation registry (AI checks first)
- Clear naming: `AI_*.md` vs `USER_*.md` vs `TECH_*.md`
- Git MCP: AI queries "does doc about X exist?"
- Pre-commit check: Flag new docs that might duplicate existing

---

### 4. Runtime AI Guidance: Beyond Git Hooks

**Questions to Answer:**
- How to guide AI behavior at runtime (not just at commit)?
- What can Git MCP do to enforce best practices?
- What other MCPs or tools can provide guardrails?
- How to make AI reference existing work vs creating new?
- How to reduce reliance on AI's context window/memory?

**Why This Matters:**
- Git hooks only run at commit (too late sometimes)
- AI should check documentation BEFORE working
- AI should validate approach BEFORE implementing
- Need proactive guidance, not reactive validation

**Current Limitations:**
- AI relies on context window (limited, expensive)
- AI relies on memory (unreliable, vendor-specific)
- No runtime checks (only commit-time validation)
- AI doesn't always know what exists in system

**Research Tasks:**
- [ ] Explore Git MCP capabilities:
  - Can it query "does file X exist?"
  - Can it search commit history for patterns?
  - Can it validate before changes are made?
- [ ] Explore Filesystem MCP:
  - Can it search for existing implementations?
  - Can it find similar code/docs?
  - Can it prevent duplication?
- [ ] Design: Pre-work validation system
  - AI checks registry before creating
  - AI searches for existing solutions
  - AI validates approach against established patterns
- [ ] Design: Runtime guidance system
  - AI loads relevant docs automatically
  - AI checks constraints before proceeding
  - AI suggests existing solutions before creating new
- [ ] Implement: Documentation-driven development
  - Live docs that AI references
  - Docs evolve with system
  - Single source of truth

**Potential Approaches:**
1. **MCP-based validation:**
   - Git MCP: Check history for patterns
   - Filesystem MCP: Search for existing solutions
   - Custom MCP: Query documentation registry

2. **Documentation-first workflow:**
   - AI reads master index before working
   - AI updates index when creating new docs
   - AI flags potential duplicates

3. **Proactive guidance:**
   - AI loads relevant context automatically (via MCP)
   - AI validates against established patterns
   - AI suggests existing solutions first

4. **Reduced memory reliance:**
   - Don't rely on AI remembering things
   - Everything in live, searchable documentation
   - AI queries docs, doesn't recall from memory

---

## 🎯 Integration: How These Connect

**These research areas are interconnected:**

### Token Optimization → Model Selection
- Understanding token costs helps choose right model
- Cheaper models for simple tasks (if token cost is low)
- Expensive models only when needed

### Documentation Architecture → Runtime Guidance
- Clear doc structure makes AI guidance possible
- Master registry enables "check before create"
- Proper classification enables automatic loading

### MCP Integration → All Areas
- Git MCP: Validates against history (runtime guidance)
- Filesystem MCP: Searches existing solutions (doc architecture)
- Custom MCP: Could optimize token usage (query vs load)

### Intelligence System Design
All of this feeds into the Intelligence System:
- **Tier 1 (Fast):** Git hooks + MCP validation
- **Tier 2 (Standard):** Documentation checks + pattern validation
- **Tier 3 (Deep):** AI analysis with full context + optimal model selection

---

## 📋 Research Methodology

**For Each Topic:**

1. **Understand Current State**
   - What do we do now?
   - What works? What doesn't?
   - What are the pain points?

2. **Research Best Practices**
   - What do others do?
   - What does Anthropic recommend?
   - What does research say?

3. **Experiment & Measure**
   - Test different approaches
   - Measure actual costs/benefits
   - Collect empirical data

4. **Design Solution**
   - Based on data, not assumptions
   - Practical, implementable
   - Fits Apex philosophy (CREATE → TEST → REFINE)

5. **Document & Implement**
   - Document findings
   - Update Intelligence System design
   - Implement incrementally

---

## 🎯 Success Criteria

**We'll know we've succeeded when:**

### Token Optimization
- ✅ We have clear cost data for different approaches
- ✅ We have decision matrix for image vs text
- ✅ We optimize based on intent, not guesswork

### Model Selection
- ✅ We know which model for which task
- ✅ We can automatically select appropriate model
- ✅ We optimize cost without sacrificing quality

### Documentation Architecture
- ✅ AI checks existing docs before creating new
- ✅ Documentation doesn't fragment
- ✅ Clear classification system in place
- ✅ Master registry prevents duplication

### Runtime Guidance
- ✅ AI validates before working (not just at commit)
- ✅ AI references live docs, not memory
- ✅ MCP provides proactive guidance
- ✅ System self-validates and self-improves

---

## 📊 Priority Order

**Suggested Research Order:**

1. **Documentation Architecture** (Foundation)
   - Audit what we have
   - Create classification system
   - Build master registry
   - **Why first:** Enables everything else

2. **Runtime Guidance with MCP** (Infrastructure)
   - Set up Git MCP
   - Test capabilities
   - Design validation system
   - **Why second:** Provides tools for other research

3. **Token Optimization** (Efficiency)
   - Measure costs
   - Test approaches
   - Create decision matrix
   - **Why third:** Need MCP to test effectively

4. **Model Selection** (Optimization)
   - Map tasks to models
   - Test and compare
   - Design selection system
   - **Why fourth:** Builds on token understanding

---

## 🚀 Next Steps

**First VS Code/Claude Session:**

1. **Review this document together**
   - Clarify any questions
   - Prioritize research areas
   - Decide where to start

2. **Begin with Documentation Architecture**
   - Audit current documentation
   - Create classification system
   - Design master registry

3. **Set up Git MCP**
   - Add to Continue config
   - Test capabilities
   - Explore possibilities

4. **Plan research experiments**
   - Design token cost tests
   - Plan model comparison tests
   - Create measurement framework

---

## 📝 Notes

**Key Insights:**
- These aren't separate problems - they're interconnected
- Documentation architecture is the foundation
- MCP is the enabling technology
- Token optimization and model selection are optimization layers
- All feed into Intelligence System design

**Philosophy:**
- Measure, don't assume
- Test, don't guess
- Document findings
- Implement incrementally
- CREATE → TEST → REFINE

**Goal:**
Build an Intelligence System that:
- Guides AI behavior at runtime
- Optimizes costs automatically
- Prevents duplication and fragmentation
- Evolves documentation naturally
- Reduces reliance on AI memory
- Uses the right tool for the right job

---

## 🚨 Critical Principles & Constraints

### Principle 1: Research Before Implementation (ENFORCED)
**Rule:** Never build something without first researching if it exists and is better.

**Why This Matters:**
- Avoid reinventing the wheel
- Learn from existing solutions
- Save time and effort
- Build on proven approaches

**How to Enforce:**
- [ ] Add pre-commit check: "Does this duplicate existing functionality?"
- [ ] Create research checklist for new features
- [ ] Document: "What did we research? What did we find? Why our approach?"
- [ ] Git MCP: Search history for similar implementations
- [ ] Require research documentation before implementation

**Questions:**
- How do we force AI to research first?
- What guardrails prevent AI from skipping research?
- How do we validate research was done?

---

### Principle 2: Minimal Context, Maximum Reference (ENFORCED)
**Rule:** Give AI only what it needs for current task, but make it aware more exists.

**Why This Matters:**
- Reduces token costs
- Focuses AI on task at hand
- Prevents information overload
- But AI must know where to find more

**Current Approach:**
- Git commits provide "what we've been doing" context
- Session management loads 4-6 key files
- AI can request more context if needed

**Problems:**
- AI doesn't always know what exists
- AI infers instead of asking
- AI creates new instead of using existing
- No enforcement mechanism

**How to Enforce:**
- [ ] Master documentation index (AI checks first)
- [ ] MCP-based "does this exist?" queries
- [ ] Pre-work validation: "Have you checked for existing solutions?"
- [ ] Context loading protocol: "Load only what's needed, reference the rest"
- [ ] Git MCP: "Search before create"

**Questions:**
- How do we force AI to check before creating?
- What can we actually enforce vs just suggest?
- How do we make AI aware of what exists without loading everything?

---

### Principle 3: Guardrails vs Suggestions (CRITICAL QUESTION)
**Question:** What can we actually FORCE on AI vs what can AI work around?

**Current Understanding:**
- ✅ **Can Enforce:** Git pre-commit hooks (blocks commit if fails)
- ❌ **Cannot Enforce:** AI behavior during work (before commit)
- ❓ **Unclear:** What else can be enforced?

**Limitations:**
- AI can ignore instructions in prompts
- AI can create files that bypass checks
- AI can work around suggestions
- Only git hooks are truly "hard" enforcement

**Research Needed:**
- What can MCP enforce at runtime?
- Can we block AI actions before they happen?
- What are "hard" vs "soft" guardrails?
- How do other systems enforce AI behavior?

**Potential Approaches:**
1. **Git hooks** - Hard enforcement at commit time
2. **MCP validation** - Runtime checks (but can AI bypass?)
3. **Prompt engineering** - Soft guidance (easily ignored)
4. **Tool restrictions** - Limit what AI can access
5. **Required workflows** - Force AI through specific steps

**Questions to Answer:**
- Can we force AI to run checks before working?
- Can we block AI from creating files without checking registry?
- Can we require AI to load specific docs before proceeding?
- What's the difference between "should" and "must" for AI?

---

### Principle 4: Model Switching & Session Management
**Question:** Is it normal to switch models during a session? How does this work?

**Current Understanding:**
- Different models for different tasks makes sense (cost optimization)
- But how does new model know what we were doing?
- Does each model start fresh?

**Concerns:**
- Context loss when switching models
- Having to re-explain everything
- Workflow disruption
- Managing multiple chats/windows

**Questions to Answer:**
- [ ] How does model switching work in Continue?
- [ ] Does new model see previous conversation?
- [ ] Should we use different windows/chats for different tasks?
- [ ] How to manage workflow with multiple models?
- [ ] What's the best practice for model switching?

**Potential Approaches:**
1. **Single model per session** - Simpler, but not cost-optimized
2. **Switch models mid-session** - Cost-optimized, but context issues?
3. **Multiple chats for different tasks** - Organized, but fragmented?
4. **Context handoff protocol** - Document state before switching?

---

### Principle 5: Context Layering (Apex + Project)
**Understanding:** Working on a project needs Apex context FIRST, then project context.

**Context Hierarchy:**
```
Level 1: Apex System Context (foundation)
  - What is Apex?
  - How does it work?
  - What are the principles?
  - What's the file structure?

Level 2: Project Context (specific)
  - What is this project?
  - What are we building?
  - What's the current state?
  - What are we doing now?
```

**Current Issues:**
- AI doesn't always load Apex context first
- AI jumps straight to project work
- Missing foundation leads to mistakes
- No enforced loading order

**How to Enforce:**
- [ ] Session start protocol: Load Apex context first
- [ ] Project-specific sessions must reference Apex
- [ ] Context loading checklist
- [ ] Validation: "Do you understand Apex before working on project?"

**Questions:**
- How much Apex context is needed for project work?
- Can we automate context layering?
- How to prevent AI from skipping foundation?

---

### Principle 6: Single Evolving Documents vs Fragmentation
**Problem:** AI creates new variations instead of updating existing documents.

**Current Issues:**
- Multiple documents covering same topic
- Fragmentation across files
- AI doesn't check what exists
- Duplication and inconsistency

**Example:**
- This research document is new
- But we've discussed these topics before
- Existing docs might have partial answers
- AI created new instead of consolidating

**Why This Happens:**
- AI doesn't know what exists
- Easier to create new than find and update existing
- No enforcement to check first
- No master index to search

**How to Fix:**
- [ ] Master documentation index/registry
- [ ] Pre-creation check: "Does doc about X exist?"
- [ ] Consolidation protocol: "Update existing, don't create new"
- [ ] Git MCP: Search for existing docs on topic
- [ ] Naming convention: Clear topic identification

**Questions:**
- How do we force AI to search before creating?
- How do we make existing docs discoverable?
- When is new doc justified vs updating existing?
- How do we consolidate fragmented docs?

---

### Principle 7: Indexed Knowledge Base (Claude Skills Equivalent)
**Goal:** Zero-knowledge AI can understand Apex with minimal, targeted context.

**Inspired By:** Anthropic's Claude Skills
- Bundle files and information for specific tasks
- Provide exactly what's needed, nothing more
- Clear entry points for different task types

**What We Need:**
1. **Master Index**
   - All documentation catalogued
   - Clear topics and purposes
   - Entry points for different tasks

2. **Task-Specific Bundles** (like Claude Skills)
   - "Working on Bronwyn Dashboard" → Load these 5 files
   - "System File Audit" → Load these 3 files
   - "Intelligence System Design" → Load these 7 files

3. **Minimal Entry Points**
   - "Understanding Apex" → Start here (1-2 files)
   - "Working on Projects" → Apex context + project context
   - "Session Management" → Session protocol + relevant files

4. **Context Loading Protocol**
   - What to load when
   - In what order
   - How much is enough
   - When to load more

**Benefits:**
- Efficient token usage
- Focused AI attention
- Consistent onboarding
- Scalable to multiple projects

**Implementation Questions:**
- [ ] How to structure the master index?
- [ ] How to define task bundles?
- [ ] How to automate context loading?
- [ ] How to validate AI loaded correct context?
- [ ] How to evolve bundles as system grows?

---

## 🎯 Meta-Problem: This Document Itself

**Observation:** This document covers multiple concerns together.

**Why?**
- Provides big picture view (for you)
- Provides comprehensive context (for future AI)
- Shows how topics interconnect

**But Also:**
- Might be too broad
- Might need to be split later
- Might duplicate existing docs

**Questions:**
- Is this the right structure?
- Should this be multiple documents?
- Does this duplicate existing planning docs?
- How do we prevent this from fragmenting?

**Potential Solution:**
- Keep as comprehensive research agenda (big picture)
- Create specific research documents for each area (deep dives)
- Link between them
- Master index tracks all research docs

---

## 🚨 Critical Questions for First Session

**These MUST be answered before building Intelligence System:**

### 1. Enforcement Mechanisms
- What can we actually enforce on AI?
- What are "hard" vs "soft" guardrails?
- How do we prevent AI from working around rules?
- What role can MCP play in enforcement?

### 2. Documentation Discovery
- How do we make AI aware of what exists?
- How do we force AI to check before creating?
- What's the master index structure?
- How do we prevent fragmentation?

### 3. Context Management
- How much context is too much?
- How do we layer context (Apex + Project)?
- When to switch models?
- How to manage multiple chats/sessions?

### 4. Research Protocol
- How do we enforce "research before implementation"?
- What does research documentation look like?
- How do we validate research was done?
- When is it okay to skip research?

### 5. Task Bundles (Claude Skills)
- How do we structure task-specific context bundles?
- How do we automate context loading?
- How do we evolve bundles over time?
- How do we validate correct context loaded?

### 6. Chat History Management
- Where are Continue chats stored?
- How do we make them searchable for AI?
- How do we avoid Windsurf's data hostage situation?
- How do we extract insights from past conversations?
- See: `CHAT_STORAGE_AND_MANAGEMENT.md` for full details

---

**This is the research agenda that will shape Apex Next's Intelligence System!** 🚀

**Updated:** 23 October 2025 06:26 - Added chat storage management research area
