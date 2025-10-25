---
doc_type: session-context
status: active
session: Consulting Workflow - Bronwyn Dashboard Testing
created: 2025-10-25
purpose: "Focused context for consulting workflow development and Bronwyn dashboard testing"
---

# Consulting Session Context

**Focus:** Bronwyn Dashboard + Invoice Workflow Validation
**Primary Client:** Bronwyn Fitzpatrick
**Rate:** $110 AUD/hour (15-min increments)
**Email:** bronwyn.fitzpatrick@icloud.com
**Session:** Mondays, 6:00 AM Slovakia / 4:00 PM Sydney (from Oct 27)

---

## 📁 File Locations - Quick Reference

### Bronwyn Dashboard & Files
- **Main Dashboard:** `Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md`
- **Profile:** `Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Profile.md`
- **Tasks:** `Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Archived/Bronwyn_Tasks_2025.md`
- **Workflow Guide:** `Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Bronwyn_Workflow_Guide.md`

### Invoice & Scripts
- **Invoice Scripts:** `Users/Len/Projects/Consulting/Scripts/`
  - `generate_invoice.py` - Main invoice generator
  - `generate_invoice_with_line_items.py` - Alternative with line items
  - `send_invoice.py` - Send via Mail.app
- **Invoice Directory:** `Users/Len/Projects/Consulting/Invoices/`
  - `Outstanding/To Send/` - Generated, ready to send
  - `Outstanding/Sent/` - Sent, awaiting payment
  - `Paid/` - Paid invoices
- **Email Template:** `Users/Len/Projects/Consulting/Templates/invoice_email_template.html`

### Task Files
- **ACTIVE_TASKS.md:** `System/Tasks/Active/ACTIVE_TASKS.md`
- **Consulting Tasks:** `Users/Len/Projects/Consulting/TASKS.md`
- **Tasks Dashboard:** `System/Tasks/Active/TASKS_DASHBOARD.md`

---

## 🎯 IMMEDIATE TASKS (In Order)

### 1. Bronwyn Dashboard: Session Entry Points & Links
**Status:** Entry points created, need validation
**Action:**
- [ ] Open Bronwyn_Fitzpatrick.md in Obsidian
- [ ] Click on entry point links:
  - [ACTIVE_TASKS.md](../../../../../../System/Tasks/Active/ACTIVE_TASKS.md)
  - [TASKS_DASHBOARD.md](../../../../../../System/Tasks/Active/TASKS_DASHBOARD.md)
  - [MASTER_DOCUMENTATION_INDEX.md](../../../../../../System/Documentation/MASTER_DOCUMENTATION_INDEX.md)
  - Consulting_Dashboard (wiki-style link)
  - Daylight_Saving_Schedule (wiki-style link)
- [ ] Test Project Action buttons (if available):
  - 📅 Add Future Sessions
  - 📆 Sync Calendar
  - 💰 Invoice
  - ✅ Move Tasks
- [ ] Document which links work, which need fixing

### 2. Invoice Workflow: Complete Testing & Validation

#### Generate Invoice
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts
python3 generate_invoice.py BF20102025  # Bronwyn, 20 Oct 2025
```
- [ ] Verify work_log_2025.md entries are found
- [ ] Check HTML invoice generates correctly
- [ ] Verify styling matches Bronwyn's brand
- [ ] Test PDF generation via browser print

#### Send Invoice
```bash
python3 send_invoice.py BF20102025
```
- [ ] Mail.app opens with pre-filled email
- [ ] PDF attachment is correct
- [ ] Recipient, subject, body are substituted properly
- [ ] Template formatting renders correctly
- [ ] Send completes without error

#### Tracking & Status
- [ ] Dashboard checkbox updates (Created → Sent → Paid)
- [ ] Invoice file moves: To Send → Sent folder
- [ ] Git commits properly track changes
- [ ] Invoice tracker.md updates with status

### 3. Client Expansion: Prepare for Tim & Elizabeth
- [ ] Document dashboard cloning process from Bronwyn
- [ ] Create Tim_Boyce dashboard (customize from Bronwyn template)
- [ ] Create Elizabeth_Calnan dashboard (customize from Bronwyn template)
- [ ] Verify invoicing works for both clients

---

## 🔧 Invoice Script Reference

### generate_invoice.py
**Purpose:** Generate HTML/PDF invoice from work log entries
**Usage:** `python3 generate_invoice.py [CLIENT_CODE] [DATE]`
**Expects:** work_log_2025.md with entries like:
```
### Bronwyn Fitzpatrick (BF)
- 20/10/2025: 2 hours - Weekly session + health admin
```
**Output:**
- `Invoices/Outstanding/To Send/{CLIENT_CODE}{DATE}.html`
- Print to PDF via browser

### send_invoice.py
**Purpose:** Send invoice via Mail.app with pre-filled email
**Usage:** `python3 send_invoice.py [CLIENT_CODE][DATE]`
**Features:**
- Looks up client email from profile
- Loads HTML email template
- Substitutes variables (client name, amount, invoice number)
- Attaches PDF invoice
- Opens Mail.app for review before sending
- Tracks status in dashboard

### Invoice Status Tracking
**Dashboard Checkboxes:**
- [ ] Created - Invoice generated
- [ ] Sent - Email sent to client
- [ ] Paid - Payment received

**File Organization:**
```
Invoices/
├── Outstanding/
│   ├── To Send/     ← Generated, ready to send
│   └── Sent/        ← Sent, awaiting payment
├── Paid/            ← Payment received
└── invoice_tracker.md
```

---

## 📋 Entry Point Links in Bronwyn Dashboard

These are already in the dashboard - verify they work:

| Link | Purpose | File |
|------|---------|------|
| 🎯 ACTIVE_TASKS.md | Current session tasks | System/Tasks/Active/ACTIVE_TASKS.md |
| 📊 TASKS_DASHBOARD.md | All Apex tasks summary | System/Tasks/Active/TASKS_DASHBOARD.md |
| 📚 MASTER_DOCUMENTATION_INDEX.md | All files by category | System/Documentation/MASTER_DOCUMENTATION_INDEX.md |
| 🏠 APEX_NEXT_DASHBOARD.md | Main hub | Users/Len/Projects/Apex_Dashboard.md |

---

## 🚀 Next Steps After Testing

1. **If Bronwyn workflow works:**
   - Clone dashboard for Tim and Elizabeth
   - Update client profiles and contact info
   - Test invoicing for each client
   - Document the cloning process

2. **If issues found:**
   - Update entry point links
   - Fix invoice scripts
   - Update templates
   - Document blockers

3. **System enhancements:**
   - Add Obsidian Buttons plugin for quick actions
   - Set up Shell Commands for automated scripts
   - Create calendar sync workflow
   - Implement quarterly follow-up automation

---

## 💡 Key Files to Keep Open

While working on consulting:
- **ACTIVE_TASKS.md** - Your session checklist
- **Bronwyn_Fitzpatrick.md** - Main dashboard
- **TASKS.md** - Consulting project tasks
- **send_invoice.py** - Invoice script reference
- **Bronwyn_Profile.md** - Client contact info

---

## 🔗 Related Documentation

- [Consulting Project Tasks](../../Users/Len/Projects/Consulting/TASKS.md)
- [Invoice Workflow Complete Guide](../../Users/Len/Projects/Consulting/Scripts/INVOICE_WORKFLOW.md)
- [Session Protocol](./Session_Protocol.md)

---

**Created:** 2025-10-25
**Last Updated:** 2025-10-25
**Status:** Ready for consulting workflow testing
