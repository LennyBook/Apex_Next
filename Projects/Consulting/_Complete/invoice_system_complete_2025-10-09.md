# Invoice System - Complete Implementation Plan

**Date:** 09/10/2025 19:43 CEST  
**Status:** Scripts created, ready for testing  
**Purpose:** Generate invoices from work logs + Extract historical invoice data

---

## 🎯 System Overview

### **Two-Part System:**

1. **Invoice Generation** (Going Forward)
   - Extract billable hours from work logs
   - Generate markdown invoice
   - Convert to PDF
   - Match your current format exactly

2. **Historical Data Extraction** (One-Time)
   - Process 2,013 PDF invoices (1999-2025)
   - Extract structured data
   - Create searchable database
   - Visualize in Obsidian

---

## 📋 Scripts Created

### **1. generate_invoice.py**
**Location:** `/Projects/Consulting/scripts/generate_invoice.py`

**Purpose:** Generate new invoices from work log entries

**Features:**
- Extracts client info from work log
- Parses billable hours and descriptions
- Generates markdown invoice matching your format
- Creates invoice number: `DDMMYYYYLASTNAME`

**Usage:**
```bash
python3 generate_invoice.py <work_log_file>
```

**Example Output:**
```markdown
# Len Gillespie Consulting Services

## Invoice Details
Date: 10/10/2025
Invoice: 10102025TBoyce
Terms: Net 30

## Services
| Hours | Details | Rate | Amount |
|-------|---------|------|--------|
| 5.75  | 06-07/10/2025 Remote Support... | $110 | $632.50 |
| 1.75  | 09/10/2025 End-user Support... | $110 | $192.50 |

Total: $825.00
```

### **2. extract_invoice_data.py**
**Location:** `/Projects/Consulting/scripts/extract_invoice_data.py`

**Purpose:** Extract data from historical PDF invoices

**Features:**
- Uses pdfplumber for text extraction
- Parses: date, client, amount, hours, services
- Creates CSV database
- Handles format variations
- Reports success/failure rates

**Usage:**
```bash
python3 extract_invoice_data.py \
  '/Users/len/Apex/Projects/Finances/Invoicing/Stored/Paid Invoices' \
  invoices_database.csv
```

**Output:**
- `invoices_database.csv` - Structured data
- Summary statistics
- Error report

### **3. INVOICE_ANALYTICS_DASHBOARD.md**
**Location:** `/Projects/Consulting/INVOICE_ANALYTICS_DASHBOARD.md`

**Purpose:** Visualize invoice data in Obsidian

**Features:**
- Lifetime earnings
- Revenue per client
- Revenue per year
- Monthly trends
- Top clients
- Average rates over time
- Recent activity
- Client retention analysis


---

## 🚀 Implementation Workflow

### **Phase 1: Test Invoice Generation** (30 min)

1. **Install Dependencies:**
```bash
# For PDF generation (weasyprint instead of discontinued wkhtmltopdf)
brew install pandoc
pip3 install weasyprint

# For PDF extraction
pip3 install pdfplumber
```

2. **Test with Tim Boyce Invoice:**
```bash
cd /Users/len/Apex_Next/Projects/Consulting/scripts

# Generate invoice (already done!)
python3 test_invoice_generation.py

# Convert to PDF using weasyprint
cd ../Invoices
pandoc invoice_10102025Boyce.md -o invoice_10102025Boyce.pdf --pdf-engine=weasyprint
```

3. **Compare with Your Example:**
   - Check format matches `/Downloads/.../Invoice_Example.png`
   - Verify all fields present
   - Adjust script if needed

### **Phase 2: Test Historical Extraction** (30 min)

1. **Test on Sample (10-20 invoices):**
```bash
# Create test directory
mkdir -p /tmp/test_invoices
cp '/Users/len/Apex/Projects/Finances/Invoicing/Stored/Paid Invoices/2025 - Jan - December'/*.pdf /tmp/test_invoices/

# Run extraction
python3 extract_invoice_data.py /tmp/test_invoices test_output.csv

# Review results
cat test_output.csv
```

2. **Verify Data Quality:**
   - Check dates parsed correctly
   - Verify amounts match
   - Confirm client names extracted
   - Note any parsing errors

3. **Adjust Patterns:**
   - If extraction fails, update regex patterns
   - Handle format variations
   - Test again

### **Phase 3: Full Historical Extraction** (1-2 hours)

1. **Process All Invoices:**
```bash
python3 extract_invoice_data.py \
  '/Users/len/Apex/Projects/Finances/Invoicing/Stored/Paid Invoices' \
  ../invoices_database.csv
```

2. **Review Output:**
   - Check success rate
   - Review failed invoices
   - Manually fix critical errors

3. **Validate Totals:**
   - Compare with `earnings_history.md`
   - Verify year totals match
   - Investigate discrepancies

### **Phase 4: Obsidian Integration** (30 min)

1. **Open Dashboard:**
   - Open `INVOICE_ANALYTICS_DASHBOARD.md` in Obsidian
   - Dataview queries should populate automatically

2. **Verify Visualizations:**
   - Check all queries work
   - Verify calculations correct
   - Adjust queries if needed

3. **Optional: Install Charts Plugin:**
   - Add visual graphs
   - Create trend lines
   - Build pie charts

---

## 📊 Expected Results

### **Historical Data:**
- **~2,013 invoices** processed
- **26 years** of data (1999-2025)
- **Lifetime earnings** calculated
- **Client breakdown** available
- **Trends** visualized

### **Analytics Available:**
- Total revenue by year
- Revenue per client
- Average hourly rate evolution
- Busiest periods
- Client retention rates
- Session frequency

### **Going Forward:**
- Generate invoices from work logs
- Consistent format
- Automated numbering
- Easy PDF conversion
- Data automatically tracked

---

## 🔧 Customization Options

### **Invoice Format:**
Edit `generate_invoice.py` to adjust:
- Header styling
- Table format
- Footer text
- Color scheme (when converting to PDF)

### **Extraction Patterns:**
Edit `extract_invoice_data.py` to handle:
- Different date formats
- Varied client name locations
- Alternative amount patterns
- Custom service descriptions

### **Dashboard Queries:**
Edit `INVOICE_ANALYTICS_DASHBOARD.md` to add:
- Custom metrics
- Different groupings
- Filtered views
- Specific time periods

---

## 📝 Workflow Integration

### **Creating New Invoice:**

1. **Record work in work_log_2025.md:**
```markdown
## 09 October 2025 1.75 hours call
[x] Update iPhone to iOS 26
[x] Update iPad to iOS 26
[x] Sort issue with Bigpond email
```

2. **Generate invoice:**
```bash
python3 generate_invoice.py Tim_Boyce/work_log_2025.md
```

3. **Convert to PDF:**
```bash
pandoc invoice_10102025Boyce.md -o invoice_10102025Boyce.pdf
```

4. **Send to client**

5. **Record payment:**
   - Add to `invoices_database.csv`
   - Update dashboard automatically

### **Monthly Review:**
1. Open `INVOICE_ANALYTICS_DASHBOARD.md`
2. Review monthly revenue
3. Check client activity
4. Identify trends
5. Plan follow-ups

---

## ⚠️ Important Notes

### **Dependencies:**
```bash
# Required for PDF generation
brew install pandoc wkhtmltopdf

# Required for PDF extraction
pip3 install pdfplumber
```

### **File Locations:**
- **Scripts:** `/Projects/Consulting/scripts/`
- **Database:** `/Projects/Consulting/invoices_database.csv`
- **Dashboard:** `/Projects/Consulting/INVOICE_ANALYTICS_DASHBOARD.md`
- **Historical PDFs:** `/Users/len/Apex/Projects/Finances/Invoicing/`

### **Data Validation:**
- Cross-reference with `earnings_history.md`
- Verify totals match quarterly breakdowns
- Check for missing invoices
- Investigate anomalies

---

## 🎯 Next Steps

### **Immediate (Next Session):**
1. ✅ Install dependencies (pandoc, wkhtmltopdf, pdfplumber)
2. ✅ Test invoice generation with Tim Boyce example
3. ✅ Test extraction on 10-20 sample invoices
4. ✅ Verify format matches your template

### **Short Term (This Week):**
5. ⏳ Run full historical extraction (2,013 PDFs)
6. ⏳ Validate data against earnings_history.md
7. ⏳ Set up Obsidian dashboard
8. ⏳ Generate invoices for other recent work

### **Ongoing:**
9. ⏳ Use scripts for all new invoices
10. ⏳ Update database monthly
11. ⏳ Review analytics dashboard
12. ⏳ Refine extraction patterns as needed

---

## 📈 Success Metrics

**Invoice Generation:**
- ✅ Format matches template exactly
- ✅ All client info populated correctly
- ✅ Hours and amounts calculated accurately
- ✅ PDF conversion works smoothly

**Historical Extraction:**
- ✅ >90% success rate on PDF extraction
- ✅ Totals match earnings_history.md
- ✅ All major clients identified
- ✅ Date ranges complete

**Analytics:**
- ✅ Dashboard queries work in Obsidian
- ✅ Visualizations helpful and accurate
- ✅ Trends clearly visible
- ✅ Data actionable

---

**Related Documents:**
- [[earnings_history]] - Manual financial tracking
- [[CLIENT_ONBOARDING_COMPLETE]] - Client setup
- [[INVOICE_ANALYTICS_DASHBOARD]] - Data visualization
- [[general_approach]] - Client management

**Scripts:**
- `generate_invoice.py` - Create new invoices
- `extract_invoice_data.py` - Process historical PDFs
- `split_computer_work_2025.py` - Split work logs

---

**Last Updated:** 09/10/2025 19:43 CEST  
**Status:** ✅ Ready for testing  
**Next:** Install dependencies and test with Tim Boyce invoice
