---
doc_type: system-design
purpose: "Simplified invoice workflow: file movements + dashboard tracking + JSON extraction"
last_updated: 2025-10-25
---

# Invoice Workflow - Simplified & Corrected

## Core Principle: File Location = Status

**You don't need complex tracking. The file location tells you everything:**

```
Outstanding/To Send/       = Generated, not sent yet
Outstanding/Sent/          = Sent to client, awaiting payment
Paid/YYYY/                 = Client paid, invoice archived
```

---

## Complete Workflow (Bronwyn Example)

### Step 1: Generate Invoice (Automated Script)
```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts
python3 generate_invoice_with_line_items.py

Input:  Bronwyn_Fitzpatrick.md dashboard
Output:
  - Outstanding/To Send/BF_20102025.html  (template for review)
  - Outstanding/To Send/BF_20102025.pdf   (ready to email)
```

**What happens:**
1. Extract session from dashboard (date, hours, tasks)
2. Categorize tasks via `task_to_category_mapping.py`
3. Generate HTML invoice
4. Convert HTML → PDF (Playwright)
5. Open PDF in Preview
6. Both files in Outstanding/To Send/

**Dashboard update (manual by you):**
- [ ] Created → [x] Created

---

### Step 2: Send Invoice (Semi-Automated Script)
```bash
python3 send_invoice.py BF_20102025

Process:
1. Look up client email from Bronwyn_Profile.md
2. Open Mail.app with pre-filled email:
   - To: bronwyn.fitzpatrick@icloud.com
   - Subject: Invoice BF_20102025 - Len Gillespie Consulting Services
   - Body: Professional greeting + invoice details
3. Print instructions: "Drag PDF from Finder into email"

YOU:
1. Drag BF_20102025.pdf into email
2. Review subject/body/recipient
3. Click Send in Mail.app
4. Confirm in terminal: "Invoice sent? (yes/no):"

Script:
1. Moves: Outstanding/To Send/BF_20102025.pdf → Outstanding/Sent/
2. Leaves: Outstanding/To Send/BF_20102025.html (stays there)
```

**Dashboard update (manual by you):**
- [x] Created
- [ ] Sent → [x] Sent

**File status:**
- Outstanding/To Send/BF_20102025.html   ← Stays here
- Outstanding/Sent/BF_20102025.pdf       ← Moved here

---

### Step 3: Payment Received (Manual File Move)
```
When Bronwyn pays:

1. You manually move:
   Outstanding/Sent/BF_20102025.pdf → Paid/2025/BF_20102025.pdf

2. You update dashboard:
   [ ] Paid → [x] Paid

Done. Invoice is archived.
```

---

## File Structure (Clean & Simple)

```
Invoices/
├── Outstanding/
│   ├── To Send/
│   │   ├── BF_20102025.html        ← Generated invoices (both formats)
│   │   ├── BF_20102025.pdf
│   │   ├── BF_13102025.html
│   │   ├── BF_13102025.pdf
│   │   └── BF_08102025.html         ← Oct 6-8 invoice (not sent yet)
│   │
│   └── Sent/
│       ├── BF_20102025.pdf         ← Sent to client (no HTML)
│       └── BF_13102025.pdf         ← Sent to client (no HTML)
│
└── Paid/
    ├── 2024/
    │   ├── BF_01042024.pdf
    │   └── TB_10022024.pdf
    └── 2025/
        ├── BF_01042025.pdf         ← Client paid, final archive
        ├── EC_30072025.pdf
        └── TB_02052025.pdf
```

**Key Notes:**
- HTML files only in To Send/ (for review/testing)
- Sent/ contains ONLY PDFs (what was actually emailed)
- Paid/ contains ONLY PDFs (final records)
- Filename format: `{ClientInitials}_{DDMMYYYY}.{html|pdf}`

---

## Dashboard Tracking (Simple Checkboxes)

**In each client dashboard (Bronwyn_Fitzpatrick.md):**

```markdown
#### 📆 Monday 20 Oct 2025

**Session Times:**
- Together: 06:00-12:00 (6 hrs)
- Standalone: 13:00-14:00 (1 hr)
- Total: 7.0 hours

**Invoice Status:**
- [x] Created    ← You check when invoice is generated
- [x] Sent       ← You check when you send it
- [ ] Paid       ← You check when payment received

**Invoice Details:**
- Invoice Number: BF_20102025
- Amount: $770.00
- Line Items: End-user Support. Systems configuration. (7.0 hours)
```

**Process:**
1. Generate script creates HTML + PDF
2. You check: [x] Created
3. You send via script
4. You check: [x] Sent
5. Client pays (you know externally)
6. You check: [x] Paid
7. You move file to Paid/2025/

---

## No Other Tracking Needed

❌ **Remove or pause:**
- OUTSTANDING_INVOICES.md - Keep simple notes only, not live tracking
- invoice_tracker.md - Not needed until Obsidian Bases setup

✅ **Use:**
- Dashboard checkboxes - Primary, you control them
- File locations - Status is implicit in folder location

---

## Script Locations

**Invoice Generation:**
- Location: `/Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts/generate_invoice_with_line_items.py`
- Creates: HTML + PDF in Outstanding/To Send/

**Email Sending:**
- Location: `/Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts/send_invoice.py`
- Moves: PDF Outstanding/To Send/ → Outstanding/Sent/

**Supporting Scripts:**
- `task_to_category_mapping.py` - Categorize tasks
- `platform_utils.py` - PDF generation (Playwright)
- `read_client_profile.py` - Get client email

---

## Email Template (Enhancement Needed)

**Current:** Basic subject + body
**Should be:**
```
To: [Auto-lookup from Bronwyn_Profile.md]
Subject: Invoice {InvoiceNumber} - Len Gillespie Consulting Services

Dear {ClientName},

Please find attached invoice {InvoiceNumber} for consulting services provided.

Invoice Date: {Date}
Amount Due: ${Amount}
Due Date: {DueDate}

Payment details: [Your payment info from profile]

Thank you for your business!

Best regards,
Len Gillespie
[Contact info from profile]
```

**What's needed:**
1. Query Bronwyn_Profile.md for:
   - Full name
   - Email (already done)
   - Payment instructions
   - Custom greeting (if exists)

---

## Data Extraction for Obsidian (Future)

### Option A: Extract from existing PDFs (Paid folder)
**Script:** `extract_invoice_data.py` (already exists)
- Input: PDF files from Paid/2025/
- Output: CSV with structured invoice data
- Fields: date, client, invoice_number, hours, amount, services, status

```bash
python3 extract_invoice_data.py '/Users/len/Apex_Next/Users/Len/Projects/Consulting/Invoices/Paid/2025' 2025_invoices.csv
```

### Option B: RTF to JSON (if using Acrobat)
**Process:**
1. Use Acrobat to bind year of PDFs
2. Export as RTF
3. **Script needed:** RTF → JSON converter

**Status:** RTF converter script is MISSING
- Not found in current setup
- May have been deleted with git issues
- Options:
  - Search old /Users/len/Apex folder
  - Create new one (not complex)

### Option C: JSON from invoices
**Goal:** Create queryable JSON for Obsidian Bases
```json
{
  "year": 2025,
  "invoices": [
    {
      "invoice_number": "BF_20102025",
      "client": "Bronwyn Fitzpatrick",
      "date": "2025-10-20",
      "amount": 770.00,
      "hours": 7.0,
      "categories": ["End-user Support", "Systems configuration"],
      "status": "sent",
      "sent_date": "2025-10-25",
      "paid_date": null,
      "due_date": "2025-11-24"
    }
  ]
}
```

---

## For New Clients (Tim, Elizabeth)

**Dashboard Template:**

```markdown
# Tim Boyce - Consulting Dashboard

## Session History

### 📆 Monday 10 Oct 2025

**Session Times:**
- Together: [Start-End]
- Standalone: [Start-End]

**Tasks Completed:**
- [ ] Task 1
- [ ] Task 2

**Invoice Details:**
- Invoice Number: TB_DDMMYYYY
- Amount: $XXX.XX
- Line Items: [Categories]. [Categories]. (X.X hours)

**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid
```

**Same workflow applies:**
1. Generate → Outstanding/To Send/TB_DDMMYYYY.{html,pdf}
2. Send → Outstanding/Sent/TB_DDMMYYYY.pdf
3. Payment → Paid/2025/TB_DDMMYYYY.pdf

---

## Summary

**You don't need complex tracking. You have:**

1. ✅ **Dashboard checkboxes** - You mark when you do actions
2. ✅ **File locations** - Status implicit in folder
3. ✅ **Scripts** - Automate generation + sending + file movement
4. ⏳ **Email template** - Enhance to query profile
5. ⏳ **Data extraction** - For Obsidian Bases (later)

**No need for:**
- ❌ Central tracking files (OUTSTANDING_INVOICES.md is optional note-keeping)
- ❌ Complex status database
- ❌ Sync between multiple tracking systems

**File location tells you everything you need to know.**

---

**Status:** Ready to implement
