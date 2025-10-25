---
doc_type: reference
purpose: "Consulting scripts folder structure and usage"
---

# Consulting Scripts - Production Invoice Workflow

## 📁 Folder Structure

```
Scripts/
├── generate_invoice_with_line_items.py  # ⭐ MAIN SCRIPT - Complete workflow
├── send_invoice.py                      # ⭐ Email invoices via Mail.app
├── move_completed_tasks.py              # Session management
├── complete_session.py                  # Session completion workflow
│
├── Core Libraries (in main Scripts/ folder):
│   ├── generate_invoice.py              # Invoice HTML generator
│   ├── platform_utils.py                # HTML→PDF (Playwright), file ops
│   ├── read_client_profile.py           # Extract client email
│   ├── task_to_category_mapping.py      # Extract/categorize tasks
│   └── generate_line_items.py           # Format line items
│
├── .archive/                            # Old test/one-off scripts
│   ├── 20+ test Python scripts
│   ├── 50+ test HTML invoices
│   └── 80+ total archived files
│
├── utils/ (empty, deprecated)           # Previously used folder - ignore
│
└── README.md (this file)
```

## ⭐ Production Workflow

### Main Script: generate_invoice_with_line_items.py

**Purpose:** Complete invoice workflow - extract sessions, generate HTML/PDF, open for review

**Usage:**
```bash
python3 generate_invoice_with_line_items.py
```

**Interactive Process:**
1. Asks for session date (DD/MM/YYYY or DD/MM)
2. Shows extracted line items from dashboard
3. Generates invoice HTML
4. **Automatically converts HTML → PDF using Playwright**
5. Opens PDF in Preview for review
6. Prompts for next action

**Key Workflow:**
```
Input: Session date from Bronwyn_Fitzpatrick.md
  ↓
Extract: Tasks from session section
  ↓
Categorize: Tasks into service categories
  ↓
Generate: HTML invoice
  ↓
Convert: HTML → PDF (Playwright browser automation)
  ↓
Output: BF_DDMMYYYY.html + BF_DDMMYYYY.pdf in Outstanding/To Send/
  ↓
Display: Opens PDF in Preview
```

**What Actually Happens:**
- `generate_invoice_with_line_items.py` reads the Bronwyn dashboard
- `task_to_category_mapping.py` extracts completed tasks from the session
- `generate_invoice.py` creates the HTML template
- `platform_utils.html_to_pdf()` uses Playwright to convert HTML→PDF automatically
- `platform_utils.open_file()` opens the PDF in Preview

**Files Created:**
- `BF_DDMMYYYY.html` → Outstanding/To Send/
- `BF_DDMMYYYY.pdf` → Outstanding/To Send/

### Email: send_invoice.py

**Purpose:** Send invoice to client via Mail.app

**Usage:**
```bash
python3 send_invoice.py BF_20102025
```

**Process:**
1. Finds PDF in Outstanding/To Send/
2. Extracts client name from invoice number (BF → Bronwyn Fitzpatrick)
3. Reads client email from Bronwyn_Profile.md
4. Opens Mail.app with:
   - Pre-filled "To:" field (client email)
   - Pre-filled "Subject:" line
   - Pre-filled email body
5. Prints instructions: "Drag PDF into email attachment area"
6. **User manually drags PDF** into email, reviews, sends
7. After confirmation, moves PDF to Outstanding/Sent/

**Manual Steps You Perform:**
1. Run script (Mail.app opens)
2. Drag PDF from Finder into Mail.app email
3. Review subject, body, recipient
4. Click Send in Mail.app
5. Answer "Invoice sent? (yes/no):" in terminal

**Why Manual Attachment?**
- AppleScript can't reliably automate Mail.app attachment
- Allows you to review before sending (prevents mistakes)
- Better UX than fully automated system

### Session Management: move_completed_tasks.py & complete_session.py

**move_completed_tasks.py** - Move uncompleted tasks to next session
**complete_session.py** - Mark session as complete

**Status:** ⏳ Verify compatibility with current Bronwyn_Fitzpatrick.md format

## 🛠️ Utility Scripts (Now in Scripts/ Root)

These are imported by the production scripts:

- **platform_utils.py** - Cross-platform utilities
  - `html_to_pdf(html_file, pdf_file)` - Convert HTML→PDF using Playwright
  - `open_file(file_path)` - Open file with default app (macOS)
  - `open_file_with_app(file_path, app_name)` - Open with specific app

- **read_client_profile.py** - Client data extraction
  - Extract email from client profile files
  - Lookup client by name or initials

- **task_to_category_mapping.py** - Task extraction
  - Parse Bronwyn_Fitzpatrick.md sessions
  - Extract completed tasks
  - Categorize by service type

- **generate_line_items.py** - Invoice line item formatting
  - Convert tasks to line items
  - Calculate hours per category
  - Format for invoice display

## 📦 Archive

**Location:** `.archive/` folder
**Contents:** 80+ files including:
- Old versions of generate_invoice_with_line_items.py
- Test HTML invoices (invoice_*.html)
- Deprecated scripts

**These are for reference only - not used in production.**

## 🔄 ACTUAL Invoice Workflow (Not Manual Print)

**Updated 25/10/2025 - This is the REAL workflow:**

```
Step 1: Generate Invoice (AUTOMATED)
  Command: python3 generate_invoice_with_line_items.py
  - Reads session from Bronwyn_Fitzpatrick.md
  - Creates HTML invoice
  - Converts to PDF (Playwright - AUTOMATIC, not manual print)
  - Opens PDF in Preview
  - Output: BF_20102025.html + BF_20102025.pdf

Step 2: Send Invoice (MANUAL EMAIL, AUTOMATED FILE HANDLING)
  Command: python3 send_invoice.py BF_20102025
  - Mail.app opens with pre-filled email
  - You drag PDF into email (manual)
  - You review and click Send (manual)
  - Script moves PDF to Outstanding/Sent/ (automated)

Step 3: Update Dashboard (MANUAL)
  - Update checkbox: [ ] Sent → [✅] Sent
  - Dashboard files are tracked in git
```

## 📊 Outstanding Invoices Tracking

**Location:** `/Clients/OUTSTANDING_INVOICES.md`

**Manual Tracking by You:**
- When invoice sent: Record sent date
- When payment received: Record paid date
- Update OUTSTANDING_INVOICES.md
- Dashboard checkboxes: Created → Sent → Paid

**Designed as:**
- Scripts automate: Generation + Email setup + File movement
- You control: Review + Send + Tracking updates
- Balance: Efficiency + Safety + Transparency

## 💡 Key Design Decisions

### Why Playwright for PDF?
- Cross-platform (macOS, Linux, Windows)
- Reliable browser automation
- Consistent PDF output
- No manual print-to-PDF needed

### Why Manual Email Attachment?
- AppleScript can't automate reliably
- Allows review before sending
- Prevents accidental sends
- Better UX than full automation

### Why Manual Checkbox Updates?
- You're the source of truth
- When you update = when it's real
- No AI guessing about invoice status
- Dashboard reflects your actual actions

## 📝 Documentation Files (Choose One)

Three documentation files exist - **use one primary, ignore others:**

1. **README.md** (this file) - Current, up-to-date, production-focused
2. `invoice_generation_readme.md` - Technical reference, older date
3. `INVOICE_WORKFLOW.md` - May have outdated info

**Recommendation:**
- Keep README.md as the main reference
- Delete or deprecate the other two to avoid confusion
- OR consolidate into a single file

## 🔧 Troubleshooting

**Invoice PDF not generating:**
- Check Playwright is installed: `pip3 list | grep -i playwright`
- Verify HTML file was created (check Outstanding/To Send/)
- Check terminal output for errors

**Mail.app not opening:**
- Check AppleScript permission
- Verify /tmp/mail_script.scpt is readable
- Try manually: `osascript /tmp/mail_script.scpt`

**Email missing client email:**
- Verify Bronwyn_Profile.md exists
- Check email address is in profile file
- Verify send_invoice.py can find profile

**PDF not moving to Sent:**
- Check Outstanding/Sent/ folder exists
- Verify script has write permission
- Check for permission errors in output

## 📈 Future Improvements

**Potential enhancements:**
- [ ] Extract amount + hours from PDF (instead of "TBD")
- [ ] Create detailed email body from invoice
- [ ] Auto-attach PDF to Mail.app (currently manual)
- [ ] Track payment receipts automatically
- [ ] Generate monthly reports

---

**Last Updated:** 2025-10-25 (Session 6 Continuation)
**Status:** ✅ Production workflow tested and validated
**Tested With:** Bronwyn Oct 13 & 20 sessions

**Quick Start:**
```bash
# Generate invoice
python3 generate_invoice_with_line_items.py

# Send invoice
python3 send_invoice.py BF_20102025

# Update OUTSTANDING_INVOICES.md manually
# Update dashboard checkboxes manually
```
