# Outstanding Invoices - Current Status

**Last Updated:** 25/10/2025

## Active Outstanding Invoices

### Bronwyn Fitzpatrick - 20 Oct 2025 Session
**Invoice Number:** BF_20102025
**Sessions:** 20/10/2025 only
**Amount:** $770.00 (7.0 hours @ $110/hr)
**Breakdown:**
- 6.0 hours: Together session (06:00-12:00)
- 1.0 hour: Standalone (13:00-14:00)
**Status:** Sent
**Sent Date:** 25/10/2025
**Due Date:** 24/11/2025 (30 days)
**Notes:** Generated & tested as part of workflow validation

### Bronwyn Fitzpatrick - 13 Oct 2025 Session
**Invoice Number:** BF_13102025
**Sessions:** 13/10/2025 only
**Amount:** $742.50 (6.75 hours @ $110/hr)
**Breakdown:**
- 5.75 hours: Together session (07:00-12:45)
- 1.0 hour: Standalone (13:45-14:45)
**Status:** Sent
**Sent Date:** 25/10/2025
**Due Date:** 24/11/2025 (30 days)
**Notes:** Generated & tested as part of workflow validation

## Paid Invoices (October 2025)

### Bronwyn Fitzpatrick - Week ending 08/10/2025
**Invoice:** BF08102025
**Sessions:** 06/10/2025 (5.25 hrs) + 08/10/2025 (1.25 hrs)
**Amount:** $715.00 (6.50 hours @ $110/hr)
**Status:** Paid
**Sent Date:** 14/10/2025
**Paid Date:** 14/10/2025
**Notes:** Combined invoice for two sessions

## Pending / Not Yet Invoiced

### Alison Hickey
**Invoice Status:** Not yet invoiced
**Latest Session:** 10/10/2025
**Notes:**
- Client not yet fully onboarded
- No dashboard file created yet
- To be addressed in future session

## Historical Note

**All invoices prior to 03/10/2025:**
- Have been invoiced and emailed
- Have been paid
- No outstanding amounts from September or earlier
- Total invoiced since 1999: 1000+ invoices in Paid/ folder

## Design Notes

**How This File Is Used:**
1. You manually update this file when invoices are sent/paid
2. Dashboard checkboxes (Bronwyn_Fitzpatrick.md) also track Created/Sent/Paid
3. This file serves as secondary tracking for reference
4. Scripts automate generation + email setup, you track status manually

**Format:**
- Status field: Outstanding (not yet sent) → Sent (awaiting payment) → Paid (received)
- Due Date: Automatically 30 days from sent date
- Amount: Calculated as hours × $110/hour rate

## Workflow Validation (25/10/2025)

✅ **Tested:**
- Generate invoice from session data (automatic HTML + PDF)
- Send invoice via Mail.app (pre-filled email)
- Move PDF to Sent folder (after confirmation)
- Update dashboard checkboxes
- Track in this outstanding invoices file

✅ **Confirmed:**
- Workflow is production-ready for Bronwyn
- Can be deployed for other clients (Tim, Elizabeth)
- Invoices are properly tracked in git
- All line items extracted correctly from dashboard

---

**File Location:** `/Users/len/Apex_Next/Users/Len/Projects/Consulting/Clients/OUTSTANDING_INVOICES.md`

**Related Files:**
- `Bronwyn_Fitzpatrick.md` - Dashboard with session data and checkboxes
- `Scripts/README.md` - Complete workflow documentation
- `Scripts/generate_invoice_with_line_items.py` - Invoice generation
- `Scripts/send_invoice.py` - Email sending

**Next Update:** When next invoice is sent (after 27/10/2025 session)
