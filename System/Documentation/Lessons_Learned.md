# Lessons Learned - Apex Development

**Purpose:** Capture successes, failures, and patterns to enable self-improvement  
**Part of:** Intelligence System - Self-Awareness & Continuous Learning  
**Created:** 2025-10-20  
**Last Updated:** 2025-10-20

---

## Philosophy

> "Every project carries its own intelligence, usable anywhere, by anyone, with any tool."

This document is part of Apex's Intelligence System - a self-aware, self-improving knowledge base that learns from experience and applies those learnings to future work.

---

## Testing Strategy Principles

### Principle 1: Revert and Retest, Don't Fix Incrementally

**Learned:** 2025-10-20 (Bronwyn Dashboard session)

**Context:**
- Testing "Add Future Sessions" button
- Initial test failed (wrong timezone format)
- Temptation to fix incrementally

**User's Guidance:**
> "It is important as we do this testing - that when a test fails that we don't try to fix the file incrementally - just add tests and if it doesn't work, remove the test data and the bad result, insert new clean test data and retest - in past test you sometimes got stuck trying to fix the file rather than just undo and start fresh."

**Why It Works:**
- Prevents getting stuck in fix loops
- Maintains clean state for debugging
- Faster to revert than to untangle multiple failed fixes
- Git makes reversion safe and easy

**Application:**
- Used 3 times during Add Future Sessions debugging
- Used 3 times during Move Tasks debugging
- Every time: faster resolution than incremental fixes

**Rule:**
```
IF test fails THEN
    1. Note the failure
    2. Revert to last good state (git checkout)
    3. Fix the root cause
    4. Test with fresh data
ELSE
    Continue testing
END
```

---

### Principle 2: Rewrite from Scratch When Stuck

**Learned:** 2025-10-20 (Move Tasks script)

**Context:**
- Move Tasks script had critical bug (tasks disappeared)
- Tried debugging insertion logic
- Got stuck trying to fix complex string replacement

**User's Suggestion:**
> "Feel free to rewrite the script or try a different approach. You might copy the tasks first, them remove them?"

**Why It Works:**
- Fresh perspective reveals simpler solutions
- Removes accumulated complexity
- Allows better architecture
- Often faster than debugging

**Application:**
- Original approach: Insert tasks, then remove (FAILED 3 times)
- Rewritten approach: Copy, verify, remove (SUCCESS immediately)

**The Rewrite:**
```python
# OLD APPROACH (Broken):
# 1. Insert tasks into sessions
# 2. Remove from Ongoing Tasks
# Problem: Insertion failed silently, removal happened anyway

# NEW APPROACH (Works):
# STEP 1: Copy tasks to sessions (don't remove yet)
# STEP 2: Verify insertion (check tasks appear twice)
# STEP 3: Remove from Ongoing (only if verification passed)
# Benefit: Never lose data, verification catches problems
```

**Rule:**
```
IF stuck debugging for > 30 minutes THEN
    Consider: Is rewriting simpler than fixing?
    Ask: What's the simplest approach that could work?
    Try: Fresh implementation with lessons learned
END
```

---

### Principle 3: Verify Before Destructive Operations

**Learned:** 2025-10-20 (Move Tasks script rewrite)

**Context:**
- Original script deleted tasks before verifying insertion
- Tasks went to /dev/null (lost data)
- Had to revert 3 times to restore

**Solution:**
- Copy first (non-destructive)
- Verify copy worked
- Only then remove original

**Why It Works:**
- Data safety first
- Verification catches silent failures
- Abort early if problems detected
- Clear feedback at each step

**Application:**
```python
# STEP 1: Copy (safe)
for task in tasks:
    insert_into_session(task)
    
# STEP 2: Verify (check)
for task in tasks:
    if not task_appears_in_session(task):
        print("ERROR: Insertion failed")
        return False  # Abort without removing
        
# STEP 3: Remove (only if safe)
for task in tasks:
    remove_from_ongoing(task)
```

**Rule:**
```
FOR any destructive operation:
    1. Perform non-destructive copy/move
    2. Verify operation succeeded
    3. Only then remove original
    4. Provide clear feedback at each step
```

---

## Script Development Patterns

### Pattern 1: Three-Step Operations (Copy-Verify-Remove)

**When to Use:**
- Moving data between locations
- Transforming file contents
- Any operation that could lose data

**Structure:**
```bash
# STEP 1: Copy/Transform (non-destructive)
echo "STEP 1: Copying data..."
copy_operation
echo "✓ Copy complete"

# STEP 2: Verify (check integrity)
echo "STEP 2: Verifying..."
if ! verify_operation; then
    echo "✗ Verification failed - aborting"
    exit 1
fi
echo "✓ Verification passed"

# STEP 3: Remove/Cleanup (only if verified)
echo "STEP 3: Cleaning up..."
remove_operation
echo "✓ Complete"
```

**Benefits:**
- Data safety
- Clear progress feedback
- Early abort on failure
- Easy to debug

---

### Pattern 2: Dry-Run Mode

**When to Use:**
- Testing new scripts
- Debugging complex operations
- Before running on production data

**Implementation:**
```python
def operation(file_path, dry_run=False):
    # ... do work ...
    
    if dry_run:
        print("DRY RUN - Would make these changes:")
        print_changes()
        return
    
    # Actually write changes
    write_file(file_path)
```

**Benefits:**
- Test logic without side effects
- See what would happen
- Catch errors early
- Build confidence

**Application:**
- Added to Move Tasks script
- Helped identify insertion logic
- Showed verification working

---

### Pattern 3: Incremental Output

**When to Use:**
- Long-running operations
- Multi-step processes
- Debugging

**Implementation:**
```python
print("\n📝 STEP 1: Inserting tasks...")
for task in tasks:
    print(f"  Inserting: {task['text'][:50]}...")
    insert_task(task)

print("\n🔍 STEP 2: Verifying...")
for task in tasks:
    if verify(task):
        print(f"  ✓ Verified: {task['text'][:50]}...")
    else:
        print(f"  ✗ FAILED: {task['text'][:50]}...")
```

**Benefits:**
- User knows what's happening
- Easy to spot where it fails
- Builds trust
- Helps debugging

---

## CSS/Styling Lessons

### Lesson 1: Be Specific with CSS Selectors

**Learned:** 2025-10-20 (Inline bold text issue)

**Problem:**
- CSS rule made ALL bold text larger
- Intended only for emoji labels
- Made inline bold hard to read

**Original (Too Broad):**
```css
.markdown-preview-view strong,
.cm-strong {
    font-size: 1.3em;  /* Affects ALL bold */
}
```

**Fixed (Specific):**
```css
/* Only enlarge bold at START of lines (labels) */
.markdown-preview-view p > strong:first-child,
.cm-line > .cm-strong:first-child {
    font-size: 1.3em;
}

/* Keep inline bold normal size */
.markdown-preview-view strong,
.cm-strong {
    font-size: inherit;
    font-weight: 600;
}
```

**Rule:**
```
CSS specificity matters:
- Broad selectors affect everything
- Use :first-child, :last-child, etc. for precision
- Test inline AND block usage
- Consider unintended targets
```

---

## Git Workflow Lessons

### Lesson 1: Commit Often, Especially Before Testing

**Learned:** Throughout session

**Why:**
- Easy to revert failed tests
- Clear history of what changed
- Safe experimentation
- Fast recovery

**Application:**
- 17 commits in one session
- 3 reverts during testing
- No data lost
- Clear audit trail

**Rule:**
```
Commit frequency:
- Before testing new feature
- After fixing bug
- Before major refactor
- When switching tasks
```

---

### Lesson 2: Descriptive Commit Messages Save Time

**Learned:** Throughout session

**Good Example:**
```
Fix Add Future Sessions script - correct timezone extraction

Issue: Script was extracting date instead of time
- Old output parsing expected different format
- New format: 'Target: 2025-11-10 16:00 AEDT'
- Changed awk field from $2 to $3 to get time

Ready for fresh test.
```

**Why Good:**
- Explains the problem
- Shows the solution
- Includes technical details
- States current status

**Rule:**
```
Commit message structure:
1. Summary line (what changed)
2. Blank line
3. Problem description
4. Solution explanation
5. Current status
```

---

## User Collaboration Patterns

### Pattern 1: Screenshot + Pointer for Clarity

**Learned:** 2025-10-20

**User's Insight:**
> "I will have to start doing more target screenshots or use pointers or something I think. For clarity."

**Context:**
- Confusion about which popup was the issue
- Multiple popups in Obsidian
- Screenshot alone wasn't specific enough

**Solution:**
- Targeted screenshots (crop to relevant area)
- Add arrows or circles
- Text annotations
- Reference specific UI elements

**Rule:**
```
When reporting issues:
1. Take screenshot
2. Crop to relevant area
3. Add pointer/circle to specific element
4. Describe what you're pointing at
```

---

### Pattern 2: Test One Thing at a Time

**Learned:** Throughout session

**Application:**
- Test Add Future Sessions: Isolated test
- Test Move Tasks: Isolated test
- Test Git buttons: Isolated tests

**Benefits:**
- Clear success/failure
- Easy to identify root cause
- No confusion about what broke
- Faster debugging

**Rule:**
```
Testing protocol:
1. Test one button/feature
2. Verify result
3. Commit if successful
4. Move to next test
5. Don't combine tests
```

---

## Title Case Formatting

### Lesson 1: Consistency Matters

**Learned:** 2025-10-20

**User's Preference:**
> "I like to capitalise certain words while leaving joining works lowercase."

**Pattern:**
- Capitalize: Important words (nouns, verbs, adjectives)
- Lowercase: Joining words (to, from, the, a, during, for, with, etc.)

**Examples:**
- ✅ "Attend to Tasks from the Ongoing Tasks Section"
- ✅ "Aim to do a Yoga Session During Today's Session"
- ❌ "Attend To Tasks From The Ongoing Tasks Section"

**Application:**
- Applied to all new content
- Script templates updated
- Existing content left as-is (user will update gradually)

**Rule:**
```
Title Case for descriptive text:
- Capitalize: Nouns, verbs, adjectives, adverbs
- Lowercase: to, from, the, a, an, during, for, with, at, in, on
- First word always capitalized
- Last word always capitalized
```

---

## Documentation Lessons

### Lesson 1: Session Summaries Capture Context

**Learned:** 2025-10-20

**Created:**
- `Session_Summary_2025-10-20.md` (comprehensive)
- Captured decisions, rationale, lessons
- Documented incomplete work
- Provided next session priorities

**Benefits:**
- Easy to resume next session
- Clear record of decisions
- Lessons preserved
- Context for future AI sessions

**Rule:**
```
End-of-session documentation:
1. What was completed
2. What's incomplete (and why)
3. Key decisions made
4. Lessons learned
5. Next session priorities
6. Critical notes/warnings
```

---

## Intelligence System Integration

### How This Document Fits

**Part of Intelligence System:**
- **Self-Awareness:** Recognizing patterns in our work
- **Self-Improvement:** Applying lessons to future work
- **Context Preservation:** Capturing knowledge for reuse
- **Platform-Agnostic:** Lessons apply to any LLM/IDE

**Future Integration:**
- Bundle these lessons into context bundles
- Auto-load relevant lessons for similar tasks
- Build pattern library
- Enable cross-project learning

**Vision:**
> "I want apex to be self-aware and self-improving."

This document is a step toward that vision - capturing experience and making it reusable.

---

## Quick Reference: Key Rules

### Testing
1. **Revert and retest** - Don't fix incrementally when stuck
2. **Rewrite when stuck** - Fresh approach often simpler
3. **Verify before destroy** - Copy, verify, then remove

### Development
1. **Three-step operations** - Copy, verify, remove
2. **Dry-run mode** - Test without side effects
3. **Incremental output** - Show progress clearly

### Collaboration
1. **Commit often** - Before tests, after fixes
2. **Descriptive messages** - Explain problem and solution
3. **Test one thing** - Isolate to identify root cause

### Documentation
1. **Session summaries** - Capture context for next time
2. **Lessons learned** - Record patterns and insights
3. **Integration** - Connect to Intelligence System

---

## Next Steps

### Immediate
- [ ] Review this document with Len
- [ ] Identify additional patterns from past work
- [ ] Create template for future lessons

### Short-term
- [ ] Build pattern library
- [ ] Create context bundle for testing
- [ ] Document more development patterns

### Long-term
- [ ] Integrate with Intelligence System
- [ ] Auto-suggest relevant lessons
- [ ] Enable cross-project learning
- [ ] Build self-improving knowledge base

---

## Related Documents

### Core Context (Always Load)
- `System/Context/AI_Instructions.md` - How AI should work with Apex
- `System/Context/Apex_Overview.md` - What Apex is
- `System/Context/Session_Protocol.md` - Start/end procedures

### Knowledge Base
- `System/LIMITATIONS_AND_NOTES.md` - Failed attempts and known limitations
- `System/Documentation/Lessons_Learned.md` - This document (patterns and insights)
- `System/Documentation/Session_Summary_2025-10-20.md` - Today's detailed record

### Technical References
- `System/Documentation/Script_Conventions.md` - Coding standards
- `System/Documentation/Git_and_Syncthing_Strategy.md` - Version control approach
- `System/Tasks/Intelligence_System_Development.md` - Overall vision

---

## How to Use This Document

### At Session Start
1. **AI should read:**
   - `System/Context/AI_Instructions.md` (Level 1 context)
   - `System/LIMITATIONS_AND_NOTES.md` (known issues)
   - `System/Documentation/Lessons_Learned.md` (this file)
   - Latest session summary

2. **Apply relevant patterns:**
   - Check if current task matches known patterns
   - Use established solutions for similar problems
   - Avoid repeating failed attempts

### During Work
1. **Reference when stuck:**
   - Check if similar problem was solved before
   - Apply relevant testing strategy
   - Use established development patterns

2. **Add new lessons:**
   - Document new patterns discovered
   - Record failures and why they failed
   - Capture insights for future use

### At Session End
1. **Update this document:**
   - Add new lessons learned
   - Update patterns with new examples
   - Cross-reference with session summary

---

**Remember:** Every failure is a lesson. Every success is a pattern. Capture both.

**Vision:** Apex learns from experience and gets better over time, just like a human developer.

---

**Integration:** This document is part of the Intelligence System - enabling self-awareness and continuous improvement across sessions and projects.

**Last Updated:** 2025-10-20  
**Next Review:** After next major session  
**Status:** Living document - continuously updated
