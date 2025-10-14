# Session Template with Invoice Metadata

## Standard Session Entry Format

```markdown
### Week of DD/MM/YYYY
**Session:** DD/MM/YYYY  
**Time:** H:MM AM/PM - H:MM AM/PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice Date Override:** (leave blank to use session date, or specify: DD/MM/YYYY)  
**Invoice Status:** Not Created | Created | Sent | Paid  
**Invoice Sent:** (date when emailed to client)  
**Invoice Paid:** (date when payment received)  
**Payment Due:** (auto-calculated: invoice sent date + 30 days)

**Tasks:**
- [ ] Task 1
- [ ] Task 2

**Completed:**
- [x] Completed task 1 ✅ YYYY-MM-DD
- [x] Completed task 2 ✅ YYYY-MM-DD

---
```

## Invoice Metadata Fields Explained

### Invoice Date Override
**Purpose:** Control the date shown on the invoice (affects invoice number)

**Usage:**
- **Leave blank:** Invoice uses the session date (default behavior)
- **Specify date:** Invoice uses the override date instead

**Examples:**
```markdown
**Invoice Date Override:**  
# Uses session date (e.g., 13/10/2025)

**Invoice Date Override:** 14/10/2025  
# Invoice dated 14/10/2025 even though work was 13/10/2025
```

**Common scenarios:**
- Delayed invoicing (work Monday, invoice sent Friday)
- Month-end invoicing (consolidate multiple sessions)
- Administrative corrections

### Invoice Status
**Purpose:** Track invoice lifecycle

**Values:**
- `Not Created` - Session complete, invoice not yet generated
- `Created` - Invoice HTML file generated, not yet sent
- `Sent` - Invoice emailed to client
- `Paid` - Payment received

**AI Processing:**
- Status determines what actions are needed
- Triggers reminders for overdue invoices

### Invoice Sent
**Purpose:** Record when invoice was emailed to client

**Format:** `DD/MM/YYYY` or leave blank

**Example:**
```markdown
**Invoice Sent:** 14/10/2025
```

**Triggers:**
- Calculates payment due date (sent date + 30 days)
- Starts overdue tracking countdown

### Invoice Paid
**Purpose:** Record when payment was received

**Format:** `DD/MM/YYYY` or leave blank

**Example:**
```markdown
**Invoice Paid:** 28/10/2025
```

**Effect:**
- Stops overdue reminders
- Marks invoice as complete

### Payment Due
**Purpose:** Auto-calculated deadline for payment

**Calculation:** Invoice Sent + 30 days (Net 30 terms)

**Example:**
```markdown
**Invoice Sent:** 14/10/2025
**Payment Due:** 13/11/2025  # Auto-calculated
```

**AI Processing:**
- Checks if current date > payment due date
- Creates Obsidian reminder if overdue and unpaid

## AI Processing Logic

### Invoice Generation
When AI processes sessions:
1. Check `Invoice Status`
2. If `Not Created`:
   - Extract session date, hours, description
   - Check for `Invoice Date Override`
   - Generate invoice using appropriate date
   - Update status to `Created`

### Invoice Sending
After invoice is emailed:
1. Update `Invoice Status` to `Sent`
2. Fill in `Invoice Sent` date
3. Calculate and fill `Payment Due` (sent + 30 days)

### Overdue Tracking
AI checks daily:
1. Find invoices with status `Sent`
2. Check if `current_date > Payment Due`
3. If overdue and `Invoice Paid` is blank:
   - Create Obsidian reminder: "Follow up: Invoice {number} overdue"
   - Reminder appears in Obsidian reminders section

### Payment Received
When payment received:
1. Update `Invoice Status` to `Paid`
2. Fill in `Invoice Paid` date
3. Remove any overdue reminders

## Example: Complete Invoice Lifecycle

### Step 1: Session Complete
```markdown
### Week of 13/10/2025
**Session:** 13/10/2025  
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 1 hours. Total = 6.75 hours  
**Invoice Date Override:**  
**Invoice Status:** Not Created  
**Invoice Sent:**  
**Invoice Paid:**  
**Payment Due:**
```

### Step 2: Invoice Generated
```markdown
**Invoice Status:** Created
```

### Step 3: Invoice Sent to Client
```markdown
**Invoice Status:** Sent  
**Invoice Sent:** 14/10/2025  
**Payment Due:** 13/11/2025
```

### Step 4: Payment Received
```markdown
**Invoice Status:** Paid  
**Invoice Paid:** 28/10/2025
```

## Obsidian Reminder Format

When invoice becomes overdue, AI creates:
```markdown
- [ ] Follow up: Invoice BF13102025 overdue (sent 14/10/2025, due 13/11/2025) (@2025-11-14)
```

This appears in Obsidian's reminders section alongside session reminders.

## Multi-Session Invoicing

For clients billed weekly (like Bronwyn), combine multiple sessions:

```markdown
### Week of 06/10/2025
**Session:** 06/10/2025  
**Time:** 7:00 AM - 12:00 PM = 5.00 hours + Remote 0.25 hours. Total = 5.25 hours  
**Invoice Date Override:** 08/10/2025  
**Invoice Status:** Not Created  
**Invoice Sent:**  
**Invoice Paid:**  
**Payment Due:**

---

### Week of 08/10/2025
**Session:** 08/10/2025 (Remote only)  
**Time:** Remote 1.25 hours. Total = 1.25 hours  
**Invoice Date Override:** 08/10/2025  
**Invoice Status:** Not Created  
**Invoice Sent:**  
**Invoice Paid:**  
**Payment Due:**
```

Both sessions use same override date → Combined into single invoice `BF08102025`

## Integration with Invoice Generation Script

The AI will:
1. Parse session metadata from task file
2. Extract invoice date (session date or override)
3. Call `generate_invoice.py` with appropriate parameters
4. Update `Invoice Status` to `Created`
5. Store invoice in `💰 Invoices/2025/` folder

---

**Last Updated:** October 14, 2025
