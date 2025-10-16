---
doc_type: tool
topics: ['obsidian', 'relationships', 'workflows']
audience: both
status: complete
---

# Obsidian Relationships, Voice Input & Website Workflow

**Date:** 2025-10-11 09:55 CEST  
**Purpose:** Comprehensive guide to file relationships, voice input, and website development workflow

---

## 🔗 **1. Obsidian Relationships - How Links Work**

### **What Happens When You Drag Connections?**

**In Graph View:**
- Dragging connections in Graph View is **visual only** - it doesn't modify files
- It just repositions nodes for better visualization
- No data is added to files

**In Canvas:**
- Canvas is a visual board where you can arrange notes
- Connections you draw are stored in the `.canvas` file (JSON format)
- Original notes remain unchanged
- Canvas file stores: positions, connections, colors, groups

### **How Obsidian Tracks Relationships:**

**1. Wikilinks (Primary Method):**
```markdown
# In file: Tim_Boyce/work_log_2025.md

See [[Tim_Boyce/profile]] for contact details
Related: [[general_approach]] for client management
Invoice: [[Invoices/invoice_10102025Boyce]]
```

**What this does:**
- ✅ Creates bidirectional link (backlink)
- ✅ Shows in Graph View
- ✅ Appears in "Backlinks" panel
- ✅ Searchable and queryable
- ✅ Data stored IN the file itself

**2. Frontmatter (YAML Metadata):**
```markdown
---
client: Tim Boyce
related_to:
  - [[general_approach]]
  - [[earnings_history]]
depends_on:
  - [[profile]]
  - [[client_history_complete]]
tags:
  - consulting
  - active-client
status: active
---

# Work Log 2025
...
```

**What this does:**
- ✅ Structured metadata
- ✅ Queryable with Dataview
- ✅ Can create custom relationships
- ✅ Data stored IN the file itself

**3. Dataview Queries (Dynamic Relationships):**
```markdown
# In: Communications_Dashboard.md

## Clients with Upcoming Follow-ups

```dataview
TABLE next_quarterly, last_contact
FROM "Projects/Consulting/Clients"
WHERE status = "active"
SORT next_quarterly ASC
```
```

**What this does:**
- ✅ Dynamic queries across files
- ✅ No manual linking needed
- ✅ Automatically updates
- ✅ Shows relationships based on metadata

---

## 📊 **Comparison: Old Apex vs Apex_Next**

### **Old Apex (Dependencies in Files):**
```python
# In old Apex files
DEPENDENCIES = [
    'system/config.py',
    'utils/helpers.py',
    'data/client_data.json'
]
```

**Problems:**
- ❌ Hard to maintain
- ❌ Breaks when files move
- ❌ Not human-readable
- ❌ Requires code to parse

### **Apex_Next (Obsidian Approach):**

**Option 1: Wikilinks (Simple, Flexible)**
```markdown
# In: generate_invoice_v2.py.md (documentation)

## Dependencies
- [[work_log_2025]] - Source data
- [[client_history_complete]] - Client info
- [[email_invoice_template]] - Email template
- [[send_email.scpt]] - AppleScript for Mail.app

## Related Scripts
- [[test_invoice_v2]] - Testing
- [[extract_invoice_data]] - Historical data
```

**Option 2: Frontmatter (Structured, Queryable)**
```markdown
---
type: script
language: python
depends_on:
  - work_log_2025.md
  - client_history_complete.md
  - email_invoice_template.txt
related_scripts:
  - test_invoice_v2.py
  - extract_invoice_data.py
affects:
  - Invoices folder
  - Email system
tags:
  - invoice
  - automation
  - production
---

# generate_invoice_v2.py

## Purpose
Generate HTML invoices from work logs...
```

**Option 3: Hybrid (Best of Both)**
```markdown
---
type: script
status: production
tags: [invoice, automation]
---

# generate_invoice_v2.py

## Dependencies
- [[work_log_2025]] - Reads billable entries
- [[client_history_complete]] - Extracts client info
- [[email_invoice_template]] - Email body

## Affects
- Creates files in [[Invoices]] folder
- Triggers [[send_email.scpt]]
- Updates [[Communications_Dashboard]]

## Related
See [[INVOICE_WORKFLOW]] for complete workflow
```

### **Recommendation for Apex_Next:**

**Use Hybrid Approach:**
1. **Frontmatter** for structured metadata (queryable)
2. **Wikilinks** for human-readable relationships
3. **Dataview** for dynamic dashboards

**Benefits:**
- ✅ Human-readable (can see relationships)
- ✅ Machine-queryable (Dataview, AI)
- ✅ Flexible (easy to add/remove)
- ✅ Resilient (Obsidian updates backlinks)
- ✅ Visual (Graph View shows connections)

---

## 🎤 **2. Voice Input Options**

### **Native macOS Options:**

**1. Built-in Dictation (Free)**
- **How:** Press `Fn` key twice (or custom shortcut)
- **Pros:** 
  - ✅ Free
  - ✅ Works everywhere
  - ✅ No setup
- **Cons:**
  - ❌ Limited accuracy
  - ❌ Requires internet
  - ❌ No punctuation control
  - ❌ 60-second limit (can be extended)

**Setup:**
```
System Settings → Keyboard → Dictation
- Enable Dictation
- Choose shortcut (Fn Fn or custom)
- Select language
```

**2. Voice Control (Free, Accessibility)**
- **How:** System Settings → Accessibility → Voice Control
- **Pros:**
  - ✅ Free
  - ✅ Full system control
  - ✅ Custom commands
- **Cons:**
  - ❌ Complex to set up
  - ❌ Can interfere with normal use
  - ❌ Learning curve

---

### **Third-Party Options:**

**1. Whisper (OpenAI) - Local/Free**

**MacWhisper (Recommended):**
- **Cost:** Free (basic), $29 one-time (pro)
- **Pros:**
  - ✅ Runs locally (privacy)
  - ✅ Very accurate
  - ✅ No time limits
  - ✅ Punctuation automatic
  - ✅ Multiple languages
- **Cons:**
  - ❌ One-time purchase for pro features
  - ❌ Requires download

**Install:**
```bash
# Download from: https://goodsnooze.gumroad.com/l/macwhisper
# Or via Homebrew:
brew install --cask macwhisper
```

**2. Whisper Flow (Paid)**
- **Cost:** $15-30/month
- **Pros:**
  - ✅ Very accurate
  - ✅ Fast processing
  - ✅ Custom vocabulary
  - ✅ Integration with apps
- **Cons:**
  - ❌ Subscription
  - ❌ Cloud-based (privacy)

**3. Otter.ai (Paid)**
- **Cost:** Free (limited), $10-30/month
- **Pros:**
  - ✅ Transcription + notes
  - ✅ Speaker identification
  - ✅ Searchable transcripts
- **Cons:**
  - ❌ Cloud-based
  - ❌ Monthly subscription

**4. Dragon (Professional)**
- **Cost:** $150-300 one-time
- **Pros:**
  - ✅ Most accurate
  - ✅ Custom commands
  - ✅ Professional features
- **Cons:**
  - ❌ Expensive
  - ❌ Overkill for most use cases

---

### **Recommendation for Your Use Case:**

**Best Option: MacWhisper Pro ($29 one-time)**

**Why:**
- ✅ Local processing (privacy)
- ✅ Very accurate (uses OpenAI Whisper)
- ✅ One-time cost (no subscription)
- ✅ Works with Cascade/Claude workflow
- ✅ Can export to text files

**Workflow:**
```
1. Record voice note (MacWhisper)
2. Transcribe locally
3. Copy text
4. Paste into Cascade/Claude
5. AI processes request
```

**Alternative: Built-in Dictation (Free)**
- Good enough for short inputs
- Already installed
- Try this first before buying

---

## 📸 **3. Screenshot + Voice Workflow for Website**

### **Your Vision:**
```
1. Take screenshot of website page
2. Annotate screenshot (arrows, notes)
3. Record voice description
4. Share with AI
5. AI generates CSS or Divi instructions
```

### **Implementation:**

**Step 1: Screenshot + Annotation**

**Native macOS:**
- **Screenshot:** `⌘+Shift+4` (select area) or `⌘+Shift+5` (options)
- **Annotation:** 
  - Take screenshot
  - Click thumbnail (bottom right)
  - Use markup tools (arrows, text, shapes)
  - Save

**Better Option: CleanShot X (Recommended)**
- **Cost:** $29 one-time or $8/month
- **Features:**
  - ✅ Better annotation tools
  - ✅ Scrolling capture (full page)
  - ✅ Quick annotation
  - ✅ Cloud upload
  - ✅ OCR (text recognition)

**Step 2: Voice Description**

**Using MacWhisper:**
```
1. Take annotated screenshot
2. Record voice: "I want to change the header color to blue, 
   make the font larger, and add spacing between sections"
3. Transcribe
4. Combine screenshot + text
```

**Step 3: Share with AI**

**In Cascade (This Chat):**
```
1. Upload screenshot
2. Paste transcribed voice note
3. AI analyzes both
4. AI generates CSS or Divi instructions
```

**Example:**
```
[Upload screenshot of website header]

Voice transcription:
"I want to change the header background to a gradient from 
#1a1a1a to #2d2d2d, increase the logo size by 20%, and add 
a subtle shadow under the navigation menu."

AI Response:
"I can see your current header. Here's the custom CSS for Divi..."
```

---

### **Complete Website Workflow:**

**Phase 1: Design Change Request**
```
1. Screenshot current page (⌘+Shift+4)
2. Annotate (arrows, notes, highlights)
3. Record voice description (MacWhisper)
4. Upload to Cascade with transcription
```

**Phase 2: AI Analysis**
```
AI reads:
- Screenshot (visual context)
- Annotations (specific areas)
- Voice transcription (intent)
- Divi knowledge (if available)
```

**Phase 3: AI Response**
```
Option A: Divi Native
"In Divi, go to:
1. Theme Builder → Header
2. Section Settings → Background
3. Select Gradient..."

Option B: Custom CSS
"Add this to Divi → Theme Options → Custom CSS:
.header {
    background: linear-gradient(#1a1a1a, #2d2d2d);
    ...
}"

Option C: Hybrid
"Use Divi for X, but add custom CSS for Y because..."
```

**Phase 4: Implementation**
```
1. Follow Divi instructions OR
2. Add custom CSS to theme
3. Test in browser
4. Take new screenshot
5. Share with AI for verification
```

---

## 🌐 **4. Divi Knowledge & Instructions**

### **What I Know About Divi:**

**Divi Basics:**
- WordPress theme by Elegant Themes
- Visual page builder
- Drag-and-drop interface
- Modular sections/rows/modules
- Custom CSS support
- Theme Builder for global elements

**Divi Structure:**
```
Page
├── Sections (full-width containers)
│   ├── Rows (columns)
│   │   └── Modules (content blocks)
│   │       - Text, Image, Button, etc.
```

**Common Customizations:**
1. **Theme Options** - Global settings
2. **Theme Builder** - Headers, footers, templates
3. **Module Settings** - Individual element styling
4. **Custom CSS** - Advanced styling

### **What I Can Help With:**

**1. Divi-Native Solutions:**
- Guide you through Divi interface
- Explain which settings to use
- Recommend best approach

**2. Custom CSS:**
- Generate CSS for Divi elements
- Target specific Divi classes
- Override Divi defaults

**3. Hybrid Approach:**
- Use Divi for structure
- CSS for fine-tuning
- Best of both worlds

### **Example Workflow:**

**Your Request:**
```
[Screenshot of blog page]
Voice: "I want the featured image to be circular with a border,
and the post title to use a custom font"
```

**My Response:**
```
Option 1: Divi Native
1. Edit Post Module
2. Design → Image → Border Radius: 50%
3. Design → Border → Width: 3px, Color: #333
4. Title Text → Font: [Your Custom Font]

Option 2: Custom CSS (if Divi doesn't support)
.et_pb_post .et_pb_image {
    border-radius: 50%;
    border: 3px solid #333;
}
.et_pb_post h2 {
    font-family: 'Your Custom Font', sans-serif;
}

Recommendation: Use Divi for border radius, CSS for custom font
(easier to maintain)
```

---

## 📋 **5. Task Management & Context System**

### **Current Issue:**
- Need clear system for AI to check documentation
- Need to know where to add context
- Need to track tasks per project

### **Proposed Solution:**

**Create Standard Prompt for AI Sessions:**

**File:** `/System/Prompts/session_start_checklist.md`

```markdown
# Session Start Checklist

When starting a new session, AI should:

## 1. Check Context Documents
- [ ] Read `/System/Prompts/consulting_workflow_context.md`
- [ ] Read `/System/Session_History/[latest]/context_for_next_session.md`
- [ ] Check project-specific context (if applicable)

## 2. Review Active Tasks
- [ ] Read `/System/Tasks/[project]_tasks.md`
- [ ] Check for overdue items
- [ ] Identify priorities

## 3. Check Documentation
- [ ] Review relevant guides in `/System/Documentation/`
- [ ] Check for recent updates
- [ ] Note any gaps

## 4. Understand Current State
- [ ] What was last worked on?
- [ ] What's the next priority?
- [ ] Are there any blockers?

## 5. Confirm with User
- [ ] Summarize understanding
- [ ] Ask for clarification
- [ ] Propose next steps
```

**File:** `/System/Prompts/session_end_checklist.md`

```markdown
# Session End Checklist

Before ending session, AI should:

## 1. Update Tasks
- [ ] Mark completed tasks
- [ ] Add new tasks discovered
- [ ] Update priorities
- [ ] Set due dates

## 2. Update Context
- [ ] Create/update `context_for_next_session.md`
- [ ] Document key decisions
- [ ] Note any blockers
- [ ] List questions for user

## 3. Update Documentation
- [ ] Add new guides if needed
- [ ] Update existing docs
- [ ] Document new workflows
- [ ] Add code examples

## 4. Commit Changes
- [ ] Git add all changes
- [ ] Write descriptive commit message
- [ ] Confirm commit successful

## 5. Create Summary
- [ ] What was accomplished?
- [ ] What's next?
- [ ] Any questions?
- [ ] Estimated time for next tasks
```

---

### **Task File Structure:**

**Per-Project Task Files:**

**File:** `/System/Tasks/consulting_tasks.md`
```markdown
---
project: Consulting
last_updated: 2025-10-11
priority: high
---

# Consulting Project Tasks

## 🔥 High Priority (This Week)
- [ ] Parse work_log_2025.md automatically (2-3 hours)
- [ ] Create email template system (1 hour)
- [ ] Build AppleScript for Mail.app (1 hour)
- [ ] Test end-to-end invoice workflow (1 hour)

## 📋 Medium Priority (Next Week)
- [ ] Install Obsidian Shell Commands plugin
- [ ] Install Obsidian Buttons plugin
- [ ] Create button configurations
- [ ] Build Communications Dashboard

## 📅 Low Priority (Later)
- [ ] Extract 2,013 historical invoices
- [ ] Build analytics dashboard
- [ ] Windows compatibility layer

## ✅ Completed
- [x] Client data organization (2025-10-09)
- [x] Invoice HTML generation (2025-10-09)
- [x] Strategic documentation (2025-10-09)

## 🚧 Blocked
- None currently

## 📝 Notes
- User prefers Phase 1 → Phase 2 → Phase 3 approach
- Always review emails before sending
- Client .md file = source of truth
```

**File:** `/System/Tasks/website_tasks.md`
```markdown
---
project: Website
platform: Divi
site: lengillespie.com / topicaltopics.com
last_updated: 2025-10-11
---

# Website Development Tasks

## 🎨 Design Changes
- [ ] Header gradient background
- [ ] Logo size increase
- [ ] Navigation menu shadow
- [ ] Featured image circular border
- [ ] Custom font for post titles

## 📝 Content
- [ ] Article workflow setup
- [ ] X post extraction system
- [ ] Discussion prompts generation

## 🔧 Technical
- [ ] Custom CSS organization
- [ ] Divi child theme setup
- [ ] Performance optimization

## 📚 Learning
- [ ] Divi Theme Builder
- [ ] Custom CSS in Divi
- [ ] Responsive design

## ✅ Completed
- None yet

## 📝 Notes
- User wants screenshot + voice workflow
- Prefer Divi native when possible
- Custom CSS for advanced features
```

---

### **AI Prompt for Task Management:**

**File:** `/System/Prompts/task_management_prompt.md`

```markdown
# Task Management Prompt

When user mentions a task or request:

## 1. Identify Task Type
- Is it a new task?
- Is it updating an existing task?
- Is it completing a task?

## 2. Determine Project
- Consulting?
- Website?
- Game development?
- Writing?
- System maintenance?

## 3. Add to Appropriate File
- Open `/System/Tasks/[project]_tasks.md`
- Add task to correct priority section
- Include:
  - Clear description
  - Estimated time
  - Dependencies
  - Related files

## 4. Update Context
- Add to `context_for_next_session.md`
- Link related documentation
- Note any decisions made

## 5. Confirm with User
- "I've added this task to [project]_tasks.md"
- "Priority: [high/medium/low]"
- "Estimated time: [X hours]"
- "Dependencies: [list]"
```

---

## 🎯 **Immediate Action Items**

### **For You:**

**1. Voice Input Setup (30 min)**
```
Option A: Try built-in dictation first (free)
- System Settings → Keyboard → Dictation
- Test with Cascade

Option B: Install MacWhisper ($29 one-time)
- Download from website
- Test transcription quality
- Integrate with workflow
```

**2. Screenshot Workflow (15 min)**
```
Option A: Use native tools (free)
- Practice ⌘+Shift+4 → annotate
- Test uploading to Cascade

Option B: Install CleanShot X (trial)
- Test scrolling capture
- Try annotation tools
```

**3. Website Task Documentation (30 min)**
```
- Create `/System/Tasks/website_tasks.md`
- List all desired changes
- Take screenshots of current state
- Prioritize tasks
```

### **For Me (AI):**

**1. Create Task Management System**
- Create session start/end checklists
- Create task files for each project
- Create task management prompt

**2. Check for Existing Website Tasks**
- Search all documentation
- Extract website-related items
- Consolidate into website_tasks.md

**3. Learn More About Divi**
- Research Divi structure
- Understand common customizations
- Prepare to provide instructions

---

## 📊 **Summary**

### **Obsidian Relationships:**
- ✅ Use Wikilinks for human-readable connections
- ✅ Use Frontmatter for structured metadata
- ✅ Use Dataview for dynamic queries
- ✅ Hybrid approach best for Apex_Next

### **Voice Input:**
- ✅ Try built-in dictation first (free)
- ✅ MacWhisper recommended ($29 one-time)
- ✅ Integrates with Cascade workflow

### **Website Workflow:**
- ✅ Screenshot + annotate + voice description
- ✅ Upload to Cascade for analysis
- ✅ AI generates Divi instructions or CSS
- ✅ Implement and verify

### **Task Management:**
- ✅ Create per-project task files
- ✅ Use session start/end checklists
- ✅ AI checks documentation automatically
- ✅ Clear system for context preservation

---

**Next Steps:**
1. Set up voice input (try built-in first)
2. Test screenshot workflow
3. Create website_tasks.md
4. I'll create task management system
5. I'll search for existing website tasks

**Ready to proceed?** 🚀
