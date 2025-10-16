---
doc_type: tool
topics: ['obsidian', 'bases', 'planning']
audience: both
status: complete
---

# Obsidian Bases - Complete Implementation Plan

**Date:** 12/10/2025 22:05 CEST  
**Purpose:** Comprehensive plan for all Bases setup  
**Status:** Not started - ready to implement

---

## 🎯 **What You Asked About**

> "Please check what tasks you have for obsidian bases and what setup we are meant to be doing for it as you did mention buttons that I could interact with in an earlier chat we had."

**YES - We have a complete plan already documented!**

---

## 📋 **Existing Plans & Tasks**

### **Documents Created:**

1. **`apex_system_tasks.md`** (2025-10-11)
   - Complete Bases implementation tasks
   - Shell Commands + Buttons plugin setup
   - Dashboard redesign with Bases
   - 3-4 hours estimated for Phase 1

2. **`OBSIDIAN_BASES_STRATEGY.md`** (2025-10-02)
   - Complete strategy for Bases implementation
   - Master Projects Base
   - Project-specific Bases (Games, Writing, Consulting)
   - Visual, interactive project management

3. **`BASES_SETUP_GUIDE.md`** (Today - 2025-10-12)
   - Step-by-step setup for Invoice Base
   - Solves your invoice tracking need
   - 20-30 minutes setup time

---

## 🚀 **Complete Bases Implementation Plan**

### **Phase 1: Foundation (3-4 hours)**

#### **1. Enable and Test Bases** (30 min)
- [ ] Enable Bases plugin in Obsidian core plugins
- [ ] Create test Base to understand functionality
- [ ] Test embedding in notes
- [ ] Test inline editing

#### **2. Add Properties to Hub Files** (1 hour)
- [ ] Add frontmatter to all `_Hub.md` files
- [ ] Properties: type, status, priority, progress, last_updated, next_action
- [ ] Files to update:
  - `Projects/Games/Deep_Sea_NN_Wars/_Hub.md`
  - `Projects/Games/Futures_Present_Past/_Hub.md`
  - `Projects/Writing/_Hub.md`
  - `Projects/Consulting/_Hub.md`
  - `Projects/Home/_Hub.md`

#### **3. Create Master Projects Base** (1 hour)
- [ ] File: `Projects/_Projects.base`
- [ ] Filter: All files with `type = "project"`
- [ ] Views:
  - Active Projects
  - Planning
  - On Hold
  - Completed
  - All Projects
- [ ] Properties to display:
  - name, status, type, priority, progress, last_updated, next_action
- [ ] Test embedding in `_Dashboard.md`

#### **4. Create Master Tasks Base** (1 hour)
- [ ] File: `Projects/_Tasks.base`
- [ ] Aggregate ALL tasks across all projects
- [ ] Views:
  - Today
  - This Week
  - High Priority
  - By Project
  - Blocked
- [ ] Properties: description, project, due, priority, status
- [ ] Test embedding in `_Dashboard.md`

---

### **Phase 2: Project-Specific Bases (3-4 hours)**

#### **1. Consulting Base** (1 hour)
- [ ] File: `Projects/Consulting/_Consulting.base`
- [ ] Filter: `path includes "Consulting/"`
- [ ] Views:
  - Active Clients
  - Pending Invoices
  - Quarterly Follow-ups
  - Revenue This Year
- [ ] Properties: client, status, last_session, next_action, revenue_ytd
- [ ] Embed in: `Consulting/_Hub.md`

#### **2. Invoice Base** (30 min) ← **YOUR IMMEDIATE NEED**
- [ ] File: `Projects/Consulting/Invoices/invoice_tracker.md` (convert to Base)
- [ ] Source: `Clients/*/invoices/*.md`
- [ ] Views:
  - Outstanding
  - This Month
  - This Quarter
  - By Client
  - All Invoices
- [ ] Properties: client, invoice_date, amount_due, amount_paid, status, due_date
- [ ] See: `BASES_SETUP_GUIDE.md` for detailed steps

#### **3. Writing Base** (1 hour)
- [ ] File: `Projects/Writing/_Writing.base`
- [ ] Filter: `path includes "Writing/"`
- [ ] Views:
  - Ideas
  - Drafts
  - Ready to Publish
  - Published
  - Books
- [ ] Properties: title, type, status, word_count, published_date, topic
- [ ] Embed in: `Writing/_Hub.md`

#### **4. Games Base** (1 hour)
- [ ] File: `Projects/Games/_Games.base`
- [ ] Filter: `path includes "Games/"`
- [ ] Views:
  - In Development
  - Design Phase
  - Testing
  - Released
- [ ] Properties: game, stage, last_worked, next_milestone, progress
- [ ] Embed in: `Games/_Hub.md`

---

### **Phase 3: Buttons & Automation (4-5 hours)**

#### **1. Install Shell Commands Plugin** (15 min)
- [ ] Install from Community Plugins
- [ ] Configure commands:
  - Generate invoice (Python script)
  - Parse work log (Python script)
  - Create email draft (AppleScript)
  - Export to PDF (browser print)

#### **2. Install Buttons Plugin** (15 min)
- [ ] Install from Community Plugins
- [ ] Create button templates:
  - "Generate Invoice" button
  - "Send Quarterly Follow-up" button
  - "Send OS Upgrade Notice" button
  - "Mark Invoice as Paid" button

#### **3. Configure Dataview for Financial Queries** (30 min)
- [ ] Test queries in `INVOICE_ANALYTICS_DASHBOARD.md`
- [ ] Query billable hours by client
- [ ] Calculate revenue by month/quarter
- [ ] Track outstanding invoices

#### **4. Create Button Configurations** (2 hours)
- [ ] "Generate Invoice" button in client work_log files
  - Runs Python script to extract billable hours
  - Creates invoice from template
  - Opens in browser for review
- [ ] "Email Invoice" button
  - Creates email draft in Mail.app
  - Attaches invoice PDF
  - Pre-fills recipient, subject, body
- [ ] "Mark as Paid" button in invoices
  - Updates status property to "paid"
  - Updates paid_date
  - Refreshes Invoice Base automatically

---

### **Phase 4: Dashboard Redesign (1 hour)**

#### **1. Update Main Dashboard** (1 hour)
- [ ] Replace static project lists with embedded Projects Base
- [ ] Replace task queries with embedded Tasks Base
- [ ] Add "Today's Focus" section
- [ ] Add quick access to project-specific Bases
- [ ] Test interactivity (sorting, filtering, inline editing)

---

### **Phase 5: Workflow Integration (2-3 hours)**

#### **1. Calendar Integration** (1 hour)
- [ ] Configure Calendar plugin for client appointments
- [ ] Link calendar events to client files
- [ ] Create appointment templates
- [ ] Test with sample appointments

#### **2. Template System** (1 hour)
- [ ] Client profile template (based on Bronwyn)
- [ ] Work log template (yearly structure)
- [ ] Article template (AAAG + KTA)
- [ ] Session summary template
- [ ] Hub file template (with proper frontmatter)

#### **3. Communications Dashboard** (1 hour)
- [ ] Track client communications
- [ ] Views: Pending follow-ups, Recent contacts, Scheduled appointments
- [ ] Integrate with calendar
- [ ] Embed in `Consulting/_Hub.md`

---

## 🎯 **Your Immediate Priority (Tomorrow)**

### **Invoice Tracking Base** (30 min)

**Why this first:**
- Solves your immediate need
- Tests Bases functionality with real data
- Proves the concept before bigger implementation

**Steps:**
1. Enable Bases plugin (2 min)
2. Add properties to Tim Boyce invoice (3 min)
3. Create Invoice Base (10 min)
4. Test it works (5 min)
5. Add properties to other invoices (10 min)

**Result:**
- See all invoices in one place
- Filter to Outstanding only
- Click to open any invoice
- Mark as paid inline
- No manual updates needed

**See:** `BASES_SETUP_GUIDE.md` for detailed instructions

---

## 💡 **The Buttons You Asked About**

**Yes - we planned interactive buttons!**

### **Example: "Generate Invoice" Button**

**In client's work_log_2025.md:**
```markdown
## Actions

```button
name Generate Invoice
type command
action Shell command: generate_invoice
```
```

**When clicked:**
1. Runs Python script
2. Extracts billable hours from work log
3. Creates invoice from template
4. Opens in browser
5. Ready to print/email

### **Example: "Mark as Paid" Button**

**In invoice file:**
```markdown
```button
name Mark as Paid
type command
action Update property: status = paid
```
```

**When clicked:**
1. Updates status property
2. Sets paid_date to today
3. Invoice disappears from "Outstanding" view
4. Appears in "Paid" view
5. Updates revenue calculations

### **Example: "Email Invoice" Button**

**In invoice file:**
```markdown
```button
name Email Invoice
type command
action Shell command: email_invoice
```
```

**When clicked:**
1. Runs AppleScript
2. Creates email draft in Mail.app
3. Attaches invoice PDF
4. Pre-fills recipient, subject, body
5. Opens for your review before sending

---

## 📊 **Complete Timeline**

### **Tomorrow (Before Bronwyn Session)**
- **30 min:** Invoice Base setup
- **10 min:** Test Obsidian basic workflow
- **Total: 40 minutes**

### **This Week**
- **3-4 hours:** Phase 1 (Foundation - Master Bases)
- **1 hour:** Consulting Base + Invoice Base (complete)
- **Total: 4-5 hours**

### **Next Week**
- **2-3 hours:** Writing Base + Games Base
- **2 hours:** Buttons + Shell Commands
- **Total: 4-5 hours**

### **Week 3**
- **1 hour:** Dashboard redesign
- **2-3 hours:** Calendar + Templates + Communications
- **Total: 3-4 hours**

### **Total Implementation: 12-15 hours over 3 weeks**

---

## ✅ **What You'll Get**

### **Immediate (Invoice Base):**
- ✅ See all invoices in one place
- ✅ Filter Outstanding/Paid
- ✅ Click to open
- ✅ Mark as paid inline
- ✅ Track revenue

### **Phase 1 (Master Bases):**
- ✅ See all projects at a glance
- ✅ See all tasks aggregated
- ✅ Filter by status, priority, project
- ✅ Visual dashboard
- ✅ Inline editing

### **Phase 2 (Project Bases):**
- ✅ Client tracking (Consulting Base)
- ✅ Article tracking (Writing Base)
- ✅ Game development tracking (Games Base)
- ✅ Project-specific views

### **Phase 3 (Buttons & Automation):**
- ✅ One-click invoice generation
- ✅ One-click email drafting
- ✅ One-click status updates
- ✅ Automated workflows

### **Complete System:**
- ✅ Visual, interactive project management
- ✅ Automated workflows
- ✅ Central command center (Dashboard)
- ✅ No manual updates needed
- ✅ Everything linked and connected

---

## 🔗 **Related Documents**

**Already created:**
- `apex_system_tasks.md` - Complete task list
- `OBSIDIAN_BASES_STRATEGY.md` - Strategy and vision
- `BASES_SETUP_GUIDE.md` - Invoice Base setup (immediate)
- `OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md` - How Obsidian works
- `Obsidian_Configuration_Guide.md` - Current plugin setup

**To be created:**
- Button configuration examples
- Shell command scripts
- Template files
- Dashboard redesign mockup

---

## 📝 **Key Insights**

### **1. We Have a Complete Plan**
- All tasks documented in `apex_system_tasks.md`
- Strategy documented in `OBSIDIAN_BASES_STRATEGY.md`
- Just needs implementation

### **2. Buttons Are Part of Phase 3**
- Shell Commands plugin + Buttons plugin
- One-click actions in Obsidian
- Automated workflows (invoice generation, emails, etc.)

### **3. Start Small, Build Up**
- Tomorrow: Invoice Base (proves concept)
- This week: Master Bases (foundation)
- Next week: Buttons + Automation (power features)

### **4. Everything Benefits Everything**
- Invoice Base teaches you Bases
- Master Bases benefit all projects
- Buttons work across all workflows
- Templates ensure consistency

---

## 🎯 **Tomorrow's Focus**

**Before Bronwyn session (40 min):**

1. **Test Obsidian basic workflow** (10 min)
   - Open her work_log_2025.md
   - Add/edit tasks
   - Verify it works

2. **Setup Invoice Base** (30 min)
   - Follow `BASES_SETUP_GUIDE.md`
   - Enable Bases plugin
   - Add properties to invoices
   - Create Invoice Base
   - Test it works

**Then you'll have:**
- ✅ Obsidian working for client work
- ✅ Central invoice tracking (your immediate need)
- ✅ Understanding of how Bases work
- ✅ Foundation for bigger implementation

---

## 💬 **For Tomorrow's Discussion**

**Questions to clarify:**
1. Priority order for Bases implementation?
2. Which buttons are most valuable first?
3. Any specific workflows to automate?
4. Timeline preferences (aggressive vs gradual)?

**I'll be ready to:**
- Walk through any part of the plan
- Adjust priorities based on your needs
- Start implementation immediately
- Answer questions about Bases/Buttons

---

**Everything is documented and ready to go!** 🚀

**See you tomorrow!**
