---
doc_type: system-design
purpose: "Complete invoice workflow system: generation, storage, tracking, JSON processing, and querying"
last_updated: 2025-10-25
---

# Complete Invoice System Design - Apex_Next

## Overview: Five-Part Invoice Lifecycle

```
Session Dashboard       Generate         Send Email      Track Status    Store for Query
(Bronwyn)          (HTML → PDF)      (Mail.app)      (Dashboard)        (JSON → Base)
    ↓                  ↓                  ↓                ↓                 ↓
Outstanding/       Outstanding/      Outstanding/   OUTSTANDING_        Invoices/Data/
To Send            To Send →         Sent →          INVOICES.md         [client]/[year].json
                   Sent              (Manual)        (Dashboard           (Obsidian Base)
                   (Auto)            checkbox)
```

---

## Part 1: Invoice Generation (HTML → PDF)

**Location:** `Users/Len/Projects/Consulting/Scripts/generate_invoice_with_line_items.py`

**Input:** Session data from `Bronwyn_Fitzpatrick.md`
- Extracts: date, hours, tasks
- Categorizes: tasks → invoice categories
- Creates: Line items (date, category, hours)

**Output Files (Both Created):**
```
Outstanding/To Send/
├── BF_20102025.html         ← Template for review/printing
└── BF_20102025.pdf          ← Ready to email (Playwright conversion)
```

**Process:**
1. Extract session from dashboard
2. Run `task_to_category_mapping.py` to analyze tasks
3. Generate HTML template
4. Convert HTML → PDF (Playwright, automatic)
5. Open PDF in Preview
6. Both files stay in Outstanding/To Send/

---

## Part 2: Email Sending with Profile Lookup

**Location:** `Users/Len/Projects/Consulting/Scripts/send_invoice.py`

**Workflow:**
```
PDF in Outstanding/To Send/
         ↓
Look up client email (from Bronwyn_Profile.md)
         ↓
Extract invoice details (date, amount from filename/PDF)
         ↓
Open Mail.app with:
  - To: bronwyn.fitzpatrick@icloud.com (from profile)
  - Subject: Invoice BF_20102025 - Len Gillespie Consulting Services
  - Body: Pre-formatted with client name, invoice number, date
         ↓
USER: Drag PDF into email
         ↓
USER: Review and send in Mail.app
         ↓
Script moves: Outstanding/To Send/ → Outstanding/Sent/
```

**Email Template Enhancement Needed:**
- Currently: Basic text body
- Should: Query client profile for:
  - Full name
  - Email
  - Company/business name (if applicable)
  - Custom greeting/signature
- Result: Professional, personalized email ready to send

**PDF Attachment:**
- NOT automatic (intentional - allows review)
- Manual: User drags PDF into Mail.app
- After send: Script moves PDF to Sent/ folder

---

## Part 3: Status Tracking (Two Systems)

### System A: Dashboard Checkboxes (Current Primary)
**Location:** `Bronwyn_Fitzpatrick.md`

```markdown
**Invoice Status:**
- [x] Created      ← Generated HTML/PDF
- [x] Sent         ← Email sent to client
- [ ] Paid         ← Payment received
```

**Advantages:**
- Session-specific (visible with work log)
- Manual update (you control when it's "sent")
- Clear state at a glance
- Integrated with Bronwyn dashboard

### System B: Tracking File (Secondary)
**Location:** `Users/Len/Projects/Consulting/Clients/OUTSTANDING_INVOICES.md`

```markdown
| Client | Invoice | Amount | Status | Sent Date | Due Date |
|--------|---------|--------|--------|-----------|----------|
| Bronwyn | BF_20102025 | $770 | Sent | 25/10/2025 | 24/11/2025 |
```

**Purpose:**
- Centralized view of ALL clients
- Track all invoices in one place
- Monitor payment due dates
- Simple reference

**Question:** Which system is primary?
- **Dashboard checkbox:** Session-specific, visual, easy
- **OUTSTANDING_INVOICES.md:** Consolidated, reference

**Recommendation:** BOTH, with clear relationship:
1. Update dashboard checkbox first (when you send)
2. Update OUTSTANDING_INVOICES.md immediately after
3. Both stay in sync (cross-check before Obsidian Bases setup)

---

## Part 4: Historical Data Processing (RTF → JSON)

**Purpose:** Convert old Acrobat-bound year invoices into queryable JSON

**Current State:**
- Old RTF files exist (1999, 2000)
- You have Acrobat to bind PDFs + export RTF
- Need: RTF → JSON conversion

**Process:**
```
Year of PDFs (e.g., 2024, 2025)
       ↓
Use Acrobat to:
  1. Load all PDFs for year
  2. Bind into single document
  3. Export as single RTF file
       ↓
Run conversion script:
  python3 rtf_to_json.py 2025_invoices.rtf
       ↓
Output: Invoices/Data/2025_invoices.json
```

**JSON Structure:**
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
    },
    ...
  ]
}
```

**Script Status:** ❓ NEED TO FIND OR CREATE
- Location: Should be in `Users/Len/Projects/Consulting/Scripts/`
- Missing from Apex_Next
- May be in old /Users/len/Apex folder
- **Action:** Search old Apex, or we create it

---

## Part 5: Invoice Querying (Obsidian Bases)

**Vision:** Click Obsidian Bases to see all invoices across time

**Setup:**
1. JSON files stored in: `Invoices/Data/[client]/[year].json`
2. Obsidian Bases source: `Invoices/Data/**/*.json`
3. Create views:
   - Outstanding invoices (filter: status = "sent", paid_date = null)
   - Paid invoices (filter: paid_date != null)
   - By client (group by client)
   - By month (group by date)
   - Revenue reports (sum by quarter, year)

**Example Query:**
- "Show me all Bronwyn invoices from 2025"
- "What's my total outstanding?"
- "Which invoices are past due?"
- "Revenue this quarter by client"

---

## File Storage Locations

### Current Invoice Storage (Production)
```
Invoices/
├── Outstanding/
│   ├── To Send/
│   │   ├── BF_20102025.html          ← Generated
│   │   ├── BF_20102025.pdf           ← Generated
│   │   └── BF_13102025.html          ← Generated
│   └── Sent/
│       ├── BF_20102025.pdf           ← Moved after sending
│       └── BF_13102025.pdf           ← Moved after sending
├── Paid/
│   └── 2025/
│       ├── BF_20102025.pdf           ← After payment received
│       ├── EC_30072025.pdf
│       └── TB_02052025.pdf
└── Paid/Previous Years/              ← Historical data
    └── 2000, 2001, 1999, etc.
```

### NEW: JSON Query Storage (Future)
```
Invoices/
└── Data/
    ├── Bronwyn_Fitzpatrick/
    │   ├── 2024_invoices.json
    │   ├── 2025_invoices.json
    │   └── 2026_invoices.json
    ├── Tim_Boyce/
    │   └── 2025_invoices.json
    └── Elizabeth_Calnan/
        └── 2025_invoices.json
```

**Relationship:**
- Outstanding/To Send & Sent: Working files (temp, wait for payment)
- Paid/2025: Final location after payment
- Data/*/year.json: Query-ready format for Obsidian Bases

---

## Session Template Structure (Bronwyn for Future)

**Each new session should have:**

```markdown
#### 📆 Monday 27 Oct 2025
**Together:** [HH:MM] to [HH:MM]
**Standalone:** [HH:MM] to [HH:MM]

**Invoice Status:**
- [ ] Created
- [ ] Sent
- [ ] Paid

**Invoice Line Items:**
- 27/10/2025: [Auto-generated or manual] (X.X hours)

**Tasks:**
- [ ] Task 1
- [ ] Task 2
```

**Key Elements:**
1. Invoice Status checkboxes (empty at session start)
2. Line items section (filled by generate script)
3. Tasks section (for work tracking)

---

## Workflow Summary

### For Each Session (Bronwyn - Current Repeat Process)

**1. Session Complete:**
- Dashboard shows tasks completed
- Line items filled in manually or auto-generated

**2. Generate Invoice (Automated):**
```bash
python3 generate_invoice_with_line_items.py
# → Creates BF_DDMMYYYY.html + .pdf
# → Opens PDF in Preview
```

**3. Send Invoice (Semi-Automated):**
```bash
python3 send_invoice.py BF_DDMMYYYY
# → Opens Mail.app with pre-filled email (profile-based)
# → YOU drag PDF into email
# → YOU click Send
# → Script moves PDF to Sent/
```

**4. Update Status (Manual):**
- Check dashboard: [ ] Created → [x] Created
- Check dashboard: [ ] Sent → [x] Sent
- Update OUTSTANDING_INVOICES.md (add row)

**5. Payment Received:**
- Move PDF from Outstanding/Sent/ to Paid/2025/
- Update dashboard: [ ] Paid → [x] Paid
- Update OUTSTANDING_INVOICES.md (move to paid table)
- Convert to JSON (later, as part of year-end processing)

---

## Questions to Clarify

### 1. RTF-to-JSON Script
**Status:** Do you have this script already?
- If yes: Where is it? (search old /Apex?)
- If no: Should I create it?
**Needed for:** Converting old invoices + year-end processing

### 2. Primary vs Secondary Tracking
**Current:** Dashboard checkboxes + OUTSTANDING_INVOICES.md
**Better:** Which is primary?
- Keep both in sync?
- Or consolidate into one?
- Or use both for different purposes (session-specific vs consolidated)?

### 3. Email Template Enhancement
**Current:** Basic subject + body
**Desired:** Should it:
- Query client name from profile? ✓
- Query custom greeting?
- Query signature preference?
- Query billing notes?

### 4. JSON Schema
**For Obsidian Bases querying:**
- What fields are essential?
- What fields are nice-to-have?
- Should include payment tracking?
- Should include notes/memo?

### 5. Obsidian Bases Setup
**Ready to implement?**
- Enable Bases plugin?
- Create initial structure for Bronwyn?
- Set up views (Outstanding, Paid, By Month)?

---

## Next Steps

1. **Clarify RTF-to-JSON script** - Find existing or plan creation
2. **Finalize tracking strategy** - Dashboard + OUTSTANDING_INVOICES relationship
3. **Enhance email template** - Profile-based personalization
4. **Design JSON schema** - Fields needed for querying
5. **Create session templates** - Ensure new clients have correct structure
6. **Set up Obsidian Bases** - Enable querying across all invoices

---

**Status:** Design complete, awaiting clarifications to implement
