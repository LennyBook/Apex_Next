---
project: Consulting
last_updated: 2025-10-13
priority: high
status: Phase 1 in progress - Bronwyn workflow complete
---

# Consulting Project Tasks

## 🎯 **Overview**

Client management workflow with Obsidian as central dashboard. Focus on invoice generation, email automation, and calendar integration.

**Current Phase:** Phase 1 - Invoice System  
**Next Phase:** Phase 2 - Email Automation  
**Future Phase:** Phase 3 - Calendar Integration

---

## 🔥 **High Priority (This Week)**

### **Phase 1: Invoice System**
- [ ] Parse work_log_2025.md automatically (2-3 hours)
  - Extract billable entries
  - Handle multiple date formats
  - Extract client info from headers
- [ ] Create email template system (1 hour)
  - Invoice email template
  - Quarterly follow-up template
  - OS upgrade notification template
- [ ] Build AppleScript for Mail.app (1 hour)
  - Draft email with attachment
  - Pre-populate recipient, subject, body
  - User reviews before sending
- [ ] Test end-to-end invoice workflow (1 hour)
  - Generate invoice from work log
  - Create HTML invoice
  - Convert to PDF (browser print)
  - Draft email
  - Send after review

---

## 📋 **Medium Priority (Next Week)**

### **Phase 2: Email Automation**

**⚠️ DEPENDS ON:** [[apex_system_tasks]] - Shell Commands and Buttons plugins

- [ ] Install Obsidian Shell Commands plugin
  - **Note:** See [[apex_system_tasks#Obsidian Plugins - Missing Essentials]]
  - Required for all projects, not just consulting
- [ ] Install Obsidian Buttons plugin
  - **Note:** See [[apex_system_tasks#Obsidian Plugins - Missing Essentials]]
  - Required for all projects, not just consulting
- [ ] Create button configurations
  - "Generate Invoice" button
  - "Send Quarterly Follow-up" button
  - "Send OS Upgrade Notice" button
- [ ] Build Communications Dashboard
  - Next quarterly follow-ups
  - Pending invoices
  - Recent communications
  - **Note:** See [[apex_system_tasks#Dashboard Redesign]] for system-wide dashboard work

### **Phase 3: Calendar Integration**

**⚠️ DEPENDS ON:** [[apex_system_tasks]] - Calendar plugin configuration

- [ ] Research Obsidian Calendar plugin capabilities
  - **Note:** Calendar plugin already installed, needs configuration
  - See [[apex_system_tasks#Workflow Integration]]
- [ ] Design calendar sync approach (Apple Calendar ↔ Obsidian)
- [ ] Create appointment scheduling workflow
- [ ] Build reminder system

---

## 📅 **Low Priority (Later)**

### **Historical Data**
- [ ] Extract 2,013 historical invoices from PDFs
  - Use pdfplumber for data extraction
  - Create structured database
  - Build analytics dashboard
- [ ] Analyze earnings history
  - Revenue by client
  - Revenue by year
  - Service type breakdown

### **Advanced Features**
- [ ] Windows compatibility layer
  - Core logic already portable (Python)
  - Create Windows adapter for email/calendar
  - Test on wife's Windows machine
- [ ] Automated quarterly follow-ups
  - Calculate next follow-up dates
  - Generate emails automatically
  - Track responses

---

## ✅ **Completed**

### **2025-10-09 to 2025-10-10 (15-hour session)**
- [x] Client data organization (2025-10-09)
  - Restructured client directories
  - Created client_history_complete.md
  - Created work_log_2025.md structure
- [x] Invoice HTML generation (2025-10-09)
  - Created generate_invoice_v2.py
  - HTML-first approach (browser PDF)
  - Precise styling (sans-serif, spacing, colored links)
  - Tested with Tim Boyce data
- [x] Strategic documentation (2025-10-09)
  - INVOICE_SYSTEM_COMPLETE.md
  - INVOICE_WORKFLOW.md
  - WORKFLOW_STRATEGY.md
  - AUTOMATION_STRATEGY.md
- [x] Email template design (2025-10-09)
  - Invoice email template
  - Quarterly follow-up template
  - OS upgrade notification template

### **2025-10-11**
- [x] Obsidian relationships documentation
  - OBSIDIAN_RELATIONSHIPS_AND_WORKFLOWS.md
  - Wikilinks, frontmatter, dataview explained
  - Voice input recommendations
  - Screenshot + voice workflow for website
- [x] Task management system
  - website_tasks.md created
  - session_start_checklist.md created
  - session_end_checklist.md created
- [x] Enhanced .zshrc session management
  - ss command now includes task files
  - se command includes full protocol
  - Consulting and website focus modes

### **2025-10-13**
- [x] Bronwyn Tasks file restructured (2025-10-13)
  - Moved to reverse chronological order (December → November → October → September...)
  - Added full year scheduling (11 Monday sessions through end of year)
  - Implemented time tracking format for invoice automation
  - Added timezone info (Slovakia / Sydney with DST changes)
  - All section links working (reminders jump to specific weeks)
  - Ongoing Tasks section with internal links
- [x] Dashboard refinements (2025-10-13)
  - Updated all links to match new Tasks file structure
  - Removed redundant text ("Status: Active", "Direct Links")
  - Applied Camel Case to descriptive text
  - Organized Upcoming Sessions by client
  - Organized Monthly Summary by client with headings
  - All clients now have consistent format
  - Links show actual filenames (📝 Bronwyn_Tasks_2025)
- [x] File naming consistency (2025-10-13)
  - Renamed Profile.md → Bronwyn_Profile.md
  - Consolidated invoice scripts (v2 → generate_invoice.py)
  - Established client-specific naming convention
- [x] Tasks File Structure Guide created (2025-10-13)
  - Complete documentation for invoice-ready format
  - Time tracking format specification
  - Before/after session workflow
  - Will be template for other clients

---

## 🚧 **Blocked**

*None currently*

---

## 📝 **Notes**

### **User Preferences:**
- Phase 1 → Phase 2 → Phase 3 approach (complete before moving on)
- Always review emails before sending (no auto-send)
- Client .md file = source of truth
- HTML-first for invoices (browser PDF, not pandoc/weasyprint)
- Cross-platform design (Python core + platform adapters)

### **Technical Decisions:**
- **Invoice Format:** HTML with inline CSS → browser print to PDF
- **Email:** AppleScript for Mail.app (macOS), future Windows adapter
- **Calendar:** TBD (research Obsidian Calendar plugin first)
- **PDF Tools:** Browser print (native, reliable) over command-line tools

### **Workflow Vision:**
```
1. Work with client (log in work_log_2025.md)
2. Click "Generate Invoice" button in Obsidian
3. Review HTML invoice in browser
4. Print to PDF
5. Click "Email Invoice" button
6. Review draft email in Mail.app
7. Send
8. Invoice logged automatically
```

### **Related Documents:**
- [[INVOICE_SYSTEM_COMPLETE]] - Complete implementation plan
- [[INVOICE_WORKFLOW]] - Streamlined workflow
- [[AUTOMATION_STRATEGY]] - Email, calendar, cross-platform
- [[WORKFLOW_STRATEGY]] - File formats, PDF generation
- [[consulting_workflow_context]] - Persistent context for AI

---

## 🔗 **Dependencies**

**Requires:**
- Python 3.x
- Obsidian with plugins (Shell Commands, Buttons, Dataview)
- macOS Mail.app (for Phase 2)
- Apple Calendar (for Phase 3)

**Affects:**
- Client work logs
- Invoice generation
- Email communications
- Calendar scheduling

---

## 📊 **Progress Tracking**

**Phase 1 (Invoice System):**
- HTML generation: ✅ Complete
- Work log parsing: ⏳ In progress (next task)
- Email templates: ✅ Complete
- AppleScript: ⏳ Pending
- End-to-end test: ⏳ Pending
- **Overall:** 40% complete

**Phase 2 (Email Automation):**
- Plugin installation: ⏳ Pending
- Button configuration: ⏳ Pending
- Dashboard creation: ⏳ Pending
- **Overall:** 0% complete

**Phase 3 (Calendar Integration):**
- Research: ⏳ Pending
- Design: ⏳ Pending
- Implementation: ⏳ Pending
- **Overall:** 0% complete

---

**Last Updated:** 2025-10-11 14:02 CEST  
**Status:** Phase 1 in progress, 40% complete  
**Next:** Parse work_log_2025.md automatically
