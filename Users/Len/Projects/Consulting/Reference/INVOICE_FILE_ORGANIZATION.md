# Invoice File Organization & Historical Data Plan

## Current Situation

**Files Currently Stored:**
- `/Invoices/Outstanding Invoices/To Send/` - New invoices (HTML + PDF)
- `/Invoices/Outstanding Invoices/Sent/` - Sent but unpaid
- `/Invoices/Paid Invoices/2025 - Jan - December/` - Paid invoices by quarter

**README Says:**
- Invoices should be per-client: `/Clients/Bronwyn_Fitzpatrick/invoices/`

## Recommended Structure (Decision Needed)

### Option A: Centralized by Status (Current)
```
/Invoices/
├── Outstanding/
│   ├── To Send/
│   │   ├── Bronwyn_Fitzpatrick_20102025.html
│   │   └── Bronwyn_Fitzpatrick_20102025.pdf
│   └── Sent/
│       ├── Bronwyn_Fitzpatrick_13102025.html
│       └── Bronwyn_Fitzpatrick_13102025.pdf
└── Paid/
    ├── 2025/
    │   ├── Q1/
    │   ├── Q2/
    │   ├── Q3/
    │   └── Q4/
    │       ├── Bronwyn_Fitzpatrick_20102025.html
    │       ├── Bronwyn_Fitzpatrick_20102025.pdf
    │       └── Bronwyn_Fitzpatrick_20102025.json (metadata)
    └── Previous Years/
        ├── 2024/
        ├── 2023/
        └── 2022/
```

**Pros:**
- Easy to see all outstanding invoices across clients
- Easy to see what needs to be sent
- Easy to see what's awaiting payment
- Good for cash flow management

**Cons:**
- Client history scattered across folders
- Need to search by client name

### Option B: Per-Client with Status Links (README Suggestion)
```
/Clients/
└── Bronwyn_Fitzpatrick/
    └── Invoices/
        ├── 2025/
        │   ├── Q1/
        │   ├── Q2/
        │   ├── Q3/
        │   └── Q4/
        │       ├── BF20102025.html
        │       ├── BF20102025.pdf
        │       └── BF20102025.json
        └── Archive/
            ├── 2024/
            ├── 2023/
            └── 2022/
```

**Pros:**
- All client data in one place
- Easy to see client's full invoice history
- Logical organization

**Cons:**
- Harder to see all outstanding invoices
- Need to check each client folder

### Option C: Hybrid (Recommended)
```
/Invoices/
├── Outstanding/
│   ├── To Send/          [Symlinks to actual files]
│   └── Sent/             [Symlinks to actual files]
└── Archive/
    └── 2025/
        └── Q4/           [Symlinks to actual files]

/Clients/
└── Bronwyn_Fitzpatrick/
    └── Invoices/
        ├── 2025/
        │   └── Q4/
        │       ├── BF20102025.html      [ACTUAL FILES]
        │       ├── BF20102025.pdf       [ACTUAL FILES]
        │       └── BF20102025.json      [METADATA]
        └── Archive/
```

**Pros:**
- ✅ Actual files stored with client (single source of truth)
- ✅ Status folders use symlinks (easy workflow view)
- ✅ Best of both worlds
- ✅ No duplicate files

**Cons:**
- Slightly more complex setup
- Symlinks may confuse some users

## File Naming Convention

**Format:** `{ClientInitials}{DDMMYYYY}.{ext}`

Examples:
- `BF20102025.html` - Bronwyn Fitzpatrick, 20 Oct 2025
- `TC15112025.pdf` - Tim Boyce, 15 Nov 2025
- `EC01122025.json` - Elizabeth Calnan, 1 Dec 2025

**Why this format:**
- Short and clean
- Sorts chronologically
- Client identifiable
- No spaces (filesystem friendly)

## Metadata JSON Structure

Each invoice gets a `.json` file with metadata:

```json
{
  "invoice_number": "BF20102025",
  "client": "Bronwyn Fitzpatrick",
  "date_created": "2025-10-20",
  "date_sent": "2025-10-23",
  "date_paid": null,
  "date_due": "2025-11-22",
  "status": "Sent",
  "sessions": [
    {
      "date": "2025-10-06",
      "hours": 5.25,
      "categories": ["End-user Support", "Training"]
    },
    {
      "date": "2025-10-08",
      "hours": 1.50,
      "categories": ["Remote Support", "Systems configuration"]
    }
  ],
  "total_hours": 6.75,
  "rate": 110,
  "amount": 742.50,
  "paid_amount": 0.00,
  "due_amount": 742.50,
  "files": {
    "html": "BF20102025.html",
    "pdf": "BF20102025.pdf"
  }
}
```

## Historical PDF Extraction Plan

**You have 2000+ historical PDFs to extract data from.**

### Phase 1: Extract Text from PDFs
```python
# Use pdfplumber or PyPDF2
import pdfplumber

def extract_invoice_data(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = pdf.pages[0].extract_text()
        
        # Parse:
        # - Invoice number
        # - Date
        # - Client name
        # - Line items
        # - Total amount
        
        return invoice_data
```

### Phase 2: Convert to JSON
- Extract all data from PDFs
- Create JSON metadata files
- Store in `/Invoices/Archive/Previous Years/{year}/`

### Phase 3: Generate HTML from JSON
- Create HTML template
- Populate from JSON data
- Now you have: PDF (original) + HTML (viewable) + JSON (queryable)

### Phase 4: Import to Obsidian
- Create invoice notes in Obsidian
- Link to PDF/HTML files
- Use Dataview to query

## Obsidian Dataview Queries

Once you have JSON metadata, you can query:

```dataview
TABLE 
  invoice_number as "Invoice #",
  date_created as "Date",
  amount as "Amount",
  status as "Status"
FROM "Invoices"
WHERE status = "Sent"
SORT date_created DESC
```

**Metrics you can get:**
- Total revenue by year/quarter/month
- Outstanding invoices
- Average payment time
- Revenue by client
- Hours worked by category
- Overdue invoices

## Implementation Steps

### Step 1: Decide on Structure
**Which option do you prefer: A, B, or C?**

### Step 2: Update Invoice Generation Script
- Save HTML + PDF to chosen location
- Generate JSON metadata
- Update session status in dashboard

### Step 3: Historical PDF Extraction
- Create `extract_historical_invoices.py`
- Process all PDFs
- Generate JSON + HTML

### Step 4: Obsidian Integration
- Create invoice notes
- Setup Dataview queries
- Link from Consulting Dashboard

## Questions for You

1. **Which structure do you prefer: A (centralized), B (per-client), or C (hybrid)?**

2. **Do you want to keep both HTML and PDF?**
   - HTML: Source of truth, editable, future-proof
   - PDF: What you send to clients, archival
   - Recommendation: Keep both

3. **Historical PDFs - what data do you need?**
   - Just metadata (date, amount, client)?
   - Full line items and categories?
   - Recommendation: Start with metadata, add details later if needed

4. **Quarter structure - calendar or financial year?**
   - Calendar: Q1 = Jan-Mar, Q2 = Apr-Jun, etc.
   - Financial: Depends on your tax year
   - Current structure uses calendar year

5. **Should scripts auto-organize files or ask first?**
   - Auto: Faster, less manual work
   - Ask: More control
   - Recommendation: Auto-organize with clear logging
