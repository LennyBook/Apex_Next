# Final Invoice File Structure

## Directory Structure

```
/Invoices/
├── Outstanding/
│   ├── To Send/
│   │   ├── BF20102025.html
│   │   ├── BF20102025.pdf
│   │   └── BF20102025.json
│   └── Sent/
│       ├── BF13102025.html
│       ├── BF13102025.pdf
│       └── BF13102025.json
└── Paid/
    ├── 2025/
    │   ├── Q1/
    │   ├── Q2/
    │   ├── Q3/
    │   └── Q4/
    │       ├── BF20102025.html
    │       ├── BF20102025.pdf
    │       └── BF20102025.json
    ├── 2024/
    │   ├── Q1/
    │   ├── Q2/
    │   ├── Q3/
    │   └── Q4/
    └── Previous Years/
        ├── 2023/
        ├── 2022/
        └── 2021/
```

## File Naming

**Format:** `{ClientInitials}{DDMMYYYY}.{ext}`

Examples:
- `BF20102025.html` - Bronwyn Fitzpatrick, 20 Oct 2025
- `BF20102025.pdf` - Same invoice, PDF version
- `BF20102025.json` - Metadata

## Workflow

### 1. Generate Invoice
**Location:** `/Invoices/Outstanding/To Send/`
**Files Created:**
- `BF20102025.html` (source)
- `BF20102025.pdf` (for client)
- `BF20102025.json` (metadata)

### 2. Send Invoice
**Action:** Move from `To Send/` → `Sent/`
**Updates:** JSON status → "Sent", add sent date

### 3. Mark Paid
**Action:** Move from `Sent/` → `Paid/2025/Q4/`
**Updates:** JSON status → "Paid", add paid date

## JSON Metadata

```json
{
  "invoice_number": "BF20102025",
  "client": "Bronwyn Fitzpatrick",
  "date_created": "2025-10-20",
  "date_sent": "2025-10-23",
  "date_paid": null,
  "date_due": "2025-11-22",
  "status": "To Send",
  "sessions": ["2025-10-06", "2025-10-08"],
  "total_hours": 6.75,
  "amount": 742.50,
  "files": {
    "html": "BF20102025.html",
    "pdf": "BF20102025.pdf"
  }
}
```

## Client Initials

- **BF** - Bronwyn Fitzpatrick
- **TB** - Tim Boyce
- **EC** - Elizabeth Calnan
- **AH** - Alison Hickey
- **JH** - Jennifer Hole

## Quarter Definitions (Calendar Year)

- **Q1:** January - March
- **Q2:** April - June
- **Q3:** July - September
- **Q4:** October - December

## Scripts Update Files

**generate_invoice_with_line_items.py:**
- Creates HTML, PDF, JSON in `Outstanding/To Send/`
- Updates session status in dashboard

**send_invoice.py:** (future)
- Moves files from `To Send/` → `Sent/`
- Updates JSON status

**mark_invoice_paid.py:** (future)
- Moves files from `Sent/` → `Paid/{year}/{quarter}/`
- Updates JSON status
