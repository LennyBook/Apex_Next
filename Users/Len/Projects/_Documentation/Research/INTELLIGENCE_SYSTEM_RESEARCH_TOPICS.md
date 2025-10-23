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

**This is the research agenda that will shape Apex Next's Intelligence System!** 🚀
