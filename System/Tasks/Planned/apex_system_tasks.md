---
project: Apex_Next System
last_updated: 2025-10-11
priority: high
status: Foundation building
---

# Apex Next System Tasks

## 🎯 **Overview**

System-level tasks that enable ALL projects. These are foundational setup tasks for Obsidian, Bases, plugins, and workflows that apply across consulting, writing, games, and all other work.

**Key Principle:** These tasks benefit EVERY project - consulting needs Bases for client tracking, writing needs it for article management, games need it for task tracking, etc.

---

## 🔥 **High Priority (This Week)**

### **Obsidian Bases Setup**

- [ ] **Enable and test Bases plugin** (30 min)
  - Verify Bases is enabled in Obsidian core plugins
  - Create test Base to understand functionality
  - Test embedding in notes
  - Test inline editing

- [ ] **Add properties to existing hub files** (1 hour)
  - Add frontmatter to all `_Hub.md` files
  - Properties: type, status, priority, progress, last_updated, next_action
  - Start with: DSNNW, FPP, Writing, Consulting
  - Template for future hubs

- [ ] **Create Master Projects Base** (1 hour)
  - File: `Projects/_Projects.base`
  - Filter: `type = "project"`
  - Views: Active, Planning, On Hold, Completed
  - Properties: name, status, priority, progress, last_updated
  - Test embedding in Dashboard

- [ ] **Create Master Tasks Base** (1 hour)
  - File: `Projects/_Tasks.base`
  - Aggregate ALL tasks across projects
  - Views: Today, This Week, High Priority, By Project, Blocked
  - Properties: description, project, due, priority, status
  - Test embedding in Dashboard

### **Obsidian Plugins - Missing Essentials**

- [ ] **Install Shell Commands plugin** (15 min)
  - Required for: Running Python scripts from Obsidian
  - Use case: "Generate Invoice" button in consulting
  - Configuration: Add commands for invoice generation, email drafting

- [ ] **Install Buttons plugin** (15 min)
  - Required for: One-click actions in Obsidian
  - Use case: Generate invoice, send email, create report
  - Configuration: Create button templates

- [ ] **Configure Dataview for financial queries** (30 min)
  - Required for: Invoice analytics, client revenue tracking
  - Use case: Query billable hours, calculate totals
  - Test queries in INVOICE_ANALYTICS_DASHBOARD.md

---

## 📋 **Medium Priority (Next 2 Weeks)**

### **Project-Specific Bases**

- [ ] **Create Consulting Base** (1 hour)
  - File: `Projects/Consulting/_Consulting.base`
  - Filter: `path includes "Consulting/"`
  - Views: Active Clients, Pending Invoices, Quarterly Follow-ups, Revenue
  - Properties: client, status, last_session, next_action, revenue_ytd
  - Embed in: Consulting/_Hub.md

- [ ] **Create Writing Base** (1 hour)
  - File: `Projects/Writing/_Writing.base`
  - Filter: `path includes "Writing/"`
  - Views: Ideas, Drafts, Ready to Publish, Published, Books
  - Properties: title, type, status, word_count, published_date, topic
  - Embed in: Writing/_Hub.md

- [ ] **Create Games Base** (1 hour)
  - File: `Projects/Games/_Games.base`
  - Filter: `path includes "Games/"`
  - Views: In Development, Design Phase, Testing, Released
  - Properties: game, stage, last_worked, next_milestone, progress
  - Embed in: Games/_Hub.md

### **Dashboard Redesign**

- [ ] **Update main Dashboard with Bases** (1 hour)
  - Replace static project lists with embedded Projects Base
  - Replace task queries with embedded Tasks Base
  - Add "Today's Focus" section
  - Add quick access to project-specific Bases
  - Test interactivity (sorting, filtering, inline editing)

- [ ] **Create Communications Dashboard** (1 hour)
  - For consulting: Track client communications
  - Views: Pending follow-ups, Recent contacts, Scheduled appointments
  - Integrate with calendar
  - Embed in Consulting/_Hub.md

### **Workflow Integration**

- [ ] **Setup Obsidian Calendar integration** (1 hour)
  - Configure Calendar plugin for client appointments
  - Link to client files
  - Create appointment templates
  - Test with sample appointments

- [ ] **Create template system** (1 hour)
  - Client profile template (based on Bronwyn)
  - Work log template (yearly structure)
  - Article template (AAAG + KTA)
  - Session summary template
  - Hub file template (with proper frontmatter)

---

## 📅 **Low Priority (Later)**

### **Advanced Obsidian Features**

- [ ] **Setup Canvas for visual planning** (30 min)
  - Create sample canvas for project planning
  - Test linking notes in canvas
  - Evaluate usefulness for game design

- [ ] **Explore Excalidraw integration** (30 min)
  - Test for game design diagrams
  - Test for system architecture diagrams
  - Evaluate vs external tools

- [ ] **Setup Daily Notes workflow** (30 min)
  - Configure daily note template
  - Link to projects and tasks
  - Evaluate usefulness vs current workflow

### **Cross-Platform Portability**

- [ ] **Document Obsidian setup** (1 hour)
  - List all plugins with versions
  - Export plugin settings
  - Document custom CSS (if any)
  - Create setup guide for fresh install

- [ ] **Create portable setup scripts** (2-3 hours)
  - macOS setup script
  - Windows setup script (for wife's machine)
  - Backup script
  - Restore script
  - Test on fresh machine

### **Performance & Optimization**

- [ ] **Optimize Dataview queries** (30 min)
  - Review query performance
  - Cache frequently used queries
  - Simplify complex queries

- [ ] **Review plugin usage** (30 min)
  - Disable unused plugins
  - Evaluate each plugin's value
  - Keep list minimal

---

## ✅ **Completed**

### **2025-10-01 to 2025-10-06**
- [x] Obsidian installed and configured (2025-10-01)
- [x] Core plugins enabled (Bases, Canvas, Graph, Backlinks, Properties, Tags, Templates, Daily Notes)
- [x] Community plugins installed (Dataview, Calendar, Tasks, Excalidraw, Templater, Icon Folder, Reminder, Folder Notes, Outliner, Table Editor)
- [x] Vim mode enabled (2025-10-01)
- [x] Folder structure finalized (Projects, System, Templates)
- [x] Voice profile system (voice_profile.md, how_len_thinks.md)
- [x] AI mode system (6 modes with shell aliases)
- [x] Session management (.zshrc: ss, se, cr, hc commands)
- [x] Git integration (commits track all changes)

### **2025-10-11 (Current session)**
- [x] Session management enhanced (task file integration)
- [x] Task tracking system created (consulting, website, apex_system)
- [x] Obsidian relationships documented (wikilinks, frontmatter, dataview)
- [x] Voice input workflow documented (MacWhisper recommended)
- [x] Screenshot + voice workflow for website

---

## 🚧 **Blocked**

*None currently*

---

## 📝 **Notes**

### **Why These Tasks Matter for ALL Projects:**

**Consulting:**
- Bases for client tracking, invoice management, revenue analytics
- Shell Commands for invoice generation
- Buttons for one-click actions
- Calendar for appointment scheduling
- Dataview for financial queries

**Writing:**
- Bases for article tracking (ideas → drafts → published)
- Properties for word count, topic, status
- Dashboard for content overview
- Calendar for publishing schedule

**Games:**
- Bases for task tracking (design, code, testing)
- Properties for development stage, progress
- Canvas for visual planning
- Excalidraw for diagrams

**All Projects:**
- Master Projects Base (see all work at a glance)
- Master Tasks Base (aggregate all tasks)
- Dashboard (central command center)
- Templates (consistent structure)

### **Implementation Strategy:**

**Phase 1: Bases Foundation (This Week)**
1. Enable Bases, add properties to hubs
2. Create Master Projects Base
3. Create Master Tasks Base
4. Update Dashboard

**Phase 2: Project-Specific Bases (Next Week)**
1. Consulting Base
2. Writing Base
3. Games Base
4. Embed in project hubs

**Phase 3: Workflow Integration (Week 3-4)**
1. Shell Commands + Buttons
2. Calendar integration
3. Template system
4. Communications Dashboard

**Phase 4: Optimization (Ongoing)**
1. Refine Bases views
2. Optimize queries
3. Add new properties as needed
4. Create new Bases for new workflows

### **Cross-Project Benefits:**

**Example: Client Session**
1. Open Consulting/_Hub.md
2. See active clients (Consulting Base)
3. See today's tasks (Master Tasks Base filtered to consulting)
4. See pending invoices (Consulting Base view)
5. Click "Generate Invoice" button (Shell Commands)
6. Click "Email Invoice" button (Buttons + AppleScript)
7. Update client work log
8. Properties auto-update in all Bases

**Example: Writing Session**
1. Open Writing/_Hub.md
2. See article ideas (Writing Base)
3. See drafts in progress (Writing Base view)
4. Open draft, work on it
5. Update word_count property
6. Progress visible in Base and Dashboard
7. When done, change status to "ready-to-publish"
8. Appears in "Ready to Publish" view automatically

**Example: Game Development Session**
1. Open Games/_Hub.md
2. See DSNNW tasks (Master Tasks Base filtered to DSNNW)
3. See development stage (Games Base)
4. Work on combat system
5. Update progress property
6. Mark tasks complete
7. Progress visible in Dashboard and Games Base

### **Related Documents:**
- [[OBSIDIAN_BASES_STRATEGY]] - Complete Bases implementation plan
- [[Obsidian_Configuration_Guide]] - Current plugin setup
- [[OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS]] - How links work
- [[setup_tasks]] - Original setup tasks (now superseded by this file)

---

## 🔗 **Dependencies**

**Requires:**
- Obsidian installed ✅
- Core plugins enabled ✅
- Community plugins installed ✅
- Folder structure finalized ✅

**Blocks:**
- Consulting workflow automation (needs Shell Commands + Buttons)
- Writing workflow optimization (needs Writing Base)
- Game development task tracking (needs Games Base)
- Dashboard redesign (needs Master Bases)

**Affects:**
- ALL projects (consulting, writing, games, home, etc.)
- Daily workflow
- Task management
- Progress tracking
- Content management

---

## 📊 **Progress Tracking**

**Overall System Setup:**
- Foundation: ✅ 90% complete (Obsidian installed, plugins enabled)
- Bases Implementation: ⏳ 0% complete (not started)
- Workflow Integration: ⏳ 0% complete (pending Bases)
- Optimization: ⏳ 0% complete (pending usage)

**Estimated Time to Complete:**
- Phase 1 (Bases Foundation): 3-4 hours
- Phase 2 (Project Bases): 3-4 hours
- Phase 3 (Workflow Integration): 4-5 hours
- Phase 4 (Optimization): Ongoing

**Impact:**
- **High** - Affects all projects
- **Foundational** - Enables advanced workflows
- **Scalable** - Benefits increase with usage

---

**Last Updated:** 2025-10-11 14:10 CEST  
**Status:** Foundation complete, Bases implementation pending  
**Next:** Enable Bases, add properties to hubs, create Master Projects Base
