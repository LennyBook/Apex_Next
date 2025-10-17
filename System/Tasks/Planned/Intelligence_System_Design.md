---
doc_type: task
status: planned
topics: [intelligence, validation, metrics, self-improvement]
---

# Intelligence System Design

**Created:** 17/10/2025 07:30  
**Status:** Designed, not implemented  
**Priority:** High (after dashboard setup)

---

## Core Concept

**Problem:** AI forgets rules, loses context, makes same mistakes  
**Solution:** Scripts enforce rules automatically, system validates itself  
**Key Insight:** Prevention > Cure, Automated > Manual

---

## Architecture

```
System/Intelligence/
├── validators/              # Enforce rules
│   ├── tier1_fast.py       # < 5 sec, blocks commit
│   ├── tier2_standard.py   # < 30 sec, logs issues
│   └── tier3_deep.py       # Minutes, comprehensive
│
├── collectors/              # Gather data
│   ├── consulting_collector.py  # Client metrics
│   ├── script_tracker.py        # Execution tracking
│   └── usage_observer.py        # File usage patterns
│
├── analyzers/               # Process data
│   ├── error_analyzer.py   # Script health
│   ├── health_analyzer.py  # System health
│   └── pattern_analyzer.py # Detect patterns
│
├── healers/                 # Auto-fix
│   ├── link_healer.py      # Fix broken links
│   └── format_healer.py    # Fix formatting
│
├── reporters/               # Generate insights
│   ├── dashboard_reporter.py    # For Obsidian
│   ├── ai_reporter.py           # For AI review
│   └── recommendation_reporter.py
│
├── bootstrap/               # Self-documentation
│   ├── implementation_tracker.py
│   └── implementation_log.jsonl
│
├── data/
│   ├── metrics/             # JSON for dashboards
│   ├── observations/        # Raw data
│   └── reports/             # Generated reports
│
└── config/
    ├── apex_rules.yaml      # Core rules
    ├── consulting_rules.yaml # Project-specific
    └── thresholds.yaml      # When to alert
```

---

## Implementation Phases

### Phase 1: Foundation (NEXT)
**Goal:** Basic validation and metrics

**Tasks:**
1. Create folder structure
2. Implement consulting_collector.py
   - Parse client task files
   - Calculate lifetime earnings
   - Generate metrics.json
3. Create first Obsidian dashboard
   - Client lifetime value
   - Yearly breakdown
   - Current month stats
4. Test with real data (Bronwyn's file)

**Success:** Dashboard shows live consulting metrics

### Phase 2: Tracking
**Goal:** Monitor script execution and health

**Tasks:**
1. Create script_tracker.py
   - Decorator for tracking
   - Log executions to JSONL
2. Integrate with existing scripts
   - generate_invoice.py
   - move_tasks.py
3. Create error_analyzer.py
   - Detect high error rates
   - Generate reports for AI
4. Script health dashboard

**Success:** Know which scripts are problematic

### Phase 3: Self-Documentation
**Goal:** System documents its own creation

**Tasks:**
1. Create implementation_tracker.py
   - Track components built
   - Track tests run
   - Track integrations
2. Bootstrap dashboard
3. Integration with session management

**Success:** System knows what's built and what's next

---

## Key Features

### Tiered Validation

**Tier 1: Fast (< 5 sec)**
- Blocks commit if fails
- Critical errors only
- YAML frontmatter
- Script permissions
- Basic structure

**Tier 2: Standard (< 30 sec)**
- Allows commit, logs issues
- Broken links
- Duplicate files
- Empty files
- Naming conventions

**Tier 3: Deep (minutes)**
- Runs async or on demand
- Full relationship graph
- Content analysis
- Historical trends
- Pattern detection

### Data Collection

**Automatic:**
- Git history (file changes)
- Script executions (success/failure/duration)
- Commit patterns
- Link integrity
- Structure violations

**Manual:**
- Deep analysis
- Content quality
- Relationship mapping

### Metrics Examples

**Consulting:**
- Lifetime earnings per client
- Revenue by year/month
- Unbilled hours/amount
- Session frequency
- Client activity

**System Health:**
- File count by category
- Health score (0-100)
- Technical debt items
- Broken links count
- Error rate trends

**Script Health:**
- Execution count
- Error rate
- Average duration
- Recent failures
- Status (healthy/monitor/needs attention)

---

## Obsidian Integration

**Dashboards display:**
- Live metrics (from JSON)
- Historical trends
- Health indicators
- Action items
- Quick links to reports

**Dataview queries:**
```dataviewjs
const metrics = await dv.io.load("System/Intelligence/data/metrics/consulting_metrics.json")
// Display tables, charts, summaries
```

---

## Self-Healing Loop

```
1. OBSERVE → Collect data
2. ANALYZE → Detect issues
3. DECIDE → Simple or complex?
4a. HEAL → Auto-fix simple issues
4b. REPORT → Flag complex issues for AI
5. VERIFY → Did fix work?
6. LEARN → Update rules
```

---

## Success Criteria

**System is successful when:**
- ✅ Validates itself on every commit
- ✅ Catches mistakes before they're permanent
- ✅ Generates useful metrics
- ✅ Auto-fixes simple issues
- ✅ Flags complex issues with clear guidance
- ✅ Documents its own evolution
- ✅ Adapts to new requirements
- ✅ Preserves stability

---

## Related Discussions

- Session 16-17 Oct 2025 (this conversation)
- Pre-commit hook expansion (11 checks)
- validate_apex.py creation
- Tiered validation design
- Metrics and dashboard design
- Self-documenting system concept

---

## Next Steps

1. Create System/Intelligence/ structure
2. Build consulting_collector.py
3. Test with Bronwyn's data
4. Create first dashboard
5. Iterate and expand
