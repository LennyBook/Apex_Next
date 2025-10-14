# Invoice Workflow & Automation System

## Overview
Complete end-to-end invoice management system integrated with client task files and Obsidian reminders.

## System Components

### 1. Session Metadata (in Client Task Files)
Each session entry includes invoice tracking fields:
```markdown
**Session:** DD/MM/YYYY  
**Time:** X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice Date Override:** (optional: DD/MM/YYYY)  
**Invoice Status:** Not Created | Created | Sent | Paid  
**Invoice Sent:** (date)  
**Invoice Paid:** (date)  
**Payment Due:** (auto-calculated: sent + 30 days)
```

### 2. Invoice Generation Script
`Scripts/generate_invoice.py` - Creates HTML invoices with:
- Automatic invoice numbering
- Date override support
- Professional A4 layout
- Browser-compatible rendering

### 3. Obsidian Reminder Integration
Automatic reminders for:
- Upcoming sessions
- Overdue invoices (Payment Due date passed)

## Complete Workflow

### Phase 1: Session Completion
**Manual:** After completing client session
1. Fill in session time and hours
2. Mark tasks as completed
3. Set invoice metadata:
   ```markdown
   **Invoice Status:** Not Created
   **Invoice Date Override:** (if needed)
   ```

### Phase 2: Invoice Generation
**AI-Assisted:** When ready to invoice

**For Single Session:**
```python
# AI extracts from task file:
session_date = '13/10/2025'
hours = 6.75
description = 'End-user Support. Testing. Training.'
invoice_date_override = None  # or specific date

# AI runs:
invoice_html = generator.create_invoice(client_info, line_items, invoice_date_override)
```

**For Multiple Sessions (Weekly Billing):**
```python
# AI extracts sessions with same override date:
line_items = [
    {'date': '06/10/2025', 'hours': 5.25, 'description': '...'},
    {'date': '08/10/2025', 'hours': 1.25, 'description': '...'}
]
invoice_date_override = '08/10/2025'  # Both use this date

# Generates single invoice: BF08102025
```

**AI Updates Task File:**
```markdown
**Invoice Status:** Created
```

**Invoice Stored:**
```
Clients/{ClientName}/💰 Invoices/2025/invoice_{InvoiceNumber}.html
```

### Phase 3: Invoice Sending
**Manual:** Email invoice to client

**Steps:**
1. Open invoice HTML in Safari
2. Print to PDF (⌘+P, Margins: None)
3. Save as: `invoice_{InvoiceNumber}.pdf`
4. Email to client with standard message
5. Update task file:
   ```markdown
   **Invoice Status:** Sent
   **Invoice Sent:** 14/10/2025
   **Payment Due:** 13/11/2025  # Auto-calculated
   ```

**Future Automation (Planned):**
- AI composes email with invoice attached
- AI sends via configured email client
- AI auto-updates task file

### Phase 4: Payment Tracking
**AI Monitors:** Daily check for overdue invoices

**Logic:**
```python
if invoice_status == 'Sent' and current_date > payment_due and not invoice_paid:
    create_obsidian_reminder(
        f"Follow up: Invoice {invoice_number} overdue "
        f"(sent {invoice_sent}, due {payment_due})"
    )
```

**Reminder Appears in Obsidian:**
```markdown
- [ ] Follow up: Invoice BF13102025 overdue (sent 14/10/2025, due 13/11/2025) (@2025-11-14)
```

### Phase 5: Payment Received
**Manual:** When payment arrives

**Update Task File:**
```markdown
**Invoice Status:** Paid
**Invoice Paid:** 28/10/2025
```

**AI Actions:**
- Removes overdue reminder (if exists)
- Marks invoice complete

## Invoice Date Override Use Cases

### Scenario 1: Delayed Invoicing
**Situation:** Work done Monday, invoice sent Friday
```markdown
### Week of 13/10/2025
**Session:** 13/10/2025  # Monday
**Invoice Date Override:** 18/10/2025  # Friday
```
**Result:** Invoice dated 18/10/2025, number `BF18102025`

### Scenario 2: Weekly Consolidation
**Situation:** Two sessions, one invoice
```markdown
### Week of 06/10/2025
**Session:** 06/10/2025
**Invoice Date Override:** 08/10/2025

### Week of 08/10/2025
**Session:** 08/10/2025
**Invoice Date Override:** 08/10/2025
```
**Result:** Single invoice `BF08102025` with both sessions

### Scenario 3: Month-End Billing
**Situation:** Multiple sessions, invoice at month end
```markdown
**Session:** 15/10/2025
**Invoice Date Override:** 31/10/2025

**Session:** 22/10/2025
**Invoice Date Override:** 31/10/2025

**Session:** 29/10/2025
**Invoice Date Override:** 31/10/2025
```
**Result:** Single invoice `BF31102025` for all October work

## Obsidian Reminder Types

### Session Reminders (Existing)
```markdown
- [ ] [[#Week of 20/10/2025|Session 20/10/2025 - 7:00 AM / 3:00 PM Sydney]] (@2025-10-20 07:00)
```

### Invoice Overdue Reminders (New)
```markdown
- [ ] Follow up: Invoice BF13102025 overdue (sent 14/10/2025, due 13/11/2025) (@2025-11-14)
```

**Both appear in Obsidian's reminder section**

## AI Processing Rules

### Invoice Status Transitions
```
Not Created → Created → Sent → Paid
```

**Not Created:**
- Session complete, invoice not generated
- AI can generate invoice when requested

**Created:**
- Invoice HTML file exists
- Ready to send to client

**Sent:**
- Invoice emailed to client
- Payment tracking active
- Overdue monitoring begins

**Paid:**
- Payment received
- Invoice complete
- No further action needed

### Overdue Threshold
- **Grace period:** 0 days after Payment Due date
- **First reminder:** Day after Payment Due
- **Reminder frequency:** Daily until paid
- **Reminder format:** Obsidian task with date tag

### Multi-Session Invoice Detection
AI groups sessions when:
1. Same client
2. Same `Invoice Date Override` value
3. Status is `Not Created`
4. Sessions are chronologically adjacent

## File Locations

### Client Task Files
```
Clients/{ClientName}/📝 {ClientName}_Tasks_2025.md
```

### Generated Invoices
```
Clients/{ClientName}/💰 Invoices/2025/invoice_{InvoiceNumber}.html
```

### PDF Invoices (Manual Save)
```
Clients/{ClientName}/💰 Invoices/2025/invoice_{InvoiceNumber}.pdf
```

### Templates & Documentation
```
Clients/SESSION_TEMPLATE.md
Scripts/INVOICE_GENERATION_README.md
INVOICE_WORKFLOW_SYSTEM.md (this file)
```

## Future Enhancements

### Planned Features
1. **Automated Email Sending**
   - AI composes invoice email
   - Attaches PDF
   - Sends via Mail.app or configured client
   - Auto-updates task file

2. **Payment Reminder Escalation**
   - Day 1 overdue: Gentle reminder
   - Day 7 overdue: Follow-up reminder
   - Day 14 overdue: Urgent follow-up

3. **Invoice Analytics**
   - Monthly revenue reports
   - Client payment patterns
   - Average days to payment
   - Outstanding invoice dashboard

4. **Bank Integration**
   - Auto-detect payments
   - Match to invoices
   - Auto-update `Invoice Paid` field

5. **Multi-Currency Support**
   - USD, EUR, GBP options
   - Exchange rate tracking

## Troubleshooting

### Invoice Not Generating
**Check:**
- Session has hours filled in
- `Invoice Status` is `Not Created`
- Client info file exists and is complete

### Reminder Not Appearing
**Check:**
- `Invoice Status` is `Sent`
- `Invoice Sent` date is filled in
- `Payment Due` date is calculated
- Current date > Payment Due date
- `Invoice Paid` is blank

### Wrong Invoice Date
**Check:**
- `Invoice Date Override` field value
- If blank, uses session date
- If filled, uses override date

### Multiple Invoices for Same Work
**Check:**
- Sessions should have same `Invoice Date Override`
- AI groups by override date
- Verify sessions are marked `Not Created`

## Best Practices

### Weekly Clients (like Bronwyn)
- Use `Invoice Date Override` for last session date
- Consolidate all sessions from the week
- Send invoice on Friday or Monday
- Update all sessions to `Sent` status

### Monthly Clients
- Use month-end date as override
- Group all month's sessions
- Send on 1st of following month

### Ad-hoc Clients
- Leave `Invoice Date Override` blank
- Invoice immediately after session
- Send within 1-2 days

### Payment Follow-up
- Check Obsidian reminders daily
- Follow up within 1 day of overdue
- Be polite but persistent
- Update `Invoice Paid` immediately when received

---

**Last Updated:** October 14, 2025  
**Version:** 1.0  
**Status:** Active - Session metadata implemented, AI automation pending
