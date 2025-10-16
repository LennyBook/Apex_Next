---
doc_type: tool
topics: ['obsidian', 'setup', 'reference']
audience: both
status: complete
---

# Obsidian Setup Reference

**Purpose:** Document current Obsidian configuration for Apex Next workflow  
**Location:** `/Users/len/Apex_Next/Projects/.obsidian/`  
**Last Reviewed:** 2025-10-05

---

## 📋 Configuration Files

### Core Configuration
- **app.json** - Application settings
- **core-plugins.json** - Core plugin enable/disable
- **community-plugins.json** - Community plugin list
- **appearance.json** - Theme and appearance
- **workspace.json** - Current workspace layout
- **graph.json** - Graph view settings
- **templates.json** - Template settings
- **daily-notes.json** - Daily notes configuration

### Plugin Data
- **plugins/[plugin-name]/data.json** - Plugin-specific settings
- **plugins/[plugin-name]/manifest.json** - Plugin metadata

---

## ⚙️ Core Plugins Status

**Source:** `.obsidian/core-plugins.json`

### ✅ Enabled Plugins

| Plugin | Purpose | Why Enabled |
|--------|---------|-------------|
| **file-explorer** | Navigate files/folders | Essential - primary navigation |
| **global-search** | Search across vault | Essential - finding content |
| **switcher** | Quick note switching | Essential - fast navigation (Cmd+O) |
| **graph** | Visualize connections | Important - discover relationships between reflections |
| **backlink** | Show incoming links | Important - track how ideas connect |
| **canvas** | Visual boards | Important - visual project planning |
| **outgoing-link** | Show outgoing links | Useful - see what note links to |
| **tag-pane** | Tag management | Important - organize by topic/mode |
| **properties** | YAML frontmatter | **Critical** - enables Dataview queries on metadata |
| **page-preview** | Hover preview | Useful - quick content preview |
| **daily-notes** | Daily note creation | Useful - daily journaling/tracking |
| **templates** | Template system | Important - standardize note creation |
| **note-composer** | Merge/split notes | Useful - reorganize content |
| **command-palette** | Command access | Essential - quick actions (Cmd+P) |
| **slash-command** | Inline commands | Useful - quick formatting |
| **editor-status** | Editor info | Useful - word count, etc. |
| **bookmarks** | Bookmark notes | Useful - quick access to important notes |
| **outline** | Document outline | Useful - navigate long documents |
| **word-count** | Count words | Useful - track article length |
| **file-recovery** | Auto-recovery | Essential - prevent data loss |
| **bases** | Database views | **Critical** - structured data views for projects |

### ❌ Disabled Plugins

| Plugin | Purpose | Why Disabled |
|--------|---------|--------------|
| **markdown-importer** | Import markdown | Not needed - files already in markdown |
| **zk-prefixer** | Zettelkasten prefixes | Not using Zettelkasten method |
| **random-note** | Random note opener | Not needed for workflow |
| **slides** | Presentation mode | Not creating presentations in Obsidian |
| **audio-recorder** | Record audio | Not using audio notes |
| **workspaces** | Save layouts | Not needed - single workspace sufficient |
| **publish** | Obsidian Publish | Not using Obsidian Publish service |
| **sync** | Obsidian Sync | Using Git for version control instead |
| **webviewer** | Embed web content | Not needed currently |

---

## 🔌 Community Plugins Status

**Source:** `.obsidian/community-plugins.json`

### Installed & Enabled

| Plugin | Purpose | Why Installed | Critical? |
|--------|---------|---------------|-----------|
| **dataview** | Query notes like database | **Essential** - powers reflection queries, dashboards | ✅ Critical |
| **calendar** | Calendar view | Useful - visualize daily notes, timeline | ⚠️ Important |
| **obsidian-tasks-plugin** | Task management | Important - track TODOs across projects | ⚠️ Important |
| **obsidian-excalidraw-plugin** | Drawing/diagrams | Useful - visual thinking, game design diagrams | ⚠️ Useful |
| **templater-obsidian** | Advanced templates | Important - dynamic templates with dates, etc. | ⚠️ Important |
| **obsidian-icon-folder** | Folder icons | Nice to have - visual organization | ⬜ Optional |
| **obsidian-reminder-plugin** | Reminders | Useful - task reminders | ⬜ Optional |
| **folder-notes** | Notes for folders | Useful - folder-level documentation | ⬜ Optional |
| **obsidian-outliner** | Outline management | Useful - better list editing | ⬜ Optional |
| **table-editor-obsidian** | Table editing | Useful - easier table creation | ⬜ Optional |

---

## 🎯 Critical Settings for Apex Next Workflow

### 1. Properties (YAML Frontmatter) ✅
**Why critical:** Enables metadata-based queries

**Used for:**
- Reflection metadata (topic, mode, applies_to, etc.)
- Article tracking (status, priority, word_count)
- Project organization (type, component, connections)

**Example:**
```yaml
---
type: reflection
topic: [amplification, context]
mode: [creative, philosophical]
applies_to: [writing, teaching]
date_captured: 2025-10-05
status: active
---
```

### 2. Dataview Plugin ✅
**Why critical:** Powers all dashboard queries

**Used for:**
- Querying reflections by topic/mode/application
- Tracking article status and progress
- Finding series material
- Discovering connections

**Example query:**
```dataview
TABLE topic, applies_to, date_captured
FROM "_Voice/reflections"
WHERE status = "active"
SORT date_captured DESC
```

### 3. Bases Plugin ✅
**Why critical:** Structured data views for projects

**Used for:**
- Article tracking (status, word count, due dates)
- Task management across projects
- Game design component tracking

**Potential use:**
- Create base for all articles
- Track writing progress
- Manage client projects

### 4. Graph View ✅
**Why important:** Discover unexpected connections

**Used for:**
- Visualizing reflection relationships
- Finding patterns in thinking
- Discovering how ideas connect across projects

### 5. Backlinks ✅
**Why important:** Track idea propagation

**Used for:**
- See which articles reference which reflections
- Track how concepts spread through vault
- Understand influence of ideas

---

## 🔧 Custom Settings Applied

### Vim Mode
**Status:** Enabled  
**File:** `.obsidian/app.json`  
**Why:** Len prefers Vim keybindings for editing

### Templates Folder
**Location:** `_Templates/`  
**Contains:**
- hub.md - Project hub template
- article.md - Article template (AAAG/KTA)
- task.md - Task template
- session_summary.md - Session summary

### Daily Notes
**Configured:** Yes  
**Format:** YYYY-MM-DD  
**Folder:** TBD (not yet specified)

---

## 📊 Workflow Integration

### How Obsidian Fits in Apex Next

**1. Reflection System**
- Capture reflections with metadata
- Query with Dataview
- Build on source material
- Track thinking evolution

**2. Writing Workflow**
- Query reflections for topic
- Use verbatim statements as source
- Track article status with Bases
- Link articles to reflections

**3. Project Management**
- Project hubs with Dataview queries
- Task tracking across projects
- Visual planning with Canvas
- Connection discovery with Graph

**4. Knowledge Building**
- Reflections accumulate over time
- Connections emerge organically
- Patterns become visible
- Ideas compound

---

## 🔄 Maintenance Procedures

### Regular Reviews

**Monthly:**
- Review enabled plugins (still needed?)
- Check for plugin updates
- Review custom settings
- Update this documentation

**Quarterly:**
- Evaluate new plugins (community recommendations)
- Consider workflow improvements
- Archive unused plugins
- Optimize Dataview queries

### Backup Strategy

**Git Version Control:**
- All notes tracked in Git
- Configuration files included
- Regular commits
- Easy rollback if needed

**What's backed up:**
- All markdown files
- Configuration files (.obsidian/)
- Templates
- Attachments

**Not backed up:**
- Plugin binaries (reinstall from community)
- Cache files
- Workspace state (regenerates)

---

## 🎨 Customization Rationale

### Why This Setup?

**Core Philosophy:**
- **Metadata-driven** - Properties enable powerful queries
- **Connection-focused** - Graph and backlinks reveal relationships
- **Template-based** - Consistency in structure
- **Query-powered** - Dataview makes data accessible

**Workflow Support:**
- **Reflection capture** - Metadata + Dataview
- **Writing from source** - Queries find relevant reflections
- **Project tracking** - Bases for structured data
- **Idea discovery** - Graph reveals connections

**Avoiding:**
- **Over-complexity** - Only essential plugins
- **Feature bloat** - Disabled unused core plugins
- **Rigid structure** - Flexible enough to evolve

---

## 📝 Future Considerations

### Plugins to Evaluate

**Potential additions:**
- **Kanban** - Visual task boards (if Bases insufficient)
- **Advanced Tables** - Better table editing
- **QuickAdd** - Faster note creation with templates
- **Periodic Notes** - Weekly/monthly notes

**Evaluation criteria:**
- Does it support core workflow?
- Does it duplicate existing functionality?
- Is it actively maintained?
- Does it add complexity?

### Settings to Review

**Dataview:**
- JavaScript queries (currently enabled)
- Inline queries (currently enabled)
- Performance with large vault

**Bases:**
- Default views for different project types
- Custom fields for articles/reflections
- Integration with Dataview

**Templates:**
- Templater scripts for automation
- Dynamic metadata insertion
- File naming conventions

---

## 🔍 Troubleshooting

### If Dataview Queries Don't Work

1. Check plugin is enabled (Settings → Community Plugins)
2. Verify metadata format (YAML frontmatter)
3. Check folder path in query
4. Refresh Dataview (Settings → Dataview → Refresh)

### If Bases Don't Show Data

1. Check notes have required metadata
2. Verify Bases plugin enabled
3. Check folder path in base configuration
4. Recreate base if corrupted

### If Templates Don't Insert

1. Check templates folder path (Settings → Templates)
2. Verify template files exist
3. Check Templater plugin if using advanced features
4. Restart Obsidian if needed

---

## 📚 Documentation References

### Official Documentation
- [Obsidian Help](https://help.obsidian.md/)
- [Dataview Documentation](https://blacksmithgu.github.io/obsidian-dataview/)
- [Templater Documentation](https://silentvoid13.github.io/Templater/)

### Apex Next Documentation
- [[Obsidian_Configuration_Guide]] - How to use features
- [[Reflections_Dashboard]] - Example Dataview queries
- [[_Dashboard]] - Main dashboard with queries

### Configuration Files
- `.obsidian/core-plugins.json` - Core plugin status
- `.obsidian/community-plugins.json` - Community plugin list
- `.obsidian/app.json` - Application settings

---

## ✅ Review Checklist

**When reviewing this document:**
- [ ] Check core-plugins.json matches documentation
- [ ] Check community-plugins.json matches documentation
- [ ] Verify critical plugins still enabled
- [ ] Test Dataview queries still work
- [ ] Confirm Bases still functional
- [ ] Review disabled plugins (still don't need?)
- [ ] Consider new plugins (any worth adding?)
- [ ] Update "Last Reviewed" date
- [ ] Commit changes to Git

---

**Last Reviewed:** 2025-10-05  
**Next Review:** 2025-11-05  
**Maintained By:** Len + AI collaboration
