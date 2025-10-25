---
doc_type: testing-plan
status: active
purpose: "Immediate testing plan for Bronwyn invoice workflow"
---

# Immediate Testing Plan - Bronwyn Dashboard

## Current Reality

**The Bronwyn_Fitzpatrick.md dashboard IS the task file AND the billing log.**

It contains:
- Past sessions (13 Oct, 20 Oct, etc.) with hours, descriptions
- Invoice tracking checkboxes (Created/Sent/Paid)
- Upcoming sessions

## What We're Testing

### 1. Entry Points (DONE ✓)
- Markdown links at top of dashboard work

### 2. Invoice Generation (NEXT)

**Goal:** Generate invoices from past sessions data
**Data source:** Bronwyn_Fitzpatrick.md (lines 124-147 for Oct 13 & 20)
**Sessions to invoice:**
- Oct 13: 5.75 + 1.0 = 6.75 hours
- Oct 20: 6.0 + 1.0 = 7.0 hours
- Oct 6: 5.25 + 0.25 = 5.50 hours
- Oct 3: 6.75 hours

**Process:**
1. Run: `python3 /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts/generate_invoice.py`
2. Script reads sessions from Bronwyn_Fitzpatrick.md
3. Creates HTML invoice in `Invoices/Outstanding/To Send/BF20102025.html`
4. Mark in dashboard: "Invoice: Created" ✅
5. Manually print to PDF via browser

**Questions to answer:**
- Does script find sessions in dashboard file?
- Does HTML invoice render correctly?
- Can we print to PDF successfully?
- What's the invoice number format?

### 3. Email Sending (AFTER GENERATION)

**Goal:** Send invoice via Mail.app
**Process:**
1. Run: `python3 /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts/send_invoice.py BF20102025`
2. Script finds PDF invoice
3. Mail.app opens with:
   - To: bronwyn.fitzpatrick@icloud.com (from profile)
   - Subject: Invoice BF20102025
   - Body: HTML email template with variable substitution
   - Attachment: PDF invoice
4. Review email, then send
5. Mark in dashboard: "Invoice: Sent" ✅
6. Script moves PDF to `Invoices/Outstanding/Sent/`

**Questions to answer:**
- Does Mail.app open with correct email?
- Are variables substituted (name, amount, date)?
- Does attachment work?
- Does file move correctly after sending?

### 4. Past Session Tracking Update

**Goal:** Update historical sessions with invoice status

**Current status in dashboard:**
```
Oct 20 - Invoice: Not Created
Oct 13 - Invoice: Not Created
Oct 6  - Invoice: Created (Combined with 08/10)
Oct 3  - Invoice: Created
```

**Action:** Update these to show Created/Sent/Paid status

**Oct 13 Session (lines 124-147):**
- Current: "Not Created"
- Change to: Create, send, mark "Sent"
- Status: (dates for Created, Sent, date Paid when received)

**Oct 20 Session (lines 124-147):**
- Current: "Not Created"
- Change to: Create, send, mark "Sent"
- Status: Track same way

### 5. Future Sessions Button

**Goal:** Test "Add Future Sessions" button
**Current state:** Not configured in Shell Commands yet
**Test when:** After buttons are set up in Obsidian
**Expected:** Adds 3 more Monday sessions to the future

---

## Test Sequence

### Phase 1: Invoice Generation (This Session)
- [ ] Run generate_invoice.py directly with sample data
- [ ] Check if it pulls sessions from Bronwyn_Fitzpatrick.md
- [ ] Verify HTML output
- [ ] Print test PDF
- [ ] Update Oct 13 invoice status: mark "Created" ✅

### Phase 2: Email Sending (This Session if Phase 1 works)
- [ ] Run send_invoice.py with generated PDF
- [ ] Verify Mail.app opens with correct email
- [ ] Send test email to yourself first (optional)
- [ ] Verify file moved to Sent/ folder
- [ ] Update Oct 13 invoice status: mark "Sent" ✅

### Phase 3: Button Configuration (Next session)
- [ ] Configure Shell Commands for each button
- [ ] Test buttons from Obsidian
- [ ] Verify "Add Future Sessions" works

---

## Files to Keep Open

- **Bronwyn_Fitzpatrick.md** - Dashboard/task file
- **generate_invoice.py** - Invoice generation script
- **send_invoice.py** - Email sending script
- **Invoice email template** - Check formatting

---

## Success Criteria

✅ Phase 1: Invoice PDF generated from dashboard session data
✅ Phase 2: Email sent to client with PDF attachment
✅ Phase 3: Buttons work from Obsidian
✅ Phase 4: Dashboard status tracks (Created → Sent → Paid)

---

**Status:** Ready for testing
**Next action:** Run generate_invoice.py with Bronwyn data
