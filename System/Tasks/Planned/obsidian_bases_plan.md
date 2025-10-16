---
doc_type: apex_system
topics: ['obsidian', 'bases', 'strategy']
audience: developer
status: complete
---

# Obsidian Bases Strategy for Apex Next

**Created:** 2025-10-02 08:42  
**Purpose:** Leverage Obsidian Bases to create visual, interactive project management

---

## 🎯 What is Obsidian Bases?

**Bases** is Obsidian's new core plugin (released May 2025) that turns your notes into **interactive databases**.

### **Key Features:**
- ✅ **No coding required** (unlike Dataview)
- ✅ **Filter notes** by tags, properties, folders, etc.
- ✅ **Multiple views** in one Base (Table, Card, etc.)
- ✅ **Inline editing** of properties
- ✅ **Embeddable** in notes and sidebars
- ✅ **Dynamic** - updates automatically
- ✅ **Reusable** - can be embedded anywhere

### **How It Works:**
1. Create a `.base` file
2. Add filters (e.g., "show all notes with tag `#project/active`")
3. Choose which properties to display
4. Create multiple views (Ideas, Drafts, Published, etc.)
5. Embed the Base anywhere

---

## 🆚 Why Keep System Tasks Outside Obsidian?

### **Reasoning:**

**1. Separation of Concerns**
- **Obsidian vault** = Your creative work (projects, writing, games)
- **System files** = Meta-work about the system itself

**2. Clean Mental Model**
- When you open Obsidian, you see **projects**, not system maintenance
- System tasks don't clutter your project views
- Clear boundary: "Am I working ON the system or IN the system?"

**3. Different Workflows**
- **Project work** = Visual, linked, exploratory (Obsidian's strength)
- **System work** = Technical, scripted, maintenance (terminal/Windsurf)

**4. Practical Benefits**
- System files can be edited in Windsurf while Obsidian is open
- No risk of accidentally modifying system files in Obsidian
- Git operations happen outside vault
- Shell scripts and configs stay in their natural habitat

### **How You'd Work:**

**For Project Work (Obsidian):**
```
Open Obsidian → Dashboard → Select project → Work on content
```

**For System Work (Windsurf/Terminal):**
```
Terminal: apex
Windsurf: Open Apex_Next folder
Edit: System files, configs, documentation
```

**They don't conflict** - you can have both open simultaneously.

---

## 🎨 Proposed Bases Implementation for Apex Next

### **Vision:**
Replace the long Dashboard list with **visual, interactive Bases** that let you:
- See projects at a glance
- Filter by status, priority, type
- Switch between views (Active, Planning, Completed)
- Drill down into project details
- Track progress visually

---

## 📊 Proposed Base Structure

### **1. Master Projects Base**
**File:** `Projects/_Projects.base`

**Purpose:** High-level overview of ALL projects

**Views:**
- **Active Projects** - Currently working on
- **Planning** - In planning phase
- **On Hold** - Paused projects
- **Completed** - Finished projects
- **All Projects** - Everything

**Filters:**
- By status (active, planning, on-hold, completed)
- By type (game, writing, client, personal)
- By priority (high, medium, low)

**Properties Displayed:**
- Project name
- Status
- Type
- Priority
- Last updated
- Progress (%)
- Next action

**Embedded in:** `_Dashboard.md` (replaces current project list)

---

### **2. Games Base**
**File:** `Projects/Games/_Games.base`

**Purpose:** Track game development projects

**Views:**
- **In Development** - Active game projects
- **Design Phase** - Planning/design
- **Testing** - In testing
- **Released** - Published games

**Filters:**
- By game (DSNNW, FPP, etc.)
- By development stage
- By priority

**Properties:**
- Game name
- Development stage
- Last worked on
- Next milestone
- Tech stack
- Progress

**Embedded in:** `Games/_Hub.md`

---

### **3. Writing Base**
**File:** `Projects/Writing/_Writing.base`

**Purpose:** Track all writing projects

**Views:**
- **Ideas** - Article/post ideas
- **Drafts** - In progress
- **Ready to Publish** - Completed, not published
- **Published** - Live content
- **Books** - Book projects

**Filters:**
- By type (article, social, book)
- By status (idea, draft, published)
- By topic (yoga, AI, games, etc.)

**Properties:**
- Title
- Type
- Status
- Word count
- Last edited
- Publish date
- Topic tags

**Embedded in:** `Writing/_Hub.md`

---

### **4. Tasks Base**
**File:** `Projects/_Tasks.base`

**Purpose:** Aggregate ALL tasks across projects

**Views:**
- **Today** - Due today or overdue
- **This Week** - Due in next 7 days
- **High Priority** - ⏫ tasks
- **By Project** - Grouped by project
- **Blocked** - Waiting on something

**Filters:**
- By due date
- By priority
- By project
- By status (not done, done)

**Properties:**
- Task description
- Project
- Due date
- Priority
- Status
- Tags

**Embedded in:** `_Dashboard.md` (replaces current task queries)

---

### **5. Content Registry Base**
**File:** `Projects/_Content_Registry/_Content.base`

**Purpose:** Track all published content

**Views:**
- **Recent** - Last 30 days
- **By Platform** - X, blog, Medium, etc.
- **By Topic** - Yoga, AI, games, etc.
- **Top Performers** - Most engagement

**Filters:**
- By platform
- By topic
- By date
- By engagement

**Properties:**
- Title
- Platform
- Published date
- Topic
- Engagement (likes, shares, etc.)
- URL

**Embedded in:** `_Content_Registry/_Hub.md`

---

### **6. Client Projects Base**
**File:** `Projects/Clients/_Clients.base`

**Purpose:** Track client work

**Views:**
- **Active Clients** - Current work
- **Proposals** - Pending proposals
- **Completed** - Past projects
- **Recurring** - Ongoing relationships

**Filters:**
- By client
- By status
- By value
- By deadline

**Properties:**
- Client name
- Project name
- Status
- Deadline
- Value
- Last contact
- Next action

**Embedded in:** `Clients/_Clients_Hub.md`

---

## 🎨 New Dashboard Design

### **Current Problem:**
- Long scrolling list
- Text-heavy
- Hard to see status at a glance
- No visual hierarchy

### **New Design with Bases:**

```markdown
# Dashboard

**Last Updated:** [Auto-updated]
**Location:** Slovakia

---

## 🎯 Today's Focus

**Current Time:** [Manual update]
**Working On:** [Project name]
**Goal:** [Today's goal]

---

## 📋 Today's Tasks

![[_Tasks.base#Today]]

---

## 🚀 Active Projects

![[_Projects.base#Active Projects]]

---

## 📊 This Week

### Due This Week
![[_Tasks.base#This Week]]

### Recent Activity
![[_Content.base#Recent]]

---

## 🎨 Quick Access

### By Type
- [[Games/_Games.base|🎮 Games]] - Game development
- [[Writing/_Writing.base|✍️ Writing]] - Articles, posts, books
- [[Clients/_Clients.base|💼 Clients]] - Client work
- [[Home/_Hub|🏠 Home]] - Personal projects

### By Status
- [[_Projects.base#Planning|📋 Planning]] - Projects in planning
- [[_Projects.base#On Hold|⏸️ On Hold]] - Paused projects
- [[_Projects.base#Completed|✅ Completed]] - Finished projects

---

## 📈 Progress Tracking

![[_Content.base#This Month]]

---

**Remember:** Focus on one thing at a time. Progress over perfection.
```

---

## 🏗️ Implementation Plan

### **Phase 1: Set Up Properties (30 min)**

**Add properties to existing files:**

**For Projects (Hub files):**
```yaml
---
type: project
status: active
priority: high
progress: 25
last_updated: 2025-10-02
next_action: "Complete combat system design"
---
```

**For Tasks:**
```markdown
- [ ] Task name 📅 2025-10-05 ⏫
  type:: task
  project:: DSNNW
  status:: not-done
```

**For Content:**
```yaml
---
type: article
platform: blog
topic: [AI, philosophy]
published: 2025-10-01
engagement: 150
url: https://example.com/article
---
```

---

### **Phase 2: Create Master Bases (1 hour)**

**1. Projects Base**
- Create `Projects/_Projects.base`
- Filter: `type = "project"`
- Views: Active, Planning, On Hold, Completed
- Properties: name, status, priority, progress, last_updated

**2. Tasks Base**
- Create `Projects/_Tasks.base`
- Filter: Tasks (checkboxes)
- Views: Today, This Week, High Priority, By Project
- Properties: description, project, due, priority

**3. Content Base**
- Create `Projects/_Content_Registry/_Content.base`
- Filter: `type = "article" OR type = "post"`
- Views: Recent, By Platform, By Topic
- Properties: title, platform, published, topic, engagement

---

### **Phase 3: Create Project-Specific Bases (1 hour)**

**1. Games Base**
- Create `Projects/Games/_Games.base`
- Filter: `path includes "Games/"`
- Views: In Development, Design, Testing
- Embed in `Games/_Hub.md`

**2. Writing Base**
- Create `Projects/Writing/_Writing.base`
- Filter: `path includes "Writing/"`
- Views: Ideas, Drafts, Published, Books
- Embed in `Writing/_Hub.md`

**3. Clients Base**
- Create `Projects/Clients/_Clients.base`
- Filter: `path includes "Clients/"`
- Views: Active, Proposals, Completed
- Embed in `Clients/_Clients_Hub.md`

---

### **Phase 4: Update Dashboard (30 min)**

**Replace:**
- Task queries → Embedded Tasks Base
- Project lists → Embedded Projects Base
- Manual lists → Embedded Content Base

**Result:**
- Visual, interactive dashboard
- Click to filter/sort
- Inline editing
- Auto-updating

---

### **Phase 5: Create Hub Files (1 hour)**

**For each project, create `_Hub.md`:**

```markdown
# DSNNW - Deep Sea Neural Network Wars

**Type:** Game Development
**Status:** Active
**Priority:** High
**Progress:** 25%

---

## 🎯 Current Focus

[What you're working on right now]

---

## 📋 Tasks

![[../_Tasks.base#DSNNW]]

---

## 📊 Project Overview

![[_Games.base#DSNNW]]

---

## 📝 Recent Notes

[Links to recent work]

---

## 🔗 Resources

- [[Design/combat_system|Combat System Design]]
- [[Design/neural_networks|Neural Network Architecture]]
- [[Code/|Code Directory]]
```

---

## 💡 Advantages of This Approach

### **Visual & Interactive:**
- See status at a glance
- Color-coded priorities
- Progress bars
- Sortable columns

### **Flexible:**
- Switch between views instantly
- Filter by any property
- Customize what you see
- Reorder columns

### **Integrated:**
- Tasks live with notes
- Projects link to content
- Everything connected
- No duplication

### **Automatic:**
- Updates in real-time
- No manual synchronization
- Add properties once, use everywhere
- Queries handle the rest

### **Scalable:**
- Add new projects easily
- Create new views as needed
- Embed anywhere
- Reuse Bases

---

## 🎯 Comparison: Old vs New Dashboard

### **Old Dashboard (Current):**
```markdown
## Active Projects
- [[Games/DSNNW/_Hub|Deep Sea NN Wars]] - Python game
- [[Games/FPP/_Hub|Futures Present Past]] - Game project
- [[Writing/Social/_Hub|Social Media]] - X posts
[etc...]
```
- ❌ Static list
- ❌ No status visibility
- ❌ No filtering
- ❌ Manual updates
- ❌ Text-heavy

### **New Dashboard (With Bases):**
```markdown
## Active Projects
![[_Projects.base#Active]]
```
- ✅ Interactive table/cards
- ✅ Status, priority, progress visible
- ✅ Click to sort/filter
- ✅ Auto-updates
- ✅ Visual

---

## 🚀 Next Steps

### **Immediate (Today):**
1. **Enable Bases plugin** (if not already)
2. **Add properties to existing files** (start with hub files)
3. **Create first Base** (_Projects.base)
4. **Test embedding** in Dashboard

### **This Week:**
1. Create all master Bases
2. Create project-specific Bases
3. Update Dashboard with embeds
4. Create hub files for all projects

### **Ongoing:**
1. Add properties to new files
2. Create new views as needed
3. Refine filters
4. Optimize workflow

---

## 📖 Resources

**Obsidian Documentation:**
- https://help.obsidian.md/bases

**Tutorials:**
- https://obsidian.rocks/getting-started-with-obsidian-bases/

**Examples:**
- Project tracking
- Content management
- Task aggregation
- Reading lists
- Workout tracking

---

## ❓ FAQ

**Q: Do I need to learn code for Bases?**  
A: No! Unlike Dataview, Bases is entirely GUI-based.

**Q: Can I still use Tasks plugin queries?**  
A: Yes, but Bases is more powerful and visual.

**Q: Will this work with my existing notes?**  
A: Yes, just add properties to existing files.

**Q: Can I edit properties in the Base?**  
A: Yes! Most properties can be edited inline.

**Q: Can I have multiple Bases open?**  
A: Yes, embed them anywhere.

**Q: What if I don't have properties yet?**  
A: Start adding them gradually. Bases work with any notes that have properties.

---

## 🎨 Visual Mockup

**Imagine your Dashboard looking like this:**

```
┌─────────────────────────────────────────────────────┐
│ 🎯 Today's Focus                                    │
│ Working on: DSNNW Combat System                     │
├─────────────────────────────────────────────────────┤
│ 📋 Today's Tasks (Interactive Table)                │
│ ┌────────────────┬──────────┬──────────┬─────────┐ │
│ │ Task           │ Project  │ Priority │ Due     │ │
│ ├────────────────┼──────────┼──────────┼─────────┤ │
│ │ Combat design  │ DSNNW    │ ⏫       │ Today   │ │
│ │ Write article  │ Writing  │ 🔼       │ Oct 5   │ │
│ │ Client call    │ Clients  │ ⏫       │ Today   │ │
│ └────────────────┴──────────┴──────────┴─────────┘ │
├─────────────────────────────────────────────────────┤
│ 🚀 Active Projects (Interactive Cards)              │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐│
│ │ DSNNW        │ │ Yoga Book    │ │ Client X     ││
│ │ Status: 🟢   │ │ Status: 🟡   │ │ Status: 🟢   ││
│ │ Progress: 25%│ │ Progress: 40%│ │ Progress: 80%││
│ │ Priority: ⏫  │ │ Priority: 🔼  │ │ Priority: ⏫  ││
│ └──────────────┘ └──────────────┘ └──────────────┘│
└─────────────────────────────────────────────────────┘
```

**Click any column header to sort. Click any card to open project.**

---

**This is a game-changer for Apex Next!** 🚀
