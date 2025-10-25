---
doc_type: task-summary
status: active
project: Consulting
purpose: "All consulting-specific tasks and workflows"
last_updated: 2025-10-25
parent: System/TASKS.md
---

# Consulting Project Tasks

**Purpose:** Consulting-specific tasks and workflows that build on system foundation.

---

## 🎯 IMMEDIATE (This Week)

### Bronwyn Dashboard Workflow
- [ ] Test invoice generation workflow with Bronwyn session
- [ ] Verify email sending via Mail.app integration
- [ ] Confirm invoice status tracking (Created/Sent/Paid checkboxes)
- [ ] Test dashboard as master template for other clients

### Invoice System - Phase 1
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

## 📋 HIGH PRIORITY (Week 2)

### Phase 2: Email Automation

**DEPENDS ON:** System-level Obsidian plugins
- [ ] Install Obsidian Shell Commands plugin
  - Required for dashboard buttons
  - Part of system foundation (System/TASKS.md)
- [ ] Install Obsidian Buttons plugin
  - Required for dashboard buttons
  - Part of system foundation
- [ ] Create button configurations
  - "Generate Invoice" button
  - "Send Quarterly Follow-up" button
  - "Send OS Upgrade Notice" button
- [ ] Build Communications Dashboard
  - Next quarterly follow-ups
  - Pending invoices
  - Recent communications

### Phase 3: Calendar Integration

**DEPENDS ON:** System-level Calendar plugin configuration
- [ ] Research Obsidian Calendar plugin capabilities
  - Calendar plugin already installed, needs configuration
  - Part of system foundation
- [ ] Design calendar sync approach (Apple Calendar ↔ Obsidian)
- [ ] Create appointment scheduling workflow
- [ ] Build reminder system

---

## 📅 MEDIUM PRIORITY (Week 3+)

### Client Expansion
- [ ] Clone Bronwyn dashboard for Tim Boyce
  - Customize for Tim's schedule and timezone
  - Remove Bronwyn-specific content
  - Test workflow
- [ ] Clone Bronwyn dashboard for Elizabeth Calnan
  - Customize for Elizabeth's schedule
  - Remove Bronwyn-specific content
  - Test workflow
- [ ] Establish pattern for new client onboarding

### Advanced Consulting Features
- [ ] Historical Data Mining
  - Extract 2,013 historical invoices from PDFs
  - Use pdfplumber for data extraction
  - Create structured database
  - Build analytics dashboard
- [ ] Windows Compatibility Layer
  - Core logic already portable (Python)
  - Create Windows adapter for email/calendar
  - Test on wife's Windows machine
- [ ] Automated Quarterly Follow-ups
  - Calculate next follow-up dates
  - Generate emails automatically
  - Track responses

### Analytics & Reporting
- [ ] Analyze earnings history
  - Revenue by client
  - Revenue by year
  - Service type breakdown
- [ ] Create consulting analytics dashboard
  - Total billed
  - Outstanding amounts
  - Paid invoices

---

## ✅ COMPLETED

### 2025-10-09 to 2025-10-13 (Bronwyn Workflow)
- [x] Client data organization
  - Restructured client directories
  - Created client_history_complete.md
  - Created work_log_2025.md structure
- [x] Invoice HTML generation
  - Created generate_invoice.py
  - HTML-first approach (browser PDF)
  - Precise styling
  - Tested with multiple clients
- [x] Email template design
  - Invoice email template (modern styling with emoji)
  - Quarterly follow-up template
  - OS upgrade notification template
- [x] Send invoice script
  - Mail.app integration
  - Pre-filled email with signature
  - PDF attachment handling
- [x] Bronwyn dashboard restructuring
  - Reverse chronological order
  - Full year scheduling (11 Monday sessions)
  - Time tracking format for invoicing
  - Timezone info (Slovakia / Sydney)
  - Invoice status tracking (Created/Sent/Paid)
- [x] Dashboard refinements
  - Updated all links
  - Applied Camel Case formatting
  - Organized sessions by client
  - Consistent format across all clients
- [x] File naming consistency
  - Established client-specific naming convention
  - Consolidated invoice scripts

---

## 🚧 BLOCKED

*None currently*

---

## 📝 NOTES

### User Preferences
- Phase 1 → Phase 2 → Phase 3 approach (complete before moving on)
- Always review emails before sending (no auto-send)
- Client .md file = source of truth
- HTML-first for invoices (browser PDF, not pandoc/weasyprint)
- Cross-platform design (Python core + platform adapters)

### Technical Decisions
- **Invoice Format:** HTML with inline CSS → browser print to PDF
- **Email:** AppleScript for Mail.app (macOS), future Windows adapter
- **Calendar:** TBD (research Obsidian Calendar plugin first)
- **PDF Tools:** Browser print (native, reliable) over command-line tools

### Workflow Vision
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

---

## 📊 PROGRESS TRACKING

**Phase 1 (Invoice System):**
- HTML generation: ✅ Complete
- Work log parsing: ⏳ In progress
- Email templates: ✅ Complete (with Mail.app integration)
- AppleScript: ✅ Complete (send_invoice.py)
- End-to-end test: ✅ Complete (with Bronwyn)
- **Overall:** 100% - READY TO EXPAND TO OTHER CLIENTS

**Phase 2 (Email Automation):**
- Plugin installation: ⏳ Pending (System/TASKS.md)
- Button configuration: ⏳ Pending
- Dashboard creation: ⏳ Pending
- **Overall:** 0% complete

**Phase 3 (Calendar Integration):**
- Research: ⏳ Pending
- Design: ⏳ Pending
- Implementation: ⏳ Pending
- **Overall:** 0% complete

---

## 🔗 RELATED FILES

- [INVOICE_WORKFLOW.md](Scripts/INVOICE_WORKFLOW.md) - Complete end-to-end workflow
- [generate_invoice_with_line_items.py](Scripts/generate_invoice_with_line_items.py) - Invoice generation
- [send_invoice.py](Scripts/send_invoice.py) - Email sending
- [Bronwyn_Fitzpatrick.md](Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md) - Master template dashboard

---

## 📂 FILE ORGANIZATION

```
Projects/Consulting/
├── TASKS.md (this file - all consulting tasks)
├── Scripts/
│   ├── generate_invoice_with_line_items.py
│   ├── send_invoice.py
│   ├── platform_utils.py
│   └── INVOICE_WORKFLOW.md
├── Templates/
│   └── invoice_email_template.html
├── Invoices/
│   ├── Outstanding/
│   │   ├── To Send/
│   │   └── Sent/
│   ├── Paid/
│   └── invoice_tracker.md
└── Clients/
    ├── Bronwyn_Fitzpatrick/ (master template)
    ├── Tim_Boyce/
    ├── Elizabeth_Calnan/
    └── [other clients]
```

---

**Last Updated:** 2025-10-25
**Status:** Phase 1 Complete, Ready for Client Expansion
**Next:** Test Bronwyn workflow, then clone/customize for other clients
**Parent:** [System/TASKS.md](../../System/TASKS.md)
