# Invoice Workflow & Status Tracking Design

## Session Fields

Each session should have these fields:

```markdown
#### 📆 Monday 20 Oct 2025
**Together:** [06:00] to [12:00]  
**Standalone:** [13:00] to [14:00]  
**Invoice:** Not Created
**Invoice #:** (empty until created)
**Invoice Sent:** (empty until sent)
**Invoice Paid:** (empty until paid)
**Payment Due:** (auto-calculated: sent date + 30 days)

**Invoice Line Items:**
- 20/10/2025: End-user Support. Systems configuration. (6.0 hours)
```

## Status Values

**Invoice Status:**
- `Not Created` - Session complete, not yet invoiced
- `Created` - Invoice generated, saved to "To Send" folder
- `Sent` - Invoice emailed to client
- `Paid` - Payment received

## Automation Points

### 1. Generate Invoice Script (Current)
**Trigger:** Click 💰 Invoice button  
**Action:**
- User selects sessions
- Generates PDF invoice
- **Updates selected sessions:**
  - `Invoice: Created`
  - `Invoice #: BF20102025`
  - Adds invoice file link

### 2. Send Invoice Script (Future)
**Trigger:** Click 📧 Send Invoice button  
**Action:**
- Opens email with PDF attached
- Pre-fills subject/body
- **After sending, updates session:**
  - `Invoice: Sent`
  - `Invoice Sent: 23/10/2025`
  - `Payment Due: 22/11/2025` (30 days)

### 3. Mark Paid Script (Future)
**Trigger:** Manual button or automated  
**Action:**
- **Updates session:**
  - `Invoice: Paid`
  - `Invoice Paid: 25/10/2025`
- Moves PDF from "To Send" → "Paid Invoices/2025/Q4"

## Dashboard Tracking

### Consulting_Dashboard.md Should Show:

**Outstanding Work (Not Invoiced):**
- Bronwyn: 3 sessions (18.5 hours) = $2,035.00

**Invoices Created (Not Sent):**
- BF20102025: Bronwyn - $742.50 (Created: 23/10/2025)

**Invoices Sent (Awaiting Payment):**
- BF13102025: Bronwyn - $742.50 (Sent: 15/10/2025, Due: 14/11/2025)

**Overdue Invoices:**
- (None)

**Revenue This Month:**
- Invoiced: $1,485.00
- Paid: $0.00

## Implementation Plan

### Phase 1: Update Invoice Generation (Now)
- ✅ Generate PDF automatically
- ⬜ Update session status to "Created"
- ⬜ Add Invoice # to session
- ⬜ Add invoice file link

### Phase 2: Send Invoice (Next)
- ⬜ Create send_invoice.py script
- ⬜ Email automation (AppleScript or Python)
- ⬜ Update status to "Sent"
- ⬜ Calculate payment due date

### Phase 3: Payment Tracking (Later)
- ⬜ Mark invoice as paid
- ⬜ Move to Paid Invoices folder
- ⬜ Update Consulting Dashboard analytics

### Phase 4: Dashboard Analytics (Later)
- ⬜ Auto-generate outstanding work summary
- ⬜ Track overdue invoices
- ⬜ Revenue reporting

## Script Responsibilities

**generate_invoice_with_line_items.py:**
- Extract session data
- Generate invoice HTML/PDF
- **Update session: Invoice → "Created"**
- **Add Invoice # and file link**

**send_invoice.py:** (To be created)
- Find invoices with status "Created"
- Compose email with attachment
- **Update session: Invoice → "Sent"**
- **Add sent date and due date**

**mark_invoice_paid.py:** (To be created)
- Mark invoice as paid
- Move PDF to archive
- **Update session: Invoice → "Paid"**
- **Add paid date**

**update_consulting_dashboard.py:** (To be created)
- Scan all client dashboards
- Generate summary statistics
- Update Consulting_Dashboard.md

## Example Session After Full Workflow

```markdown
#### 📆 Monday 20 Oct 2025
**Together:** [06:00] to [12:00]  
**Standalone:** [13:00] to [14:00]  
**Invoice:** Paid ✅
**Invoice #:** [BF20102025](../../../Invoices/Paid%20Invoices/2025/Q4/Bronwyn_Fitzpatrick_20102025.pdf)
**Invoice Sent:** 23/10/2025
**Invoice Paid:** 05/11/2025
**Payment Due:** 22/11/2025 (paid early!)

**Invoice Line Items:**
- 20/10/2025: End-user Support. Systems configuration. (6.0 hours)
- 20/10/2025: Remote Support. Software updates. (1.0 hours)
```

## Questions to Decide

1. **Should invoice generation automatically update the dashboard?**
   - Pro: Fully automated, no manual steps
   - Con: Can't preview before committing
   - **Recommendation:** Yes, auto-update after PDF is generated

2. **How to handle combined invoices (multiple sessions)?**
   - All sessions get same Invoice #
   - All sessions updated to "Created" together
   - **Recommendation:** Update all selected sessions

3. **Manual override for status?**
   - Allow manual editing of status fields
   - Scripts should respect manual changes
   - **Recommendation:** Yes, scripts check before overwriting

4. **Where to track in Consulting_Dashboard?**
   - Separate section for each status
   - Summary at top
   - **Recommendation:** Both - summary + detailed sections
