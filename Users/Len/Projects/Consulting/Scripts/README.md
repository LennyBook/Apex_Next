---
doc_type: reference
purpose: "Consulting scripts folder structure and usage"
---

# Consulting Scripts

## 📁 Folder Structure

```
Scripts/
├── generate_invoice.py        # ⭐ Production: Generate invoices
├── send_invoice.py            # ⭐ Production: Email invoices via Mail.app
├── move_completed_tasks.py    # ⭐ Production: Session management
├── complete_session.py        # Session completion workflow
│
├── utils/                     # Helper utilities
│   ├── platform_utils.py
│   ├── read_client_profile.py
│   └── generate_line_items.py
│
├── .archive/                  # Old test and one-off scripts
│   ├── test_*.py
│   ├── generate_invoice_*.py (variants)
│   ├── invoice_*.html (test invoices)
│   ├── *.md (old documentation)
│   └── ... (80+ archived files)
│
└── README.md (this file)
```

## ⭐ Production Scripts

### generate_invoice.py
**Purpose:** Create HTML/PDF invoices from session data
**Usage:**
```bash
python3 generate_invoice.py
```
**Input:** Session data from Bronwyn_Fitzpatrick.md (or work_log files)
**Output:** `Invoices/Outstanding/To Send/{CLIENT_CODE}{DATE}.html`
**Status:** ✅ Working

### send_invoice.py
**Purpose:** Send invoice to client via Mail.app
**Usage:**
```bash
python3 send_invoice.py BF20102025
```
**Process:**
1. Finds PDF invoice in Outstanding/To Send/
2. Reads client email from profile
3. Opens Mail.app with pre-filled email
4. Asks for confirmation after sending
5. Moves PDF to Outstanding/Sent/
**Status:** ✅ Working (manual email attachment, review before send)

### move_completed_tasks.py
**Purpose:** Manage session transitions
**Usage:** Used when completing a session
**Process:** Move tasks between sessions, update checkboxes
**Status:** ⏳ Verify with new dashboard format

### complete_session.py
**Purpose:** Mark session as complete
**Usage:** End-of-session workflow
**Status:** ⏳ Check compatibility with current dashboard

## 🛠️ Utility Scripts

Located in `utils/` folder - helper functions used by production scripts:
- `platform_utils.py` - Cross-platform utilities
- `read_client_profile.py` - Client data extraction
- `generate_line_items.py` - Invoice line items

## 📦 Archive

All test files, variants, and one-off scripts in `.archive/` folder:
- 20+ test Python scripts
- 50+ test HTML invoices
- Old documentation
- Platform-specific experiments

**Note:** Archive is for reference only. Production uses only files in Scripts/ root.

## 🔄 Email Workflow

Current process (requires manual steps):

```
1. Generate Invoice
   python3 generate_invoice.py
   → Creates Invoices/Outstanding/To Send/BF20102025.html

2. Print to PDF
   - Open HTML in browser
   - Print to PDF via browser print dialog
   - Save as BF20102025.pdf (same folder)

3. Send Email
   python3 send_invoice.py BF20102025
   → Mail.app opens with pre-filled email
   → Manually drag PDF into email
   → Review and click Send

4. Update Dashboard
   - Move checkbox: [ ] Sent → [✅] Sent
   - File auto-moves to Outstanding/Sent/
```

## 🎯 Future Automation

**To automate further:**
- [ ] Extract invoice amount/hours from PDF (instead of "TBD")
- [ ] Auto-attach PDF instead of manual drag
- [ ] Extract body from email template (currently simplified)
- [ ] Track "Paid" status when payment received

## 📝 Workflow Files

- `INVOICE_WORKFLOW.md` - Complete invoice system documentation
- `CROSS_PLATFORM_STATUS.md` - Platform-specific notes
- `invoice_generation_readme.md` - Technical details

## 💡 Notes

**Why manual email attachment?**
- AppleScript can't automate Mail.app attachment reliably
- Manual drag-and-drop ensures user reviews before sending
- Better UX than fully automated (prevents accidental sends)

**Why test files in archive?**
- Removed clutter from production folder
- Kept for reference if debugging needed
- Easy to restore if needed later

---

**Last Updated:** 2025-10-25
**Status:** Production folder clean, tests archived
