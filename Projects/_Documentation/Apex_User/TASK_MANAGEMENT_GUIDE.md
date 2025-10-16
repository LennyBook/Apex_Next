---
doc_type: apex_user
topics: ['tasks', 'management', 'guide']
audience: user
status: complete
---

# Task Management Guide - Apex Next

**Last Updated:** 2025-10-02 07:47  
**Purpose:** Explain how tasks work in Apex Next with Obsidian

---

## 🎯 Task Management Philosophy

**Key Principles:**
1. **Project-specific tasks** - Each project has its own `Tasks.md` file
2. **Dashboard aggregation** - All tasks visible in one place
3. **Completed task archiving** - Move completed tasks to `Tasks_Completed.md`
4. **Simple syntax** - Use Obsidian Tasks plugin format
5. **No complex synchronization** - Obsidian handles it automatically

---

## 📂 Task File Structure

```
Apex_Next/
├── Tasks/                          # System tasks (outside vault)
│   ├── system_setup.md
│   └── maintenance.md
│
└── Projects/                       # Project tasks (inside vault)
    ├── _Dashboard.md               # ← Aggregates ALL tasks
    │
    ├── Games/DSNNW/
    │   ├── Tasks.md                # ← Active DSNNW tasks
    │   ├── Tasks_Completed.md      # ← Completed DSNNW tasks
    │   └── _Hub.md                 # ← Project overview
    │
    ├── Writing/Books/
    │   ├── Tasks.md                # ← Active book tasks
    │   └── Tasks_Completed.md
    │
    └── [Other projects follow same pattern]
```

---

## ✅ Task Syntax (Obsidian Tasks Plugin)

### **Basic Task**
```markdown
- [ ] Task description
```

### **Task with Priority**
```markdown
- [ ] High priority task ⏫
- [ ] Medium priority task 🔼
- [ ] Low priority task 🔽
```

### **Task with Due Date**
```markdown
- [ ] Task due October 5th 📅 2025-10-05
```

### **Task with Start Date**
```markdown
- [ ] Task starting October 2nd 🛫 2025-10-02
```

### **Complete Task Example**
```markdown
- [ ] Complete DSNNW combat system 📅 2025-10-31 ⏫ 🛫 2025-10-02
```
This means:
- High priority (⏫)
- Due October 31st (📅)
- Start October 2nd (🛫)

---

## 📊 Dashboard Task Queries

**The Dashboard uses Tasks plugin queries to show:**

### **Top Priority Tasks**
```tasks
not done
(priority is high) OR (priority is medium)
sort by priority
limit 10
```
Shows your 10 most important tasks across ALL projects.

### **Due This Week**
```tasks
not done
(due before in 7 days) OR (due today)
sort by due
```
Shows everything due in the next 7 days.

---

## 🔄 Task Workflow

### **1. Create Task in Project File**

Go to project folder (e.g., `Games/DSNNW/Tasks.md`):
```markdown
- [ ] Implement neural network AI 📅 2025-10-15 ⏫
```

### **2. Task Automatically Appears in Dashboard**

Open `_Dashboard.md` - your task is now visible in:
- "Top Priority Tasks" (because it has ⏫)
- "Due This Week" (if due within 7 days)

### **3. Complete the Task**

Check the box:
```markdown
- [x] Implement neural network AI 📅 2025-10-15 ⏫ ✅ 2025-10-10
```

### **4. Archive Completed Task**

Cut from `Tasks.md` and paste into `Tasks_Completed.md`:
```markdown
## October 2025

- [x] Implement neural network AI 📅 2025-10-15 ⏫ ✅ 2025-10-10
```

---

## 🎨 Task Organization Patterns

### **Pattern 1: By Feature**
```markdown
### Combat System
- [ ] Design combat mechanics ⏫
- [ ] Implement unit types 🔼
- [ ] Balance gameplay 🔽

### UI Development
- [ ] Create main menu ⏫
- [ ] Design HUD 🔼
```

### **Pattern 2: By Priority**
```markdown
### High Priority
- [ ] Critical bug fix ⏫
- [ ] Client deliverable ⏫

### Medium Priority
- [ ] Feature enhancement 🔼
- [ ] Documentation update 🔼

### Low Priority
- [ ] Code cleanup 🔽
```

### **Pattern 3: By Status**
```markdown
### In Progress
- [ ] Currently working on this ⏫

### Blocked
- [ ] Waiting for client feedback 🔼

### Next Up
- [ ] Ready to start 🔼
```

---

## 🔍 Finding Tasks

### **Method 1: Dashboard**
Open `_Dashboard.md` - see all high-priority and due-soon tasks.

### **Method 2: Project File**
Navigate to project folder, open `Tasks.md`.

### **Method 3: Search**
- Press `⌘F` - search for task text
- Use Obsidian search to find tasks across all files

### **Method 4: Tasks Plugin View**
- Open command palette (`⌘P`)
- Type "Tasks: Create or edit task"
- See all tasks in a dedicated view

---

## 📝 Task Best Practices

### **DO:**
- ✅ Keep tasks in project-specific files
- ✅ Use priorities (⏫ 🔼 🔽) for important tasks
- ✅ Add due dates (📅) for time-sensitive tasks
- ✅ Archive completed tasks regularly
- ✅ Break large tasks into subtasks
- ✅ Review Dashboard daily

### **DON'T:**
- ❌ Put all tasks in Dashboard (it's a view, not storage)
- ❌ Forget to add priorities (tasks won't show in Dashboard)
- ❌ Leave completed tasks in active file forever
- ❌ Create overly complex task hierarchies
- ❌ Duplicate tasks across files

---

## 🆚 Comparison: Old Apex vs Apex Next

### **Old Apex System:**
- ✅ Structured task tracking with IDs
- ✅ Discussion history preservation
- ✅ Effort estimates
- ❌ Complex synchronization needed
- ❌ Manual task management
- ❌ Separate JSON files

### **Apex Next System:**
- ✅ Simple markdown tasks
- ✅ Automatic aggregation (Dashboard)
- ✅ Visual task management (Obsidian)
- ✅ No synchronization needed
- ✅ Integrated with notes
- ❌ Less structured metadata (trade-off for simplicity)

**Philosophy:** Simpler is better. Let Obsidian handle the complexity.

---

## 🎯 Quick Reference

### **Task Emojis:**
- `⏫` - High priority
- `🔼` - Medium priority
- `🔽` - Low priority
- `📅` - Due date
- `🛫` - Start date
- `✅` - Completion date

### **Task Queries (for Dashboard):**
```tasks
not done
priority is high
```

```tasks
not done
due before 2025-10-31
```

```tasks
path includes Games/DSNNW
not done
```

---

## 💡 Pro Tips

1. **Use subtasks** for complex tasks:
   ```markdown
   - [ ] Complete combat system ⏫
     - [ ] Design mechanics
     - [ ] Implement code
     - [ ] Test gameplay
   ```

2. **Add context** with notes:
   ```markdown
   - [ ] Fix rendering bug ⏫
     *Note: Issue occurs on Mac only, related to OpenGL*
   ```

3. **Link to related notes**:
   ```markdown
   - [ ] Implement feature X ⏫
     See [[Design/feature_x_spec]] for details
   ```

4. **Use tags** for categorization:
   ```markdown
   - [ ] Research neural networks 🔼 #research #ai
   ```

5. **Review weekly**:
   - Check Dashboard for overdue tasks
   - Archive completed tasks
   - Adjust priorities

---

## 🚀 Getting Started

### **Step 1: Open a Project**
Navigate to `Games/DSNNW/Tasks.md`

### **Step 2: Add Your First Task**
```markdown
- [ ] My first task ⏫ 📅 2025-10-05
```

### **Step 3: Check Dashboard**
Open `_Dashboard.md` - your task should appear!

### **Step 4: Complete the Task**
Click the checkbox in Obsidian.

### **Step 5: Archive It**
Move to `Tasks_Completed.md`.

---

## ❓ FAQ

**Q: Why don't I see my task in the Dashboard?**  
A: Make sure it has a priority (⏫ 🔼 🔽) or due date.

**Q: Can I have tasks in regular notes?**  
A: Yes! Tasks work anywhere. Dashboard queries will find them.

**Q: How do I see tasks for just one project?**  
A: Open that project's `Tasks.md` file.

**Q: What about task dependencies?**  
A: Use subtasks or notes. Keep it simple.

**Q: Can I use the old Apex task IDs?**  
A: Not needed. Obsidian links and search work better.

**Q: How do I track effort estimates?**  
A: Add to task description: `- [ ] Task (4h) ⏫`

---

**Remember:** The best task system is the one you actually use. Start simple, evolve as needed.
