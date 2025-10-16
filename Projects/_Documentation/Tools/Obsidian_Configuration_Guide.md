---
doc_type: tool
topics: ['obsidian', 'configuration', 'guide']
audience: both
status: complete
---

# Obsidian Configuration Guide

**Purpose:** Configure Obsidian for optimal use with Apex Next system

---

## ✅ Current Setup

### Core Plugins (Enabled)
- ✅ **Bases** - Database-like views
- ✅ **Canvas** - Visual boards
- ✅ **Graph** - Connection visualization
- ✅ **Backlinks** - Relationship tracking
- ✅ **Properties** - Metadata (YAML frontmatter)
- ✅ **Tags** - Tag management
- ✅ **Templates** - Template system
- ✅ **Daily Notes** - Daily note creation

### Community Plugins (Installed)
- ✅ **Dataview** - Query language for notes
- ✅ **Calendar** - Calendar view
- ✅ **Tasks** - Task management
- ✅ **Excalidraw** - Drawing/diagrams
- ✅ **Templater** - Advanced templates
- ✅ **Icon Folder** - Folder icons
- ✅ **Reminder** - Reminders
- ✅ **Folder Notes** - Notes for folders
- ✅ **Outliner** - Outline management
- ✅ **Table Editor** - Table editing

### Settings
- ✅ **Vim Mode** - Enabled

---

## 📊 Using Dataview

### What is Dataview?

Dataview lets you query your notes like a database. It reads YAML frontmatter (metadata) and creates dynamic tables, lists, and task views.

### Basic Query Structure

```dataview
TABLE field1, field2, field3
FROM "folder/path"
WHERE condition
SORT field DESC
LIMIT 10
```

### Example: Query Reflections

**All reflections:**
```dataview
TABLE topic, applies_to, date_captured
FROM "_Voice/reflections"
SORT date_captured DESC
```

**Reflections about writing:**
```dataview
LIST
FROM "_Voice/reflections"
WHERE contains(applies_to, "writing")
```

**Recent reflections:**
```dataview
TABLE topic, date_captured
FROM "_Voice/reflections"
WHERE date_captured >= date(today) - dur(7 days)
SORT date_captured DESC
```

### Dataview in Your Vault

**Where to use it:**
- `_Dashboard.md` - Overview of recent work
- `_Voice/Reflections_Dashboard.md` - Query reflections
- Project hubs - Query project-specific notes

**How to add a query:**
1. Open note in edit mode
2. Create code block with `dataview` language
3. Write query inside
4. Switch to reading mode to see results

---

## 🗄️ Using Bases

### What is Bases?

Bases creates database-like views of your notes, similar to Notion databases. Good for project management and structured data.

### Creating a Base

1. **Create a new note** (e.g., `Writing_Projects_Base.md`)
2. **Add YAML frontmatter** to notes you want to track:
   ```yaml
   ---
   type: article
   status: draft
   priority: high
   due_date: 2025-10-15
   ---
   ```
3. **Create Base view:**
   - Open command palette (Cmd+P)
   - Search "Bases: Create database"
   - Select folder to track
   - Choose fields to display

### Example: Article Tracking Base

**In each article note:**
```yaml
---
type: article
status: draft
priority: high
word_count: 1500
due_date: 2025-10-15
topic: [yoga, philosophy]
---
```

**Base view shows:**
- All articles in table
- Filter by status (draft/published)
- Sort by priority or due date
- Track word count progress

---

## 🏷️ Using Properties (Metadata)

### What are Properties?

Properties are YAML frontmatter - structured data at the top of notes that Dataview and Bases can query.

### Standard Properties for Reflections

```yaml
---
type: reflection
topic: [amplification, context]
mode: [creative, philosophical]
applies_to: [writing, teaching]
date_captured: 2025-10-05
context: brief description
connections: [related-concepts]
status: active
series_material: human-ai-interaction
---
```

### Standard Properties for Articles

```yaml
---
type: article
title: Article Title
status: draft
priority: high
word_count: 1500
due_date: 2025-10-15
topic: [yoga, philosophy, health]
audience: [personal-growth, critical-thinkers]
platform: [website, x-twitter]
---
```

### Standard Properties for Game Design

```yaml
---
type: game-design
project: DSNNW
component: narrative
status: in-progress
priority: medium
connections: [cargo-cults, fourth-wall-breaking]
---
```

---

## 🔗 Using Backlinks and Graph

### Backlinks

**What they are:** Automatic tracking of which notes link to current note

**How to use:**
1. Open any note
2. Click backlinks icon in right sidebar
3. See all notes that link to this one

**Example:**
- Open `amplification_and_context.md`
- See which articles reference this reflection
- Track how ideas spread through your vault

### Graph View

**What it is:** Visual map of note connections

**How to use:**
1. Click graph icon in left sidebar
2. See all notes and their links
3. Filter by tags, folders, or search
4. Discover unexpected connections

**Example:**
- View graph filtered to `_Voice/` folder
- See how reflections connect to each other
- Discover patterns in your thinking

---

## 📝 Using Templates

### Core Templates Location

`Projects/_Templates/` contains:
- `hub.md` - Project hub template
- `article.md` - Article template with AAAG/KTA
- `task.md` - Task template
- `session_summary.md` - Session summary template

### Using a Template

1. Create new note
2. Open command palette (Cmd+P)
3. Search "Templates: Insert template"
4. Choose template
5. Fill in placeholders

### Templater (Advanced)

Templater allows dynamic templates with:
- Date insertion
- File name from title
- Automatic metadata
- Custom scripts

**Example Templater template:**
```markdown
---
created: <% tp.date.now("YYYY-MM-DD") %>
type: article
status: draft
---

# <% tp.file.title %>

## Article at a Glance

**Topic:** 
**Key Point:** 
**For:** 

[Content here]

## Key Takeaways

1. 
2. 
3. 
```

---

## 🎯 Recommended Workflow

### Daily Workflow

1. **Open Dashboard** (`_Dashboard.md`)
2. **Check priority tasks** (Dataview query shows them)
3. **Review recent reflections** (see what you've been thinking about)
4. **Start work** on chosen project
5. **Capture reflections** as they occur (use `ai-reflect`)

### Writing Workflow

1. **Query reflections** for topic (`Reflections_Dashboard.md`)
2. **Open relevant reflections** (your verbatim thoughts)
3. **Share with AI** in writing mode (`ai-writing`)
4. **Build article** from source material
5. **Add article metadata** for tracking

### Project Workflow

1. **Open project hub** (e.g., `Games/Deep_Sea_NN_Wars/_Hub.md`)
2. **Review tasks** (Tasks plugin shows project tasks)
3. **Check related reflections** (Dataview query in hub)
4. **Work on project**
5. **Update hub** with progress

---

## 🔧 Recommended Settings

### Dataview Settings

1. Open Settings → Dataview
2. Enable "Enable JavaScript Queries" (for advanced queries)
3. Enable "Enable Inline Queries" (for inline data)
4. Set refresh interval to "On file change"

### Templates Settings

1. Open Settings → Templates
2. Set template folder: `_Templates`
3. Set date format: `YYYY-MM-DD`
4. Set time format: `HH:mm`

### Daily Notes Settings

1. Open Settings → Daily Notes
2. Set date format: `YYYY-MM-DD`
3. Set template: `_Templates/daily_note.md` (if you create one)
4. Set folder: `_Daily/` (or wherever you want daily notes)

---

## 💡 Tips & Tricks

### Quick Note Creation

- **Cmd+N** - New note
- **Cmd+O** - Quick switcher (find notes fast)
- **Cmd+P** - Command palette (access all commands)

### Linking

- **[[note name]]** - Link to note
- **[[note name|display text]]** - Link with custom text
- **[[note name#heading]]** - Link to specific heading
- **![[note name]]** - Embed entire note

### Search

- **Cmd+Shift+F** - Global search
- Search in properties: `[property:value]`
- Search by tag: `tag:#tagname`
- Search in folder: `path:"folder/"`

### Graph Filters

- Filter by tag: `tag:#reflection`
- Filter by folder: `path:_Voice`
- Exclude: `-tag:#archived`
- Combine: `tag:#reflection path:_Voice`

---

## 🎨 Customization Ideas

### Create Custom Dashboards

**Writing Dashboard:**
- Query all drafts
- Show due dates
- Track word counts
- List recent reflections on writing

**Game Design Dashboard:**
- Query DSNNW notes
- Show tasks by component
- Link to design reflections
- Track progress

**Learning Dashboard:**
- Query reflections by topic
- Show connections graph
- List series material
- Track insights over time

### Use Canvas for Visual Planning

1. Create new canvas
2. Add notes as cards
3. Draw connections
4. Group related concepts
5. Export as image or keep interactive

---

## 📚 Resources

### Dataview Documentation
- [Dataview Docs](https://blacksmithgu.github.io/obsidian-dataview/)
- Query examples in `Reflections_Dashboard.md`

### Obsidian Help
- Press F1 or click ? icon
- Search for specific features
- Check community plugins documentation

### Your Dashboards
- `_Dashboard.md` - Main dashboard
- `_Voice/Reflections_Dashboard.md` - Reflections queries

---

**Last Updated:** 2025-10-05  
**Next Steps:** Explore Dataview queries, create custom dashboards, experiment with Bases
