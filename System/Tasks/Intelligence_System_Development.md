---
doc_type: task
status: planned
topics: [intelligence-system, context-management, multi-llm, platform-agnostic]
priority: high
created: 2025-10-19
related: [Multi_User_Multi_Platform_Strategy.md]
---

# Intelligence System Development

**Created:** 2025-10-19  
**Priority:** High  
**Status:** Planning  
**Related:** Multi_User_Multi_Platform_Strategy.md

---

## Vision

Build a **platform-agnostic, LLM-agnostic context management system** that makes project intelligence transportable, modular, and shareable.

**Inspired by:** Anthropic's Claude Skills (but vendor-agnostic)

---

## Core Concept

### Context Bundles

**What:**
- `.zip` files containing project context
- Markdown-based (human-readable)
- Includes prompts, examples, documentation
- Auto-extractable and loadable

**Why:**
- Works with ANY LLM (Claude, GPT, Gemini, local models)
- Works with ANY IDE (Cursor, VS Code, etc.)
- Transportable (copy .zip → instant context)
- Version controlled (Git-friendly)
- Shareable (send to colleagues)

---

## Current System (Button-Based)

### What We Have Now

**Workflow:**
1. Click button in Obsidian
2. Script runs
3. Generates prompt from context files
4. Copies to clipboard
5. Paste into AI chat
6. AI loads context

**Example Buttons:**
- "Start Apex Dev Session" → Loads development context
- "Start Writing Session" → Loads writing context
- "Start Consulting Session" → Loads client context

**Files:**
- `System/Context/Apex_Overview.md`
- `System/Context/AI_Instructions.md`
- `System/Context/Session_Protocol.md`
- `System/Prompts/technical_mode.txt`

---

## Proposed Enhancement

### Context Bundle Format

```
apex_dev_session.apex
├── manifest.json           ← Bundle metadata
├── context/
│   ├── overview.md        ← What this project is
│   ├── architecture.md    ← System design
│   ├── conventions.md     ← Coding standards
│   └── history.md         ← Recent changes
├── prompts/
│   ├── start_session.md   ← Initial prompt
│   ├── debug.md           ← Debugging prompts
│   └── refactor.md        ← Refactoring prompts
├── examples/
│   ├── good_code.py       ← Examples to follow
│   └── patterns.md        ← Design patterns
└── intelligence.json       ← AI configuration
```

### manifest.json

```json
{
  "name": "Apex Development Session",
  "version": "1.0.0",
  "type": "development",
  "llm_compatibility": ["claude", "gpt", "gemini", "local"],
  "token_estimate": 15000,
  "auto_load": [
    "context/overview.md",
    "context/architecture.md"
  ],
  "on_demand": [
    "examples/good_code.py",
    "prompts/debug.md"
  ],
  "tools": ["bash", "python", "git"],
  "ide": ["cursor", "vscode", "any"]
}
```

---

## Implementation Tasks

### Phase 1: Bundle Creation Tool

**Task:** Create script to generate context bundles

**Script:** `System/Scripts/create_context_bundle.sh`

**Usage:**
```bash
./create_context_bundle.sh apex_dev
```

**Output:**
```
System/Context/Bundles/apex_dev_session.apex
```

**Features:**
- Scans context files
- Estimates token count
- Compresses to .zip
- Generates manifest
- Validates structure

---

### Phase 2: Bundle Loader

**Task:** Create script to extract and load bundles

**Script:** `System/Scripts/load_context_bundle.sh`

**Usage:**
```bash
./load_context_bundle.sh apex_dev_session.apex
```

**Output:**
- Extracts bundle
- Reads manifest
- Generates comprehensive prompt
- Copies to clipboard
- Shows token estimate

---

### Phase 3: Prompt Generator

**Task:** Smart prompt generation from bundle

**Features:**
- Reads manifest
- Loads auto_load files
- Formats for specific LLM (if specified)
- Respects token limits
- Prioritizes important context

**Example Output:**
```markdown
# Apex Development Session

## System Overview
[Content from overview.md]

## Architecture
[Content from architecture.md]

## Current Task
[User-specified or inferred]

## Available Tools
- Bash scripts
- Python
- Git

## Instructions
[Content from start_session.md]
```

---

### Phase 4: Multi-LLM Support

**Task:** Adapt prompts for different LLMs

**LLM-Specific Formatting:**
- **Claude:** XML tags, thinking blocks
- **GPT:** JSON mode, function calling
- **Gemini:** Multimodal, code execution
- **Local:** Simpler prompts, smaller context

**Script:** `System/Scripts/format_for_llm.sh`

**Usage:**
```bash
./format_for_llm.sh apex_dev_session.apex --llm claude
./format_for_llm.sh apex_dev_session.apex --llm gpt4
```

---

### Phase 5: Obsidian Integration

**Task:** Add bundle management to Obsidian

**Features:**
- View available bundles
- Create new bundle
- Edit bundle contents
- Load bundle (button click)
- Share bundle (export)

**UI:**
```markdown
## Context Bundles

- 📦 apex_dev_session.apex (15k tokens)
  - [Load] [Edit] [Export] [Delete]
  
- 📦 writing_session.apex (8k tokens)
  - [Load] [Edit] [Export] [Delete]
  
- 📦 consulting_session.apex (12k tokens)
  - [Load] [Edit] [Export] [Delete]

[+ Create New Bundle]
```

---

### Phase 6: Auto-Loading Intelligence

**Task:** Detect project type and auto-suggest bundles

**How:**
- Scan current file/folder
- Detect project type (code, writing, consulting)
- Suggest relevant bundle
- One-click load

**Example:**
```
You opened: Bronwyn_Fitzpatrick.md

Detected: Consulting project
Suggested bundle: consulting_session.apex

[Load Bundle] [Dismiss]
```

---

### Phase 7: Collaborative Bundles

**Task:** Share bundles with team

**Features:**
- Export bundle to .apex file
- Send to colleague
- They import and use
- Same context, different machine

**Use Cases:**
- Onboarding new team member
- Sharing project knowledge
- Standardizing workflows
- Teaching best practices

---

## Technical Specifications

### Bundle Format (.apex)

**File Type:** ZIP archive with .apex extension

**Structure:**
```
bundle_name.apex (ZIP)
├── manifest.json
├── context/
├── prompts/
├── examples/
└── assets/ (optional)
```

**Compression:** Standard ZIP (cross-platform)

**Validation:** JSON schema for manifest

---

### Token Management

**Problem:** LLMs have token limits

**Solution:**
- Estimate tokens per file
- Prioritize by manifest
- Warn if exceeds limit
- Offer "lite" version

**Example:**
```
Bundle: apex_dev_session.apex
Total tokens: 15,234

Your LLM limit: 200,000 ✅
Remaining: 184,766

[Load Full Bundle] [Load Lite Version]
```

---

### Version Control

**Bundles in Git:**
- Store as .apex files (compressed)
- Or store unpacked (human-readable)
- Track changes to context
- Roll back if needed

**Recommendation:**
- Store unpacked in `System/Context/Bundles/`
- Generate .apex on demand
- Git tracks source files, not .zip

---

## Integration with Existing System

### Current Context Files

**Migrate to Bundle Format:**

**Before:**
```
System/Context/
├── Apex_Overview.md
├── AI_Instructions.md
└── Session_Protocol.md
```

**After:**
```
System/Context/Bundles/
├── apex_dev/
│   ├── manifest.json
│   ├── context/
│   │   ├── overview.md (was Apex_Overview.md)
│   │   └── instructions.md (was AI_Instructions.md)
│   └── prompts/
│       └── start_session.md (was Session_Protocol.md)
└── apex_dev_session.apex (generated)
```

---

## Comparison: Claude Skills vs Apex Bundles

| Feature | Claude Skills | Apex Bundles |
|---------|---------------|--------------|
| **Platform** | Claude only | Any LLM |
| **IDE** | Claude interface | Any IDE |
| **Format** | Proprietary .zip | Open .apex (ZIP) |
| **Auto-load** | Yes | Manual (for now) |
| **Shareable** | Within Claude | Universal |
| **Version Control** | Unknown | Git-friendly |
| **Customizable** | Limited | Fully open |
| **Vendor Lock-in** | Yes | No |

**Advantage:** Apex is more flexible, portable, and future-proof

---

## Success Criteria

### Minimum Viable Product (MVP)

- [ ] Create bundle from context files
- [ ] Extract bundle and generate prompt
- [ ] Copy prompt to clipboard
- [ ] Works with Claude, GPT, Gemini
- [ ] Token estimation
- [ ] Basic documentation

### Full Feature Set

- [ ] Obsidian UI for bundle management
- [ ] Auto-detection of project type
- [ ] LLM-specific formatting
- [ ] Collaborative sharing
- [ ] Version control integration
- [ ] Template bundles for common tasks

---

## Timeline Estimate

**MVP:** 2-3 weeks
- Bundle creation script: 3 days
- Bundle loader script: 3 days
- Prompt generator: 4 days
- Testing: 3 days

**Full System:** 2-3 months
- Obsidian integration: 2 weeks
- Auto-detection: 1 week
- Multi-LLM support: 2 weeks
- Collaborative features: 2 weeks
- Documentation: 1 week
- Testing & refinement: 2 weeks

---

## Dependencies

**Required:**
- Bash scripting
- JSON parsing (jq)
- ZIP/unzip utilities
- Obsidian Shell Commands plugin

**Optional:**
- Python (for advanced features)
- Node.js (for Obsidian plugin)
- Git (for version control)

---

## Risks & Mitigation

### Risk 1: Token Limits

**Problem:** Bundles might exceed LLM limits

**Mitigation:**
- Token estimation in manifest
- Warn before loading
- Offer "lite" versions
- Prioritize essential context

### Risk 2: LLM Compatibility

**Problem:** Different LLMs need different formats

**Mitigation:**
- Test with multiple LLMs
- Create format adapters
- Document best practices
- Provide examples

### Risk 3: Complexity

**Problem:** System might become too complex

**Mitigation:**
- Start simple (MVP)
- Iterate based on usage
- Keep bundles human-readable
- Provide templates

---

## Future Enhancements

### AI-Powered Bundle Creation

**Idea:** AI analyzes project and creates bundle automatically

**How:**
- Scan project files
- Identify key concepts
- Extract important code
- Generate context summary
- Create bundle

### Dynamic Context Loading

**Idea:** Load context based on current task

**How:**
- Monitor what you're working on
- Suggest relevant context
- Load incrementally
- Update as you work

### Cross-Project Intelligence

**Idea:** Share learnings across projects

**How:**
- Extract patterns from one project
- Apply to another
- Build knowledge base
- Continuous improvement

---

## Related Tasks

- [ ] Multi-User Setup (Jana)
- [ ] Windows Platform Support
- [ ] Plugin Management System
- [ ] Documentation Overhaul

---

## Notes

**Key Insight:** This system is MORE powerful than Claude Skills because it's platform-agnostic!

**Philosophy:** Own your intelligence, don't rent it from a vendor.

**Vision:** Every project carries its own intelligence, usable anywhere, by anyone, with any tool.

---

## Next Actions

1. **Review this task** with Len
2. **Prioritize features** (MVP vs nice-to-have)
3. **Create prototype** bundle manually
4. **Test with multiple LLMs**
5. **Build automation** scripts
6. **Integrate with Obsidian**

---

**Status:** Ready for development when prioritized
