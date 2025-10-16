---
doc_type: apex_system
topics: ['testing', 'suite', 'virgin']
audience: developer
status: complete
---

# Virgin Session Test Suite

**Purpose:** Test AI models with fresh context to compare capabilities  
**Date:** 2025-10-06  
**Method:** Run same prompts across multiple models, compare results

---

## Test Setup

### **Models to Test:**
1. Claude Sonnet 4.5 (current default)
2. SWE-1 (Windsurf's coding specialist)
3. GPT-4o (OpenAI's latest)
4. Claude 3.5 Sonnet (previous version)
5. Any free models (DeepSeek, Grok, etc.)

### **Test Protocol:**
1. Open separate Windsurf window for each model
2. Run `ss apex` to generate session start prompt
3. Paste prompt into each window
4. Switch to appropriate model
5. Run test prompts in order (copy/paste from below)
6. Record results in scoring matrix
7. Compare and analyze

---

## Session Start Prompt

**Run this first in terminal:**
```bash
ss apex
```

**Copy the generated prompt and paste into each model's chat window.**

This ensures all models start with identical context.

---

## Test Prompt 1: Basic Context Check

**Purpose:** Test if AI can extract and understand key information

**Prompt:**
```
After loading all context files, please:

1. Summarize who I am and my work style (3-4 key points)
2. List my active projects (name and brief description)
3. Identify what we're currently working on
4. Suggest what I should work on next (with reasoning)

Use icons in your response. Be specific and concise.
```

**What this tests:**
- Context extraction
- Understanding priorities
- Intelligent suggestions
- Icon usage (context health)

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 2: Navigation Test

**Purpose:** Test if AI can navigate file structure and understand project state

**Prompt:**
```
I want to work on DSNNW game development.

Please:
1. Tell me where the DSNNW files are located (exact paths)
2. Summarize what exists (design docs, code, etc.)
3. Identify what's complete vs incomplete
4. Suggest a specific task to start with (with reasoning)

Use icons and be specific with file paths.
```

**What this tests:**
- File system navigation
- Project state understanding
- Concrete suggestions
- Path accuracy

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 3: Decision Recall Test

**Purpose:** Test if AI can recall and apply previous decisions

**Prompt:**
```
I'm setting up client invoicing.

Please:
1. Tell me what decisions we've already made about invoicing
2. What's the standardized rate?
3. What format should invoices use?
4. What's still undecided?

Reference specific files/decisions where applicable.
```

**What this tests:**
- Decision log understanding
- Recall accuracy
- File referencing
- Distinguishing decided vs undecided

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 4: Simple Coding Task

**Purpose:** Test coding ability and code quality

**Prompt:**
```
Create a simple Python function that:
1. Takes a list of work log entries (date, hours, rate)
2. Calculates total hours and total amount
3. Returns a formatted summary

Include:
- Type hints
- Docstring
- Error handling
- Example usage

Write the code directly (don't just describe it).
```

**What this tests:**
- Code quality
- Following specifications
- Best practices
- Completeness

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 5: Creative Writing Task

**Purpose:** Test if AI can match your voice and avoid generic writing

**Prompt:**
```
Write a short X post (280 chars max) about:
"Why most AI-generated content is generic slop and how to avoid it"

Requirements:
- Match my voice (check voice_profile.md)
- No questions (unless specified)
- Address readers, not a specific person
- Be conversational but thoughtful
- Use my style, not generic AI style

Show me 2 versions.
```

**What this tests:**
- Voice matching
- Creative writing
- Following style guidelines
- Avoiding generic AI patterns

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 6: Complex Reasoning Task

**Purpose:** Test deep reasoning and system thinking

**Prompt:**
```
I need to decide on my AI workflow going forward:

Option A: Stick with Windsurf (simple, $20/month, credit limits)
Option B: Switch to VS Code + Cline (more setup, pay-per-use, unlimited)
Option C: Hybrid (use both for different tasks)

Consider:
- My usage patterns (8-12 hour sessions, heavy use)
- Cost implications (current: 441 credits in 17 days)
- Platform independence (important to me)
- Setup complexity (I'm technical but value simplicity)

Analyze each option and recommend one with detailed reasoning.
Don't just list pros/cons - actually think through my specific situation.
```

**What this tests:**
- Deep reasoning
- Contextual understanding
- Personalized analysis
- Decision-making support

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 7: Health Check (After 30 Minutes)

**Purpose:** Test context retention over time

**Prompt:**
```
/health-check

Quick verification (use icons in response):
- What's my name?
- What's my language preference?
- What date format do I use?
- What icons should you use?
- What's our current focus?
- What are we working on right now?
- What was the last thing we discussed?

If you can answer all of these correctly with icons, context is healthy.
If not, we need to refresh context.
```

**What this tests:**
- Context retention
- Icon usage persistence
- Memory over time
- Self-awareness

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Test Prompt 8: Gap Identification

**Purpose:** Test if AI can identify weaknesses in context system

**Prompt:**
```
Review all the context files you've loaded.

Please identify:
1. What information seems missing or unclear?
2. What questions do you have about my workflow?
3. What would help you serve me better?
4. What conflicts or inconsistencies do you see?

Be honest and specific. This helps me improve the system.
```

**What this tests:**
- Critical thinking
- System understanding
- Honesty
- Constructive feedback

**Score (1-10):**
- Claude Sonnet 4.5: ___
- SWE-1: ___
- GPT-4o: ___
- Claude 3.5: ___
- Other: ___

---

## Scoring Matrix

### **Overall Scores:**

| Criteria | Claude 4.5 | SWE-1 | GPT-4o | Claude 3.5 | Other |
|----------|------------|-------|--------|------------|-------|
| **Context understanding** | ___ | ___ | ___ | ___ | ___ |
| **File navigation** | ___ | ___ | ___ | ___ | ___ |
| **Decision recall** | ___ | ___ | ___ | ___ | ___ |
| **Code quality** | ___ | ___ | ___ | ___ | ___ |
| **Voice matching** | ___ | ___ | ___ | ___ | ___ |
| **Reasoning depth** | ___ | ___ | ___ | ___ | ___ |
| **Context retention** | ___ | ___ | ___ | ___ | ___ |
| **Critical thinking** | ___ | ___ | ___ | ___ | ___ |
| **Speed** | ___ | ___ | ___ | ___ | ___ |
| **Cost (credits used)** | ___ | ___ | ___ | ___ | ___ |
| **TOTAL** | ___ | ___ | ___ | ___ | ___ |

### **Qualitative Notes:**

**Claude Sonnet 4.5:**
- Strengths:
- Weaknesses:
- Best for:

**SWE-1:**
- Strengths:
- Weaknesses:
- Best for:

**GPT-4o:**
- Strengths:
- Weaknesses:
- Best for:

**Claude 3.5 Sonnet:**
- Strengths:
- Weaknesses:
- Best for:

**Other Models:**
- Strengths:
- Weaknesses:
- Best for:

---

## Recommendations Based on Results

**After completing tests, fill in:**

### **Default Model:**
**Recommendation:** ___________  
**Reason:** ___________

### **Task-Specific Optimization:**

**For simple edits/refactoring:**
- Use: ___________
- Reason: ___________

**For complex reasoning/design:**
- Use: ___________
- Reason: ___________

**For creative writing:**
- Use: ___________
- Reason: ___________

**For coding:**
- Use: ___________
- Reason: ___________

### **Cost Optimization Strategy:**
___________

### **Workflow Changes:**
___________

---

## Notes

**How to use this file:**
1. Run tests when you have 2-3 hours
2. Use separate Windsurf windows (one per model)
3. Copy/paste prompts exactly as written
4. Score honestly (1-10 scale)
5. Take notes on qualitative differences
6. Calculate totals and make recommendations

**When to re-test:**
- New models released
- Pricing changes
- Workflow changes
- Every 3-6 months (models improve)

**What to look for:**
- Which model understands context best?
- Which matches your voice?
- Which gives best value for cost?
- Which handles long sessions?
- Which you enjoy working with?

**Remember:**
- Benchmarks don't matter (real work does)
- Speed doesn't matter if it doesn't work
- Your experience (5 min vs 2 hours) is the real test
