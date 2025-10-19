# Script vs AI: Architectural Decision Framework

**Purpose:** Guide decisions on when to use scripts vs AI in the Apex Intelligence System  
**Created:** 19/10/2025  
**Context:** Bronwyn workflow automation revealed the need for clear guidelines

---

## Core Principle

**Use the right tool for the right job:**
- Scripts for **repetitive, deterministic operations** (token-free)
- AI for **context-aware, adaptive decisions** (intelligent but costly)
- Hybrid for **common cases with edge cases** (best of both worlds)

---

## The Cost-Benefit Analysis

### Scripts Are Good For:

✅ **Repetitive, well-defined operations**
- Adding future sessions (same pattern every time)
- Calculating timezone conversions (pure math)
- Moving completed tasks (clear rules)
- Generating invoices (structured data)

✅ **When the rules are stable**
- Time format: HH:MM (won't change)
- Timezone calculations (standardized)
- Task completion markers (✅ YYYY-MM-DD)

✅ **High-frequency operations**
- Run 50+ times per year
- Token cost would be massive
- Script pays for itself quickly

**ROI Calculation:**
```
Script development: 2 days (16 hours)
Operations per year: 50
Token cost per operation: 1000 tokens
Annual token savings: 50,000 tokens
Break-even: Immediate (if used >10 times)
```

### AI Is Better For:

✅ **Context-aware decisions**
- "This session note seems incomplete, should I..."
- "You mentioned X in the last session, should I add it to tasks?"
- "This time looks unusual for you, is this correct?"

✅ **Ambiguous or evolving requirements**
- Understanding natural language input
- Adapting to changing workflow
- Handling edge cases not anticipated

✅ **One-off or rare operations**
- Reorganizing a dashboard (once per year)
- Migrating data formats (rarely)
- Complex analysis (occasional)

**ROI Calculation:**
```
Script development: 2 days (16 hours)
Operations per year: 3
Token cost per operation: 2000 tokens
Annual token cost: 6,000 tokens
Script ROI: Negative (better to use AI)
```

---

## The Three-Layer Architecture

### Layer 1: Scripts (Foundation)
**Purpose:** Fast, deterministic, token-free operations

**Examples:**
- Timezone calculations
- Session placeholder creation
- Task movement (completed → session)
- Data validation (format checking)
- File operations (backup, cleanup)

**Characteristics:**
- Zero token cost
- Instant execution
- No context needed
- Predictable behavior
- Easy to test

### Layer 2: AI (Intelligence)
**Purpose:** Context-aware, adaptive operations

**Examples:**
- "Does this session data make sense?"
- "Should I suggest changes based on patterns?"
- "This looks unusual, let me check with you"
- Natural language interpretation
- Complex decision-making

**Characteristics:**
- Token cost per operation
- Understands context
- Adapts to user intent
- Handles ambiguity
- Learns patterns

### Layer 3: AI + Scripts (Orchestration)
**Purpose:** AI decides WHAT, scripts do HOW

**Examples:**
- AI: "User wants to add sessions for April"
- Script: Calculates dates, timezones, creates placeholders
- AI: "Here's what I created, does this look right?"

**Characteristics:**
- Best of both worlds
- Efficient token usage
- Fast execution
- Intelligent decisions
- Scalable

---

## Decision Framework

### Use Scripts When:

1. ✅ Operation is **repetitive** (>10 times/year)
2. ✅ Rules are **clear and stable**
3. ✅ No **context** needed
4. ✅ **Speed** matters
5. ✅ Token cost would be **high**
6. ✅ Development time < 2 days

**Example:** Add Future Sessions
- Runs weekly (50+ times/year)
- Clear rules (3 Mondays, calculate timezone)
- No context needed
- Must be fast
- Would cost 50,000+ tokens/year
- Took 1 day to build
- **Decision: Script ✅**

### Use AI When:

1. ✅ Operation is **rare** (<5 times/year)
2. ✅ Requires **understanding context**
3. ✅ Rules are **ambiguous or evolving**
4. ✅ **Flexibility** more important than speed
5. ✅ Script would take **>2 days to build**
6. ✅ Natural language input

**Example:** Dashboard Reorganization
- Happens once per year
- Requires understanding content
- Rules change based on needs
- Flexibility critical
- Would take 3+ days to script
- Natural language instructions
- **Decision: AI ✅**

### Use Hybrid When:

1. ✅ **Common case** is simple (script)
2. ✅ **Edge cases** need intelligence (AI)
3. ✅ Want **best of both worlds**
4. ✅ 95% can be automated, 5% needs context

**Example:** Session Validation
- 95% of inputs are valid format (script checks)
- 5% are informal ("6am" → AI interprets)
- Script validates instantly (0 tokens)
- AI only called for edge cases (500 tokens)
- **Decision: Hybrid ✅**

---

## Validation Example: The Hybrid Approach

### Script Validation (Dumb but Fast)
```python
def validate_time_format(time_str):
    """Check format only - no intelligence"""
    if not re.match(r'^\d{2}:\d{2}$', time_str):
        return False, "Invalid format. Use HH:MM"
    
    hour, minute = map(int, time_str.split(':'))
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return False, "Invalid time values"
    
    return True, None
```
**Cost:** 0 tokens  
**Speed:** Instant  
**Limitation:** Can't understand intent

### AI Validation (Smart but Costly)
```python
def ai_interpret_time(time_str, context):
    """Understand intent and suggest fixes"""
    prompt = f"""
    User entered: "{time_str}"
    Context: {context}
    
    Interpret the user's intent and suggest correct format.
    """
    # AI call costs ~500 tokens
    return ai_response
```
**Cost:** ~500 tokens per check  
**Speed:** 2-3 seconds  
**Benefit:** Understands intent, suggests fixes

### Hybrid Validation (Best of Both)
```python
def validate_time_hybrid(time_str, context):
    """Fast script check, AI fallback for edge cases"""
    
    # Layer 1: Script validation (0 tokens, instant)
    is_valid, error = validate_time_format(time_str)
    if is_valid:
        return True, time_str
    
    # Layer 2: AI interpretation (500 tokens, 2-3 sec)
    # Only called for invalid input (~5% of cases)
    suggestion = ai_interpret_time(time_str, context)
    return False, suggestion
```
**Cost:** 0 tokens for 95% of cases, 500 tokens for 5%  
**Speed:** Instant for valid input, 2-3 sec for invalid  
**Benefit:** Fast + smart when needed

---

## Real-World Examples from Bronwyn Workflow

### Scripts Handle:
- ✅ **Add Future Sessions** - Runs weekly, clear rules, 0 tokens
- ✅ **Timezone Calculations** - Every session, pure math, 0 tokens
- ✅ **Move Completed Tasks** - Every session, clear pattern, 0 tokens
- ✅ **Basic Format Validation** - Every commit, simple checks, 0 tokens

### AI Handles:
- ✅ **"Does this session note make sense?"** - Context needed
- ✅ **"Should I add this to ongoing tasks?"** - Judgment call
- ✅ **"This time seems unusual, confirm?"** - Pattern recognition
- ✅ **Complex reorganization** - Rare, flexible requirements

### Hybrid Approach:
- ✅ **Sync to Calendar** - Script creates event, AI writes contextual notes
- ✅ **Invoice Generation** - Script calculates totals, AI writes description
- ✅ **Session Validation** - Script checks format, AI interprets intent

---

## Token Economics

### Annual Token Savings (Bronwyn Workflow)

**Without Scripts:**
```
Add Future Sessions: 50 ops × 1000 tokens = 50,000 tokens
Move Tasks: 50 ops × 800 tokens = 40,000 tokens
Timezone Calc: 150 ops × 200 tokens = 30,000 tokens
Format Validation: 200 ops × 500 tokens = 100,000 tokens
---
Total: 220,000 tokens/year
Cost: ~$2.20/year (at $0.01/1K tokens)
```

**With Scripts:**
```
Add Future Sessions: 0 tokens (script)
Move Tasks: 0 tokens (script)
Timezone Calc: 0 tokens (script)
Format Validation: 10 ops × 500 tokens = 5,000 tokens (AI fallback)
---
Total: 5,000 tokens/year
Cost: ~$0.05/year
Savings: $2.15/year (97.7% reduction)
```

**Development Cost:**
- Scripts: 2 days (16 hours)
- Break-even: Immediate (first year)
- ROI: Infinite (pays for itself forever)

---

## Guidelines for Future Development

### When Building New Features:

1. **Identify the operation type**
   - Repetitive or one-off?
   - Clear rules or ambiguous?
   - Context needed?

2. **Calculate frequency**
   - How many times per year?
   - Per month? Per week?

3. **Estimate token cost**
   - Tokens per operation
   - Annual token cost
   - Compare to development time

4. **Choose approach**
   - Script if high-frequency + clear rules
   - AI if low-frequency + context needed
   - Hybrid if common case + edge cases

5. **Document decision**
   - Why this approach?
   - What are the trade-offs?
   - When to revisit?

### Red Flags for Scripts:

⚠️ **Don't script if:**
- Operation happens <5 times/year
- Rules are constantly changing
- Requires deep context understanding
- Would take >2 days to build
- Natural language input expected

⚠️ **Consider AI instead**

### Red Flags for AI:

⚠️ **Don't use AI if:**
- Operation happens >50 times/year
- Rules are simple and stable
- No context needed
- Speed is critical
- Token cost would be high

⚠️ **Consider script instead**

---

## Future Intelligence System Integration

### Phase 1: Foundation (Current)
- Scripts handle deterministic operations
- AI handles complex decisions
- Clear separation of concerns

### Phase 2: Learning (Future)
- AI observes script patterns
- Identifies optimization opportunities
- Suggests new automations

### Phase 3: Adaptive (Future)
- AI learns user preferences
- Adjusts script behavior
- Proactive suggestions

### Phase 4: Autonomous (Future)
- AI orchestrates scripts
- Self-optimizing workflows
- Minimal user intervention

---

## Conclusion

**The key insight:** Don't try to script everything, and don't use AI for everything.

**Use scripts for:**
- Repetitive, deterministic operations
- High-frequency tasks
- Clear, stable rules

**Use AI for:**
- Context-aware decisions
- Rare, complex operations
- Ambiguous requirements

**Use hybrid for:**
- Common cases (script) + edge cases (AI)
- Best of both worlds

**This framework ensures:**
- ✅ Efficient token usage
- ✅ Fast execution
- ✅ Intelligent decisions
- ✅ Scalable architecture
- ✅ Maintainable codebase

---

## References

- Bronwyn Workflow Implementation (Oct 2025)
- Timezone Calculator (Universal DST handling)
- Session Validation (Hybrid approach)
- Token Economics Analysis

---

**Last Updated:** 19/10/2025  
**Next Review:** When building intelligence system core
