---
doc_type: apex_system
topics: [historical, archived]
audience: developer
status: archived
---

# Task Dependency System - Formal Procedure

**Created:** 2025-10-01
**Purpose:** Standardized system for managing task dependencies and implementation order

---

## Overview

This system ensures tasks are:
1. ✅ Organized by priority
2. ✅ Ordered by dependencies (what must come first)
3. ✅ Trackable (status, blockers, progress)
4. ✅ AI-understandable (can create and query)

---

## Task Structure (Standard Format)

### **Minimal Task:**
```markdown
### TASK-ID: Task Name
**Status:** Planned/In Progress/Review/Complete
**Priority:** ⏫ High / 🔼 Medium / 🔽 Low
**Estimated:** X hours

Description: What needs to be done
```

### **Full Task (With Dependencies):**
```markdown
### PROJECT-CATEGORY-###: Task Name
**Status:** Planned/In Progress/Review/Complete/Blocked
**Priority:** ⏫ High / 🔼 Medium / 🔽 Low
**Depends on:** [[#TASK-ID]], [[#TASK-ID]]
**Blocks:** [[#TASK-ID]], [[#TASK-ID]]
**Estimated:** X hours
**Actual:** Y hours (when complete)

**Description:**
What needs to be done and why.

**Acceptance Criteria:**
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

**Related:**
- Design: [[link-to-design-doc]]
- Code: [[link-to-code-file]]
- Tests: [[link-to-tests]]

**Notes:**
Any additional context or decisions.
```

---

## Task ID Format

### **Pattern:**
```
PROJECT-CATEGORY-###
```

### **Examples:**
```
DSNNW-COMBAT-001    (Deep Sea NN Wars, Combat system, task 1)
DSNNW-STORY-005     (Deep Sea NN Wars, Story, task 5)
SOCIAL-POST-012     (Social Media, Posts, task 12)
ARTICLE-TECH-003    (Articles, Technical, task 3)
CLIENT-ACME-007     (Client work, ACME Corp, task 7)
```

### **Why This Format:**
- ✅ Unique across all projects
- ✅ Self-documenting (know project and category from ID)
- ✅ Sortable (alphabetically groups by project)
- ✅ Linkable (can reference in any file)

---

## Dependency Types

### **1. Hard Dependency (Depends on)**
```markdown
**Depends on:** [[#DSNNW-COMBAT-001]]
```

**Meaning:** Cannot start this task until DSNNW-COMBAT-001 is complete.

**Use when:**
- Technical requirement (code imports, data structures)
- Sequential workflow (design → implement → test)
- Literal blocker (can't proceed without it)

### **2. Soft Dependency (Related)**
```markdown
**Related:**
- [[#DSNNW-COMBAT-002]] (similar problem)
- [[Design/combat_design.md]] (reference material)
```

**Meaning:** Helpful to look at, but not blocking.

**Use when:**
- Reference material
- Similar solutions
- Context or background
- Cross-project connections

### **3. Blocking (Blocks)**
```markdown
**Blocks:** [[#DSNNW-COMBAT-003]], [[#DSNNW-COMBAT-004]]
```

**Meaning:** These tasks cannot start until this one is complete.

**Use when:**
- This task is foundational
- Other tasks depend on this
- Helps visualize impact

---

## Task States

### **Lifecycle:**
```
Idea → Planned → In Progress → Review → Complete
                      ↓
                   Blocked (temporary)
```

### **State Definitions:**

**Idea:**
- Raw concept, not yet formalized
- Location: `Ideas/` folder
- No task ID yet

**Planned:**
- Formalized task with ID
- Dependencies identified
- Ready to start (no blockers)
- Location: `Tasks/` folder

**In Progress:**
- Actively being worked on
- Files being created/modified
- Location: `Tasks/` folder (status updated)

**Blocked:**
- Cannot proceed due to dependency
- Waiting for another task
- Location: `Tasks/` folder (status updated)

**Review:**
- Work complete, needs testing/review
- Location: `Review/` folder or status updated

**Complete:**
- Finished, tested, approved
- Location: `Tasks/` folder (checked off) or `Completed/` archive

---

## Creating Tasks (AI Procedure)

### **When User Says: "Create tasks for [feature]"**

**AI follows this procedure:**

1. **Understand the Feature**
   ```
   Ask clarifying questions:
   - What's the goal?
   - What's the scope?
   - Any constraints?
   ```

2. **Break Down into Tasks**
   ```
   Identify logical units of work:
   - What are the distinct pieces?
   - What's the natural order?
   - What depends on what?
   ```

3. **Identify Dependencies**
   ```
   For each task, ask:
   - What must exist before this can start?
   - What does this enable?
   - What's related but not blocking?
   ```

4. **Assign IDs and Priorities**
   ```
   - Generate unique IDs (PROJECT-CATEGORY-###)
   - Assign priorities (High/Medium/Low)
   - Estimate effort (hours)
   ```

5. **Create Task File**
   ```
   Write to: [Project]/Tasks/[category]_tasks.md
   Use standard format
   Include all dependencies
   ```

6. **Create Dependency Graph**
   ```
   Generate Mermaid diagram showing:
   - All tasks
   - Dependency arrows
   - Visual flow
   ```

7. **Identify "Ready to Work On"**
   ```
   List tasks with:
   - No dependencies, OR
   - All dependencies complete
   ```

### **Example AI Response:**

```markdown
I've created 5 tasks for the combat system:

## Tasks Created

### DSNNW-COMBAT-001: Basic Damage Calculation
**Status:** Planned
**Priority:** ⏫ High
**Depends on:** None (foundational)
**Blocks:** COMBAT-002, COMBAT-003, COMBAT-004
**Estimated:** 4 hours

Implement basic damage formula (attack - defense).

---

### DSNNW-COMBAT-002: Critical Hit System
**Status:** Planned
**Priority:** 🔼 Medium
**Depends on:** [[#DSNNW-COMBAT-001]]
**Blocks:** COMBAT-004
**Estimated:** 2 hours

Add critical hit multiplier (2x damage).

---

[etc...]

## Dependency Graph

```mermaid
graph TD
    C001[COMBAT-001: Basic Damage] --> C002[COMBAT-002: Crits]
    C001 --> C003[COMBAT-003: Weapon Types]
    C002 --> C004[COMBAT-004: Advanced]
    C003 --> C004
```

## Ready to Work On

You can start immediately:
- ✅ DSNNW-COMBAT-001 (no dependencies)

After COMBAT-001 is complete:
- DSNNW-COMBAT-002
- DSNNW-COMBAT-003
```

---

## Querying Tasks (AI Procedure)

### **When User Says: "What should I work on next?"**

**AI follows this procedure:**

1. **Read Current Project Tasks**
   ```
   Load: [Project]/Tasks/*.md
   Parse all tasks
   ```

2. **Filter by Status**
   ```
   Include: Planned, In Progress
   Exclude: Complete, Blocked (unless unblocking)
   ```

3. **Check Dependencies**
   ```
   For each task:
   - Are all dependencies complete?
   - If yes → Ready to work on
   - If no → Still blocked
   ```

4. **Sort by Priority**
   ```
   Order:
   1. ⏫ High priority, no blockers
   2. 🔼 Medium priority, no blockers
   3. 🔽 Low priority, no blockers
   ```

5. **Consider Context**
   ```
   - What was user working on last?
   - What's their current mood? (creative vs technical)
   - What's due soon?
   ```

6. **Recommend**
   ```
   Suggest top 3 options with reasoning
   ```

### **Example AI Response:**

```markdown
Based on your tasks and dependencies, here are your options:

## 🎯 Ready to Work On

### 1. DSNNW-COMBAT-001: Basic Damage Calculation ⏫
**Why:** Foundational task, blocks 3 other tasks
**Estimated:** 4 hours
**Impact:** Unblocks combat system development

### 2. DSNNW-STORY-003: Character Dialogue ⏫
**Why:** High priority, no dependencies
**Estimated:** 3 hours
**Impact:** Creative work, good for current mood

### 3. SOCIAL-POST-015: Weekly Batch 🔼
**Why:** Due tomorrow, quick win
**Estimated:** 1 hour
**Impact:** Keeps content pipeline flowing

## 🚫 Blocked (Cannot Start Yet)

- DSNNW-COMBAT-002: Waiting for COMBAT-001
- DSNNW-COMBAT-003: Waiting for COMBAT-001

## 💡 Recommendation

Start with **COMBAT-001** because:
- It's foundational (unblocks 3 tasks)
- You're in technical mode
- 4-hour task fits your session length

Want to start on this?
```

---

## Updating Tasks (AI Procedure)

### **When User Says: "Mark [task] as complete"**

**AI follows this procedure:**

1. **Find Task**
   ```
   Search for task ID in project files
   ```

2. **Update Status**
   ```
   Change: Status: In Progress → Complete
   Add: Completed: [date]
   Add: Actual: [hours] (if tracked)
   ```

3. **Check What's Unblocked**
   ```
   Find tasks that depend on this one
   List newly available tasks
   ```

4. **Update Related Files**
   ```
   - Hub: Update "Last Session"
   - Tasks: Check off in task list
   - Session: Note completion
   ```

5. **Suggest Next Task**
   ```
   Based on newly unblocked tasks
   ```

### **Example AI Response:**

```markdown
✅ Marked DSNNW-COMBAT-001 as complete!

## Updated

File: `Games/DSNNW/Tasks/combat_tasks.md`
- Status: Complete
- Completed: 2025-10-01
- Actual: 3.5 hours (estimated 4 hours)

## Unblocked Tasks

These tasks are now ready to work on:
- ✅ DSNNW-COMBAT-002: Critical Hit System
- ✅ DSNNW-COMBAT-003: Weapon Types

## Next Steps

You can now start:
1. **COMBAT-002** (crits) - 2 hours, medium priority
2. **COMBAT-003** (weapons) - 3 hours, medium priority

Both are now unblocked. Which would you like to tackle?
```

---

## Dataview Queries (For Obsidian)

### **Show All Tasks for Project:**
```markdown
```dataview
TASK
FROM "Games/DSNNW"
WHERE !completed
SORT priority DESC, file.name ASC
```
```

### **Show Ready to Work On:**
```markdown
```dataview
TASK
FROM "Games/DSNNW"
WHERE !completed
WHERE status = "Planned"
WHERE !depends-on OR all(depends-on, (dep) => dep.completed)
SORT priority DESC
```
```

### **Show Blocked Tasks:**
```markdown
```dataview
TASK
FROM "Games/DSNNW"
WHERE status = "Blocked"
SORT priority DESC
```
```

### **Show High Priority:**
```markdown
```dataview
TASK
FROM "Games/DSNNW"
WHERE !completed
WHERE priority = "⏫"
SORT file.name ASC
```
```

---

## Visual Dependency Graph (Mermaid)

### **Generate for Any Task Set:**

```markdown
## Combat System Dependencies

```mermaid
graph TD
    C001[COMBAT-001: Basic Damage<br/>Status: Complete<br/>Priority: High]
    C002[COMBAT-002: Crits<br/>Status: Planned<br/>Priority: Medium]
    C003[COMBAT-003: Weapons<br/>Status: Planned<br/>Priority: Medium]
    C004[COMBAT-004: Advanced<br/>Status: Blocked<br/>Priority: Low]
    
    C001 --> C002
    C001 --> C003
    C002 --> C004
    C003 --> C004
    
    style C001 fill:#90EE90
    style C002 fill:#FFD700
    style C003 fill:#FFD700
    style C004 fill:#FF6B6B
```
```

**Color coding:**
- Green: Complete
- Yellow: Ready to work on
- Red: Blocked

---

## Best Practices

### **DO:**
- ✅ Create tasks before starting work
- ✅ Identify dependencies upfront
- ✅ Update status as you progress
- ✅ Break large tasks into smaller ones
- ✅ Use consistent ID format
- ✅ Link related resources

### **DON'T:**
- ❌ Create tasks without IDs
- ❌ Forget to mark dependencies
- ❌ Leave status outdated
- ❌ Create circular dependencies
- ❌ Make tasks too large (>8 hours)
- ❌ Duplicate task information

---

## AI Commands Summary

### **Task Creation:**
```
"Create tasks for [feature]"
"Break down [feature] into tasks with dependencies"
"Generate task list for [project]"
```

### **Task Querying:**
```
"What should I work on next?"
"Show me all tasks for [project]"
"What's ready to work on?"
"What's blocking [task]?"
"Show dependency graph for [feature]"
```

### **Task Updates:**
```
"Mark [task] as complete"
"Update [task] status to [status]"
"I'm starting work on [task]"
"[Task] is blocked by [reason]"
```

### **Task Analysis:**
```
"What tasks are blocked?"
"What's the critical path for [feature]?"
"How many hours of work remaining?"
"What's the priority order?"
```

---

## Example: Full Workflow

### **1. User Starts:**
```
You: "I want to implement a combat system for DSNNW"
```

### **2. AI Creates Tasks:**
```
AI: "I'll break this down into tasks with dependencies.

Created 5 tasks:
- DSNNW-COMBAT-001: Basic Damage (foundational)
- DSNNW-COMBAT-002: Crits (depends on 001)
- DSNNW-COMBAT-003: Weapons (depends on 001)
- DSNNW-COMBAT-004: Advanced (depends on 002, 003)
- DSNNW-COMBAT-005: Balance Testing (depends on 004)

[Shows dependency graph]

You can start with COMBAT-001 (no dependencies).
Ready to begin?"
```

### **3. User Works:**
```
You: "Yes, let's start COMBAT-001"
AI: [Helps implement basic damage calculation]
```

### **4. User Completes:**
```
You: "Mark COMBAT-001 as complete"
AI: "✅ Done! This unblocked:
- COMBAT-002 (crits)
- COMBAT-003 (weapons)

Which do you want to tackle next?"
```

### **5. User Continues:**
```
You: "What should I work on next?"
AI: "Based on priorities:
1. COMBAT-002 (crits) - 2 hours, medium priority
2. COMBAT-003 (weapons) - 3 hours, medium priority

Both are ready. COMBAT-002 is quicker if you want a win.
Your choice?"
```

---

## Integration with Existing Systems

### **Obsidian:**
- Tasks stored in markdown files
- Dataview queries for dynamic views
- Graph view shows relationships
- Canvas for visual planning

### **Windsurf:**
- AI reads task files automatically
- Understands dependencies
- Suggests next tasks
- Updates status as you work

### **Git:**
- Commit messages reference task IDs
- Branch names include task IDs
- Easy to track what changed for which task

**Example commit:**
```bash
git commit -m "DSNNW-COMBAT-001: Implement basic damage calculation"
```

---

## Troubleshooting

### **Problem: Circular Dependencies**
```
TASK-A depends on TASK-B
TASK-B depends on TASK-A
```

**Solution:**
- Break one task into smaller pieces
- Identify which truly comes first
- Create intermediate task

### **Problem: Too Many Dependencies**
```
TASK-X depends on 10 other tasks
```

**Solution:**
- Task is too large, break it down
- Some dependencies might be "Related" not "Depends on"
- Create intermediate milestones

### **Problem: Everything is High Priority**
```
All tasks marked ⏫ High
```

**Solution:**
- Re-evaluate true priorities
- Use: Critical (must do now), High (this week), Medium (this month), Low (backlog)
- Only 2-3 tasks should be Critical at once

---

## Summary

This system provides:
1. ✅ **Clear structure** - Standard format for all tasks
2. ✅ **Dependency tracking** - Know what blocks what
3. ✅ **AI understanding** - AI can create, query, update tasks
4. ✅ **Visual representation** - Graphs and queries
5. ✅ **Scalability** - Works for small and large projects
6. ✅ **Portability** - Markdown files, works anywhere

**The AI will follow these procedures automatically when you use the commands.**

Ready to implement this for your projects?
