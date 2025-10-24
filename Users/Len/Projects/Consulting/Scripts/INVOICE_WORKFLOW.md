---
doc_type: reference
topics: [invoicing, workflow, automation, scripts]
status: active
---

# Complete Invoice Workflow

**Overview:** Complete end-to-end invoice creation, sending, and tracking system

---

## 📊 Quick Reference

| Step | Script | Action | Output |
|------|--------|--------|--------|
| 1 | Dashboard button | Click "💰 Invoice" | Terminal dialog |
| 2 | `generate_invoice_with_line_items.py` | Enter session date(s) | HTML + PDF generated |
| 3 | Dashboard button | Click "💌 Send Invoice" | Mail.app opens |
| 4 | `send_invoice.py` | Review & send in Mail.app | Invoice moved to Sent/ |
| 5 | Dashboard checkbox | Check "Sent" | ✅ Marked as sent |
| 6 | Git commit | Commit changes | Tracked in version history |

---

## 🔄 Complete Workflow

### **Phase 1: Generate Invoice**

**When:** After session with client (e.g., after Bronwyn session)

**Dashboard Button:** 💰 Invoice

**Command:**
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts
python3 generate_invoice_with_line_items.py
```

**What Happens:**
1. Script prompts for session date(s)
   - Single invoice: `20/10/2025`
   - Combined invoice: `20/10/2025`, then `27/10/2025`
2. Extracts tasks from Bronwyn_Fitzpatrick.md
3. Generates line items (categorizes tasks by type)
4. Updates dashboard with line items
5. Generates HTML invoice
6. **Converts HTML → PDF** (using Playwright)
7. Opens PDF in Preview
8. Saves to: `/Invoices/Outstanding/To Send/invoice_BF20102025.pdf`

**Files Created:**
```
Outstanding/To Send/
  ├── invoice_BF20102025.html
  └── invoice_BF20102025.pdf  ← Ready to send
```

**Dashboard Updates:**
```
## 📆 Session Date 20/10/2025

**Invoice Line Items:**
- 20/10/2025: End-user Support. Systems configuration. (6.0 hours)
- 20/10/2025: Remote Support. Software updates. (1.0 hours)

**Invoice Status:**
- [x] Created  ← Automatically checked
- [ ] Sent
- [ ] Paid
```

**Next:** Review invoice in Preview, then proceed to Phase 2

---

### **Phase 2: Send Invoice**

**When:** Ready to send invoice to client

**Dashboard Button:** 💌 Send Invoice

**Command:**
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts
python3 send_invoice.py BF20102025
```

**What Happens:**
1. Script finds PDF: `Outstanding/To Send/invoice_BF20102025.pdf`
2. Extracts client name from invoice number (BF → Bronwyn Fitzpatrick)
3. Reads client email from `Bronwyn_Fitzpatrick_Profile.md`
4. Loads email template (`Templates/invoice_email_template.html`)
5. Substitutes variables:
   - `{CLIENT_NAME}` → Bronwyn Fitzpatrick
   - `{INVOICE_NUMBER}` → BF20102025
   - `{INVOICE_DATE}` → 20/10/2025
   - `{AMOUNT}` → $770 AUD (from PDF data)
   - `{HOURS}` → 7.0
6. Opens Mail.app with:
   - **To:** bronwyn.fitzpatrick@icloud.com
   - **Subject:** Invoice BF20102025 - Len Gillespie Consulting Services
   - **Body:** Pre-formatted email with signature
7. Prompts you to drag PDF into attachment area

**Manual Steps in Mail.app:**
1. Drag `invoice_BF20102025.pdf` into email
2. Review email body
3. Click **Send**

**After Sending:**
- Script asks: "✅ Invoice sent? (yes/no)"
- If YES:
  - Moves PDF from `Outstanding/To Send/` → `Outstanding/Sent/`
  - Suggests updating dashboard checkbox
  - Ready to commit to git
- If NO:
  - File stays in `Outstanding/To Send/`
  - Can retry later

**Files After Sending:**
```
Outstanding/
  ├── To Send/
  │   ├── invoice_BF20102025.html  (← stays here)
  │   └── (invoice_BF20102025.pdf moved out)
  ├── Sent/
  │   └── invoice_BF20102025.pdf   (← moved here)
```

---

### **Phase 3: Track Status**

**Dashboard Checkboxes:**

After invoice is sent, update Bronwyn's dashboard:

```markdown
**Invoice Status:**
- [x] Created  ← Checked after generation
- [x] Sent     ← Check here after sending
- [ ] Paid     ← Check when payment received
```

**File Movement Tracking:**

The file location automatically indicates status:
- **Outstanding/To Send/** → Not yet sent
- **Outstanding/Sent/** → Sent, awaiting payment
- **Paid/** → Payment received, archive

**Central Tracker:**

Update `/Invoices/invoice_tracker.md`:

```markdown
| Client | Invoice | Date | Amount | Status | Location |
|--------|---------|------|--------|--------|----------|
| Bronwyn | BF20102025 | 20/10/2025 | $770 | Sent | Outstanding/Sent/ |
```

---

## 📝 Invoice Status Reference

### **"Created" ✅
- **When:** Immediately after `generate_invoice_with_line_items.py` runs
- **Action:** Script automatically checks this
- **Files:** `Outstanding/To Send/invoice_BF20102025.html` + `.pdf`
- **Dashboard:** Check box automatically (or manually)
- **Next:** Run `send_invoice.py` to send

### **"Sent" ✅
- **When:** After `send_invoice.py` runs and you confirm sending
- **Action:** Manually check box in dashboard
- **Files:** PDF moved to `Outstanding/Sent/invoice_BF20102025.pdf`
- **Email:** Sent to client with signature
- **Next:** Wait for payment

### **"Paid" ✅
- **When:** Client confirms payment
- **Action:** Manually check box in dashboard
- **Files:** Move to `Paid/invoice_BF20102025.pdf` (or archive)
- **Tracker:** Update `invoice_tracker.md` with paid date
- **Next:** Invoice complete

---

## 🔧 Script Details

### **`generate_invoice_with_line_items.py`**

**Purpose:** Generate invoice from session work log

**Key Functions:**
- `extract_session_data()` - Read tasks from dashboard
- `generate_line_items_for_session()` - Categorize tasks
- `update_dashboard_line_items()` - Update dashboard
- `InvoiceGenerator.create_invoice()` - Generate HTML
- `html_to_pdf()` - Convert to PDF (from platform_utils.py)

**Output:**
- HTML invoice
- PDF invoice
- Updated dashboard with line items

### **`send_invoice.py`**

**Purpose:** Send invoice via Mail.app with pre-filled email

**Key Functions:**
- `find_invoice()` - Locate PDF file
- `extract_client_from_invoice()` - Parse client from invoice number
- `get_client_email()` - Read email from profile
- `load_email_template()` - Load HTML template
- `open_mail_app_with_invoice()` - Open Mail.app with email
- `move_invoice_to_sent()` - Move PDF to Sent folder
- `update_dashboard_checkbox()` - Suggest dashboard update

**Output:**
- Mail.app open with pre-filled email
- PDF moved to Sent/ (if confirmed)
- Dashboard update suggestion

### **`invoice_email_template.html`**

**Purpose:** Email template with modern styling and signature

**Features:**
- Matches invoice styling (cream background boxes)
- Professional layout with emoji
- Your signature (Len Gillespie)
- Legal notice footer
- Template variables for substitution

**Variables Supported:**
- `{CLIENT_NAME}` - Client name
- `{INVOICE_NUMBER}` - Invoice number
- `{INVOICE_DATE}` - Invoice date
- `{AMOUNT}` - Total amount
- `{HOURS}` - Total hours

---

## 📂 File Organization

**Generated Files Location:**
```
Projects/Consulting/
├── Scripts/
│   ├── generate_invoice_with_line_items.py
│   ├── send_invoice.py
│   ├── platform_utils.py
│   └── INVOICE_WORKFLOW.md (this file)
├── Templates/
│   └── invoice_email_template.html
├── Invoices/
│   ├── Outstanding/
│   │   ├── To Send/
│   │   │   ├── invoice_BF20102025.html
│   │   │   └── invoice_BF20102025.pdf
│   │   └── Sent/
│   │       └── invoice_BF20102025.pdf
│   ├── Paid/
│   │   └── (paid invoices archived here)
│   └── invoice_tracker.md
└── Clients/
    └── Bronwyn_Fitzpatrick/
        ├── Bronwyn_Fitzpatrick.md
        ├── Bronwyn_Fitzpatrick_Profile.md
        └── Invoices/ (client-specific archive)
```

---

## 🚀 Automation Opportunities

**Currently Manual:**
- ⏳ PDF amount/hours extraction (uses hardcoded or prompts)
- ⏳ Email sending (Mail.app attachment is manual)
- ⏳ Payment tracking (manual checkbox update)

**Could Be Automated:**
- 🤖 Auto-move PDF to Paid/ when payment detected
- 🤖 Auto-update invoice_tracker.md
- 🤖 Send payment reminders if unpaid after 30 days
- 🤖 Analytics dashboard (total billed, outstanding, paid)

---

## 📋 Generalization for Other Clients

**To use same system for Tim, Elizabeth, etc:**

1. **Create client profile:** `Tim_Boyce_Profile.md`
   - Include email address
   - Include client info

2. **Create dashboard:** `Tim_Boyce.md`
   - Same structure as Bronwyn's
   - Same checkbox system
   - Same session template

3. **Scripts work for all clients:**
   - `generate_invoice_with_line_items.py` - Modify client name at top
   - `send_invoice.py` - Works for any client (uses invoice number initials)

4. **Invoice numbering:**
   - TB20102025 for Tim Boyce
   - EC13102025 for Elizabeth Calnan
   - JH15102025 for Jennifer Hole

---

## ✅ Workflow Checklist

### **Session Complete → Ready to Invoice**
- [ ] Session notes recorded in dashboard
- [ ] Tasks completed and marked ✅
- [ ] Hours recorded (Together + Standalone)

### **Generate Invoice**
- [ ] Run `generate_invoice_with_line_items.py`
- [ ] Enter session date(s)
- [ ] Review generated PDF
- [ ] Confirm line items correct
- [ ] Check: Dashboard checkbox "Created" ✅

### **Send Invoice**
- [ ] Run `send_invoice.py`
- [ ] Review email in Mail.app
- [ ] Attach PDF to email
- [ ] Review signature and body
- [ ] Click Send
- [ ] Confirm in script: "Invoice sent? Yes"
- [ ] Check: Dashboard checkbox "Sent" ✅

### **Track Payment**
- [ ] Watch for payment from client
- [ ] Check: Dashboard checkbox "Paid" ✅ (when received)
- [ ] Update `invoice_tracker.md`
- [ ] Move PDF to Paid/ folder
- [ ] Commit to git: "Invoice BF20102025 paid"

---

## 🔗 Related Files

- **Email Template:** `Templates/invoice_email_template.html`
- **Client Profile:** `Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick_Profile.md`
- **Client Dashboard:** `Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick.md`
- **Central Tracker:** `Invoices/invoice_tracker.md`
- **Invoice Generator:** `Scripts/generate_invoice_with_line_items.py`
- **PDF Utilities:** `Scripts/platform_utils.py`

---

## 📞 Support

**If invoice not found:**
- Check filename matches format: `{INITIALS}{DDMMYYYY}`
- Verify PDF exists in `Outstanding/To Send/`
- Check client initials correct (e.g., BF = Bronwyn Fitzpatrick)

**If email not filled:**
- Check `Bronwyn_Fitzpatrick_Profile.md` has email
- Or manually enter email when prompted

**If PDF won't generate:**
- Verify Playwright installed: `pip install playwright && playwright install chromium`
- Check HTML file exists
- Try Safari fallback (opens HTML for manual PDF save)

---

**Last Updated:** 24/10/2025
**Status:** Complete and tested with Bronwyn
**Ready for:** Generalization to other clients
