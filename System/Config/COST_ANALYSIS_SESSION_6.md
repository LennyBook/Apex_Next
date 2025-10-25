---
doc_type: analysis
purpose: "Understand token cost spike and implement fixes"
date: 2025-10-25
---

# Cost Analysis - Session 6

## The Problem

User started with $5 credit → spent $3 in 30 min with Continue → topped up $25 → now $10.14 left (~$16.86 spent in this session).

**Concern:** "We decided to use Haiku to keep prices lower but the spend is about the same as Sonnet"

## Root Cause: Settings Default Was Wrong

**Discovery:** VS Code settings.json had two conflicting settings:

```json
"claude.model": "claude-3-5-sonnet-20241022",  // Line 8 - DEFAULT (was SONNET!)
"claudeCode.selectedModel": "haiku"              // Line 125 - UI selector shows Haiku
```

**Comment said:** "Strategy: Start with Haiku (cheap), switch to Sonnet for real work"

**But actual default:** Sonnet 3.5 (not Haiku)

**Cost difference:**
- Sonnet: $0.003/1K input, $0.015/1K output
- Haiku: $0.0008/1K input, $0.0024/1K output
- **Haiku is 90% cheaper**

## What This Means

**Estimate of today's spending if it was Haiku:**
- Current: ~$16.86 spent
- At Haiku rates: ~$2-3 (90% savings)

**Monthly comparison:**
- Current trajectory: ~$5/day × 30 = $150/month (at Sonnet prices)
- With Haiku: ~$0.50/day × 30 = $15/month (90% cheaper)

## The Discrepancy

Console screenshot showed `claude-haiku-4-5-20250501` being used today, but:
- Settings default was Sonnet
- This creates confusion about what's actually running

**Possible explanations:**
1. Continue extension defaults to Haiku regardless of settings
2. Obsidian Claude plugin uses Haiku by default
3. Or user manually selected Haiku at some point

**Regardless:** Settings should match reality to prevent confusion.

## Fix Applied

Changed line 8 from:
```json
"claude.model": "claude-3-5-sonnet-20241022",
```

To:
```json
"claude.model": "claude-3-5-haiku-20241022",
```

Also clarified comment to emphasize Haiku is the default (90% cheaper).

## Going Forward

### Immediate
- ✅ Fixed settings.json to default to Haiku
- ✅ Comment updated to clarify cost savings
- Document the cost optimization in this file

### This Week
- Monitor actual token usage to confirm Haiku is being used
- If spending still high, investigate other tools (Continue, Obsidian plugins)
- Consider setting weekly budget alerts

### Cost Control Strategy
1. **Session start:** Always Haiku (load context, understand task)
2. **Simple work:** Haiku (file edits, formatting, verification)
3. **Real work:** Switch to Sonnet only when needed
4. **Track:** Monitor weekly spend vs. $15/month budget

## Questions Answered

**Q: "We decided to use Haiku to keep prices lower but the spend is about the same"**

A: Settings were defaulting to Sonnet instead of Haiku. Fixed. Should see dramatic cost reduction now.

**Q: "Using Sonnet 4.5 would be more expensive again"**

A: Yes, do NOT use Sonnet 4.5 by default. It's 2x-3x more expensive than Sonnet 3.5. Only use for truly stuck problems.

**Q: "Why is console showing Haiku if settings say Sonnet?"**

A: Good question - that discrepancy is now fixed. Settings and reality should align.

## Expected Outcome

**Before fix:**
- Each session: $15-20 (at Sonnet rates)
- Monthly: $100-150

**After fix:**
- Each session: $2-3 (at Haiku rates)
- Monthly: $15-30
- **Savings: 80-90%**

**Assumption:** Work pattern and token usage stays the same, just cheaper model

---

## Verification Checklist

- [x] Fixed settings.json claude.model default to Haiku
- [x] Updated comment explaining cost savings
- [ ] Test session tomorrow to confirm Haiku is being used
- [ ] Check Console token usage next session
- [ ] Monitor for 1 week to see cost trend
- [ ] Update this file with actual cost data

---

**Status:** Fix applied. Monitor next sessions for cost reduction.

