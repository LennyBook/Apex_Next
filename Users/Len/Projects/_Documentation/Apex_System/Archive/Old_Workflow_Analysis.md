---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Old Workflow Analysis - Dropbox Paper Structure

**Source:** Workflow screenshots from old Apex system  
**Date Analyzed:** 2025-10-05  
**Purpose:** Document workflow preferences to inform Apex Next design

---

## Overview

Screenshots show Dropbox Paper-based workflow with distinct sections for different life areas. This reveals organizational preferences and information tracking patterns.

---

## Client Work Structure

**Screenshot:** Client Large.png, Client Small.png

### What You Tracked

**Per-Client Page Structure:**
1. **Contact Information**
   - Name
   - Address (current and old)
   - Phone
   - Email

2. **Equipment/Assets**
   - iPad Air (generation, model number)
   - iPhone models
   - iMac (purchase date, specs)
   - Retina display details
   - Canon printer
   - Email addresses

3. **Work Sections**
   - Other Details
   - Health
   - Yoga Practices
   - Work In Progress/Follow up on

4. **Date Tracking**
   - Year-based organization (2025)
   - "Updated X minutes ago" timestamps

### Organizational Pattern

- **Individual page per client**
- **Comprehensive client profile**
- **Mix of technical and personal info**
- **Historical tracking** (old addresses, equipment history)
- **Collapsible sections** (►► markers)
- **Work status tracking**

### Implications for Apex Next

**Need:**
- Client folder structure
- Client profile template with:
  - Contact details
  - Equipment/assets list
  - Health/wellness notes (for yoga clients)
  - Work in progress section
  - Historical data (archived but accessible)
- Date-based organization
- Quick access to current year data

---

## Home & Household Structure

**Screenshot:** Home and Household.png

### What You Tracked

**Weekly Planning:**
- "This Week's Plan" heading
- Date-based organization (01 October 2025)
- Checkbox task lists
- Detailed task descriptions with context

**Task Detail Level:**
- ☐ Task title
- Detailed description paragraph
- Sub-tasks or considerations
- Context and reasoning
- Links to related resources

**Example Task Structure:**
```
☐ [BA-04 October 2025 With Len: Install the TV on the wall. Consider 
   central position with wiring with regard to room for the Dining Table 
   and chairs. Measure the distance from the wall to the TV stand...]
```

**Categories Visible:**
- Services & Subscriptions
- Apartment/Household
- Renovation tasks
- Purchases

### Organizational Pattern

- **Weekly time blocks**
- **Checkbox completion tracking**
- **Rich task descriptions** (not just titles)
- **Context preservation** (why, how, considerations)
- **Date-based sections**
- **Category grouping**

### Implications for Apex Next

**Need:**
- Home & Household project area
- Weekly planning view
- Task templates with:
  - Title
  - Detailed description
  - Context/reasoning
  - Related links
- Checkbox completion
- Date-based organization
- Category tags (renovation, purchases, services)

---

## Writing Structure

**Screenshot:** Writing.png

### What You Tracked

**Master List Approach:**
- "Articles in Progress - Master Links"
- Instruction: "Extract from Here and move to Topic Folders. Create Links at the top of each Topics Master File."

**Article Tracking:**
- ►► Master List of Articles
- ►► Article titles with descriptions
- Topic-based organization
- Progress indicators

**Example Entries:**
```
►► Article: The dangers of normalising the dangerous and the immoral. 
   My thoughts on Abortion and those it harms.

►► Article: What is the difference between hypoactive and hyperactive?
   [Detailed description of article concept]

►► Article: The Global Political Realignment and The Fight Against Corruption

►► Article: The pendulum is swinging back
   [Detailed description with quotes and context]
```

### Organizational Pattern

- **Master list for overview**
- **Collapsible sections** (►►)
- **Title + description format**
- **Topic folders** (referenced but not shown)
- **Extract and organize workflow**
- **Progress tracking**

### Implications for Apex Next

**Need:**
- Writing project structure
- Article tracking system with:
  - Master list view
  - Title + description
  - Topic categorization
  - Progress status
  - Move to topic folders workflow
- Collapsible/expandable sections
- Quick overview of all articles in progress

---

## AI Work & Posting

**Screenshot:** AI Work and Posting.png

### What You Tracked

**Windsurf Usage Tracking:**
- User prompt credits (333 of 500 used)
- Add-on prompt credits (9.4K of 25K used)
- Usage monitoring
- Credit history

**Sidebar Structure:**
- Nested navigation
- Project organization
- File listings
- Collapsible sections

### Organizational Pattern

- **Usage monitoring**
- **Credit tracking**
- **Hierarchical navigation**
- **Project-based organization**

### Implications for Apex Next

**Need:**
- AI usage tracking (if relevant)
- Project navigation structure
- Hierarchical organization
- Quick access to frequently used areas

---

## Finance & Invoice

**Screenshot:** Finance Invoice.png

### What You Tracked

(Screenshot shows Dropbox Paper interface but content not fully visible)

**Visible Elements:**
- Finance-related organization
- Invoice tracking
- Structured approach

### Implications for Apex Next

**Need:**
- Finance tracking area
- Invoice management
- Client billing integration

---

## Websites

**Screenshot:** Websites.png

### What You Tracked

(Large screenshot - 2.2MB - shows website planning/management)

**Visible Elements:**
- Website project management
- Structured organization
- Detailed planning

### Implications for Apex Next

**Need:**
- Website project tracking
- Multi-website management
- Planning and implementation tracking

---

## Common Patterns Across All Areas

### Organizational Preferences

1. **Hierarchical Structure**
   - Main categories
   - Subcategories
   - Individual items
   - Collapsible sections (►►)

2. **Rich Context**
   - Not just titles
   - Detailed descriptions
   - Reasoning and considerations
   - Related links

3. **Date-Based Organization**
   - Year sections (2025)
   - Weekly plans
   - Timestamps
   - Historical tracking

4. **Status Tracking**
   - Checkboxes for tasks
   - Progress indicators
   - Work in progress sections
   - Completion tracking

5. **Mixed Information Types**
   - Technical (equipment, specs)
   - Personal (health, yoga)
   - Professional (client work)
   - Creative (writing)
   - Administrative (finance, home)

### Navigation Preferences

- **Sidebar navigation** with nested structure
- **Collapsible sections** for overview/detail
- **Quick access** to current work
- **Master lists** for overview
- **Topic/category folders** for organization

---

## Design Implications for Apex Next

### Folder Structure

```
Projects/
├── Clients/
│   ├── [Client_Name]/
│   │   ├── profile.md (contact, equipment, health)
│   │   ├── work_in_progress.md
│   │   └── history/
├── Home/
│   ├── weekly_plans/
│   ├── renovations/
│   ├── purchases/
│   └── services/
├── Writing/
│   ├── articles_master_list.md
│   ├── in_progress/
│   └── by_topic/
├── Websites/
│   └── [project planning]
└── Finance/
    └── invoices/
```

### Bases to Create

1. **Client Base**
   - Contact info
   - Equipment
   - Work status
   - Last updated

2. **Tasks Base**
   - Title
   - Description (rich text)
   - Category
   - Due date
   - Status
   - Context/notes

3. **Articles Base**
   - Title
   - Description
   - Topic
   - Status (idea/draft/review/published)
   - Target platform

4. **Finance Base**
   - Invoice tracking
   - Client
   - Amount
   - Status
   - Date

### Template Needs

1. **Client Profile Template**
   - Contact section
   - Equipment section
   - Health/Yoga section
   - Work in progress section

2. **Weekly Plan Template**
   - Date range
   - Task checkboxes
   - Detailed descriptions

3. **Article Template**
   - Title
   - Description/concept
   - AAAG section
   - Content
   - Key Takeaways

4. **Task Template**
   - Title
   - Detailed description
   - Context/reasoning
   - Related links
   - Checkbox

---

## Key Takeaways

### What You Value

1. **Rich Context** - Not just titles, but full descriptions and reasoning
2. **Hierarchical Organization** - Clear structure with collapsible sections
3. **Date-Based Tracking** - Weekly plans, year sections, timestamps
4. **Mixed Information** - Technical, personal, professional all together
5. **Master Lists** - Overview before diving into details
6. **Progress Tracking** - Clear status indicators
7. **Historical Data** - Keep old info accessible but organized

### What to Avoid

1. ❌ Flat structure without hierarchy
2. ❌ Title-only task lists (need descriptions)
3. ❌ Separated personal/professional (you mix them intentionally)
4. ❌ No date tracking
5. ❌ No progress indicators

### What to Implement

1. ✅ Obsidian folder structure matching your categories
2. ✅ Bases for each major area (Clients, Tasks, Articles, Finance)
3. ✅ Templates with rich description fields
4. ✅ Dataview queries for master lists
5. ✅ Date-based organization
6. ✅ Checkbox task tracking
7. ✅ Collapsible sections (Obsidian headings)
8. ✅ Historical data folders (archived but linked)

---

## Next Steps

**When designing Bases:**
1. Review these screenshots again
2. Create Bases matching these patterns
3. Test with real data
4. Iterate based on usage

**When creating templates:**
1. Include rich description fields
2. Add context/reasoning sections
3. Include related links
4. Add progress tracking

**When organizing folders:**
1. Match your category preferences
2. Support weekly planning
3. Enable master list views
4. Preserve historical data

---

---

## Hierarchical Navigation Requirements

### Bird's Eye View to Granular Detail

**Core Need:** Ability to zoom in/out on projects at different levels of abstraction

**Levels:**
1. **System Overview** - All projects at a glance
2. **Project Overview** - Major tasks per project
3. **Task Detail** - Specific implementation details
4. **Subtask Level** - Granular steps

**Navigation Pattern:**
- Start with high-level summary
- Click/navigate to drill down
- Hyperlinks between levels
- Quick return to overview
- Avoid getting "stuck in the weeds"

**Example Flow:**
```
Apex Next (Bird's Eye)
├── Writing (5 high-priority tasks)
│   ├── Articles (3 in progress) ← Click to expand
│   │   ├── Article: Yoga Philosophy ← Click for details
│   │   │   ├── Research notes
│   │   │   ├── Outline
│   │   │   └── Draft sections
├── Games (2 active projects)
├── Clients (4 active)
└── Home (3 this week)
```

**Old Approach (Dropbox Paper):**
- Collapsible sections (►►)
- Hyperlinks between files
- Master lists with drill-down
- Bookmarks for navigation

**New Approach (Obsidian):**
- Folder hierarchy
- Dashboard with Dataview queries
- Graph view for connections
- Quick switcher (Cmd+O)
- Canvas for visual overview
- Backlinks for relationships

**Key Difference:**
- Old: Manual collapsible sections, manual links
- New: Automatic queries, automatic backlinks, visual graph

**Requirements for Bases Design:**
- Show high-priority tasks across all projects
- Filter by project/category
- Drill down to details
- Quick navigation back to overview
- Status indicators at each level

---

## Calendar and Task Integration Requirements

### Email Reminders (Old Dropbox Paper Approach)

**What You Had:**
- Email reminders from Dropbox Paper
- Linked directly to specific location in file
- Calendar entries for client work
- Time blocking
- Automatic notifications

**Example Email:**
```
Subject: Reminder: Client Work - Bronwyn Fitzpatrick
Due: Tomorrow at 2:00 PM

[Link takes you directly to client's section in Computer Work file]
```

**What This Provided:**
- ✅ Proactive reminders
- ✅ Direct navigation to context
- ✅ Calendar integration
- ✅ Time blocking
- ✅ Email notifications

### New Approach Requirements

**Need to replicate:**
1. **Calendar Integration**
   - Apple Calendar sync
   - Task due dates
   - Time blocking for client work
   - Recurring tasks

2. **Reminders**
   - Email notifications (or equivalent)
   - Desktop notifications
   - Mobile notifications
   - Advance warning (day before, hour before)

3. **Direct Navigation**
   - Click reminder → open exact note
   - Jump to specific section
   - Context immediately available

4. **Task-Calendar Connection**
   - Tasks with due dates appear in calendar
   - Calendar events link to task notes
   - Bidirectional sync

**Obsidian Capabilities:**
- ✅ Calendar plugin (visual calendar view)
- ✅ Tasks plugin (task management)
- ✅ Reminder plugin (notifications)
- ⚠️ Apple Calendar sync (needs setup)
- ⚠️ Email notifications (may need external tool)

**Potential Solutions:**

**Option 1: Obsidian Native**
- Calendar plugin for visual view
- Tasks plugin for task management
- Reminder plugin for notifications
- Daily notes for time blocking

**Option 2: Hybrid Approach**
- Obsidian for task management
- Apple Calendar for time blocking
- Sync via iCal format
- Fantastical or similar for integration

**Option 3: Automation**
- Obsidian tasks → Apple Calendar via script
- Apple Calendar → Obsidian notes via automation
- Email notifications via Shortcuts/Automator

**To Discuss:**
- Which approach best fits workflow?
- How important are email notifications?
- Mobile access requirements?
- Client work time blocking needs?

---

**Last Updated:** 2025-10-05  
**Screenshots Location:** `System/Documentation/Reference/Old_Workflow_Screenshots/`
