---
doc_type: apex_user
topics: ['bases', 'quick-start', 'guide']
audience: user
status: complete
---

# Obsidian Bases - Quick Start Guide

**Time Required:** 30 minutes  
**Goal:** Get your first Base working

---

## ✅ Step 1: Enable Bases Plugin (2 min)

1. Open Obsidian Settings (`⌘,`)
2. Go to **Core plugins**
3. Enable **"Bases"**
4. Close settings

---

## ✅ Step 2: Add Properties to Hub Files (10 min)

**Edit each project hub file and add frontmatter:**

### **Example: DSNNW Hub**

Open `Projects/Games/DSNNW/_Hub.md` and add at the top:

```yaml
---
type: project
category: game
status: active
priority: high
progress: 25
last_updated: 2025-10-02
next_action: Complete combat system design
tech_stack: [Python, Neural Networks]
---
```

### **Do the same for:**
- `Projects/Writing/Books/_Hub.md`
- `Projects/Writing/SocialMedia/_Hub.md`
- `Projects/Writing/Articles/_Hub.md`
- Any other project hubs you create

### **Property Definitions:**

**type:** `project`, `article`, `note`, `task`  
**category:** `game`, `writing`, `client`, `personal`  
**status:** `active`, `planning`, `on-hold`, `completed`  
**priority:** `high`, `medium`, `low`  
**progress:** `0-100` (percentage)  
**last_updated:** `YYYY-MM-DD`  
**next_action:** Text description  

---

## ✅ Step 3: Create Your First Base (5 min)

### **Create Projects Base:**

1. Right-click on `Projects` folder
2. Select **"New base"**
3. Name it: `_Projects`
4. Obsidian creates `_Projects.base` and opens it

### **Add Filter:**

1. Click **"Filters"** (top right)
2. Click **"Add filter"**
3. Select **"Property"** dropdown → choose **"type"**
4. Select operator → **"is"**
5. Enter value → **"project"**

Now your Base shows all files with `type: project`!

### **Choose Properties to Display:**

1. Click **"Properties"** (next to Filters)
2. Check these boxes:
   - ✅ **status**
   - ✅ **priority**
   - ✅ **progress**
   - ✅ **last_updated**
   - ✅ **next_action**

Your Base now shows a table with all this info!

---

## ✅ Step 4: Create Views (5 min)

### **Create "Active Projects" View:**

1. Click the **"Table"** dropdown (top left)
2. Click arrow next to "Table"
3. Select **"Configure view"**
4. Rename to: **"Active Projects"**
5. Click **"Filters"**
6. Add another filter:
   - Property: **status**
   - Operator: **is**
   - Value: **active**

### **Create "Planning" View:**

1. Click **"Table"** dropdown again
2. Click **"New View"**
3. Name it: **"Planning"**
4. Add filter:
   - Property: **status**
   - Operator: **is**
   - Value: **planning**

### **Switch Between Views:**

Click the dropdown in top left - you can now switch between "Active Projects" and "Planning"!

---

## ✅ Step 5: Embed in Dashboard (5 min)

### **Update Dashboard:**

Open `Projects/_Dashboard.md` and replace the "Active Projects" section:

**Old:**
```markdown
## 🚀 Active Projects

### Games
- [[Games/DSNNW/_Hub|Deep Sea NN Wars]] - Python game
- [[Games/FuturesPresentPast/_Hub|Futures Present Past]] - Game project
```

**New:**
```markdown
## 🚀 Active Projects

![[_Projects.base#Active Projects]]
```

**Save and view** - you now have an interactive table in your Dashboard!

---

## ✅ Step 6: Test It! (3 min)

### **Try These:**

1. **Click column headers** to sort
2. **Click a project name** to open it
3. **Edit a property** inline (try changing status)
4. **Switch views** using the dropdown
5. **Add a new project** with properties - it appears automatically!

---

## 🎉 Success!

You now have:
- ✅ A working Base
- ✅ Multiple views
- ✅ Embedded in Dashboard
- ✅ Auto-updating project list

---

## 🚀 Next Steps

### **Create More Bases:**

**Tasks Base:**
```
File: Projects/_Tasks.base
Filter: Has checkbox (task)
Views: Today, This Week, High Priority
```

**Writing Base:**
```
File: Projects/Writing/_Writing.base
Filter: path includes "Writing/"
Views: Ideas, Drafts, Published
```

**Games Base:**
```
File: Projects/Games/_Games.base
Filter: path includes "Games/"
Views: In Development, Design, Testing
```

### **Add More Properties:**

As you work, add properties to notes:
- `topic: [AI, philosophy]`
- `word_count: 1500`
- `published: 2025-10-02`
- `platform: blog`
- `engagement: 150`

### **Create More Views:**

- By priority
- By deadline
- By category
- By progress

---

## 💡 Pro Tips

**1. Use consistent property names**
- Always use `status`, not sometimes `state`
- Always use `priority`, not sometimes `importance`

**2. Use property types**
- Text: `status: active`
- Number: `progress: 25`
- Date: `last_updated: 2025-10-02`
- List: `tags: [AI, philosophy]`
- Checkbox: `published: true`

**3. Embed Bases everywhere**
- In Dashboard
- In project hubs
- In sidebars (drag and drop)

**4. Create "All Views" filters**
- Affects every view in the Base
- Useful for common filters

**5. Use advanced filters**
- `file.hasLink(this)` - Notes linking to current note
- `file.mtime > date(today) - dur(7 days)` - Modified in last 7 days
- Combine multiple filters with AND/OR

---

## 🆘 Troubleshooting

**Q: My Base is empty**  
A: Check your filters. Make sure files have the properties you're filtering for.

**Q: Properties don't show up**  
A: Make sure you added them to the frontmatter (between `---` at top of file).

**Q: Can't edit property inline**  
A: Some properties (like file path) can't be edited. Others can.

**Q: Base doesn't update**  
A: It should update automatically. Try closing and reopening.

**Q: Embed doesn't work**  
A: Make sure you use `.base` extension: `![[_Projects.base]]`

---

## 📖 Full Documentation

See `/Users/len/Apex_Next/OBSIDIAN_BASES_STRATEGY.md` for:
- Complete implementation plan
- All proposed Bases
- Advanced techniques
- Visual mockups

---

**You're ready to transform your Dashboard!** 🚀
