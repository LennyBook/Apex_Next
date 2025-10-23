# Invoice Migration & Organization Plan

## Current Situation

**Old Location:** `/Users/len/Apex/Projects/Finances/Invoicing/`
- 2019 historical PDFs (2013-2025)
- Outstanding invoices in progress
- Organized by status folders

**New Location:** `/Users/len/Apex_Next/Users/Len/Projects/Consulting/`
- Need to migrate to per-client structure
- Need to preserve historical data

## Proposed Per-Client Structure

```
/Clients/
├── Bronwyn_Fitzpatrick/
│   ├── Bronwyn_Fitzpatrick.md (dashboard)
│   ├── Bronwyn_Profile.md
│   └── Invoices/
│       ├── 2025/
│       │   ├── Q1/
│       │   ├── Q2/
│       │   ├── Q3/
│       │   └── Q4/
│       │       ├── BF08102025.html
│       │       ├── BF08102025.pdf
│       │       └── BF08102025.json
│       └── Archive/
│           ├── 2024/
│           ├── 2023/
│           └── 2022/
│
├── Tim_Boyce/
│   └── Invoices/...
│
├── Alison_Hickey/
│   └── Invoices/...
│
└── Elizabeth_Calnan/
    └── Invoices/...
```

## Session Dashboard Integration

**In Bronwyn_Fitzpatrick.md:**

```markdown
#### 📆 Monday 20 Oct 2025
**Together:** [06:00] to [12:00]  
**Standalone:** [13:00] to [14:00]  
**Invoice:** Created
**Invoice #:** [BF20102025](Invoices/2025/Q4/BF20102025.pdf)
**Invoice Sent:** 23/10/2025
**Invoice Paid:** (awaiting payment)

**Invoice Line Items:**
- 20/10/2025: End-user Support. Systems configuration. (6.0 hours)
```

## Migration Steps

### Step 1: Create Per-Client Invoice Folders
```bash
# For each active client
mkdir -p "/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Invoices/2025/{Q1,Q2,Q3,Q4}"
mkdir -p "/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/Bronwyn_Fitzpatrick/Invoices/Archive"
# Repeat for Tim_Boyce, Alison_Hickey, Elizabeth_Calnan, Jennifer_Hole
```

### Step 2: Move Current Outstanding Invoices
**From:** `/Apex/Projects/Finances/Invoicing/Outstanding Invoices/`

**Current files:**
- SENT TO CLIENT:
  - Alison Hickey 10102025 Paid into Wise.pdf
  - Tim Boyce 10102025 Paid into Wise.pdf
  - Bronwyn Fitzpatrick 03102025 Paid into Wise.pdf
  
- IN PROGRESS:
  - Bronwyn Fitzpatrick 13102025.pdf
  - Bronwyn Fitzpatrick 20102025.pdf
  
- READY TO BE SENT:
  - Bronwyn Fitzpatrick 08102025.pdf

**Action:**
- Move to appropriate client's `/Invoices/2025/Q4/` folder
- Rename to new format: `BF08102025.pdf`
- Mark "Paid into Wise" ones as paid in dashboard

### Step 3: Archive Historical PDFs (2019 files)
**Options:**

**Option A: Keep centralized archive**
```
/Invoices/
└── Historical_Archive/
    ├── 2013/
    ├── 2014/
    ...
    └── 2024/
```

**Option B: Distribute to clients**
- Extract client name from each PDF
- Move to client's `/Invoices/Archive/{year}/`
- Better for per-client analysis

**Recommendation:** Option B, but do it gradually with a script

### Step 4: Update Invoice Generation Script
- Save to `/Clients/{ClientName}/Invoices/{Year}/{Quarter}/`
- Generate HTML, PDF, JSON
- Update session in dashboard with link

### Step 5: Create JSON Metadata
For each invoice, create JSON with:
- Invoice number
- Client
- Dates (created, sent, paid, due)
- Status
- Sessions included
- Amount
- File links

## Script Updates Needed

### generate_invoice_with_line_items.py
```python
# Change from:
invoices_dir = Path(__file__).parent.parent / 'Invoices' / 'Outstanding' / 'To Send'

# To:
client_folder = Path(__file__).parent.parent / 'Clients' / client_info['folder_name']
year = datetime.now().year
quarter = f"Q{(datetime.now().month - 1) // 3 + 1}"
invoices_dir = client_folder / 'Invoices' / str(year) / quarter
```

### New: update_session_status.py
- Update session in dashboard
- Add Invoice # with link to PDF
- Update status field

### Future: migrate_historical_invoices.py
- Extract data from 2019 PDFs
- Organize by client
- Generate JSON metadata

## Obsidian Dataview Queries

**Outstanding Invoices Across All Clients:**
```dataview
TABLE 
  invoice_number as "Invoice #",
  client as "Client",
  amount as "Amount",
  date_due as "Due Date"
FROM "Clients"
WHERE invoice_status = "Sent"
SORT date_due ASC
```

**Revenue by Client (This Year):**
```dataview
TABLE 
  sum(amount) as "Total Revenue"
FROM "Clients"
WHERE invoice_year = 2025 AND invoice_status = "Paid"
GROUP BY client
```

## Implementation Priority

1. ✅ **Now:** Create per-client invoice folders
2. ✅ **Now:** Update invoice generation script
3. ✅ **Now:** Move current outstanding invoices (6 files)
4. ⏳ **Soon:** Create JSON metadata for new invoices
5. ⏳ **Soon:** Auto-update dashboard sessions
6. ⏳ **Later:** Migrate 2019 historical PDFs
7. ⏳ **Later:** Extract data from historical PDFs

## Safety Notes

- ⚠️ **DO NOT DELETE** old location until migration confirmed
- ⚠️ Keep `/Apex/Projects/Finances/Invoicing/` as backup
- ⚠️ Test with one client first (Bronwyn)
- ⚠️ Verify links work in Obsidian before bulk migration
