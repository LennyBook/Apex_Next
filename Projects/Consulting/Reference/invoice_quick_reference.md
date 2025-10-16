# Invoice System - Quick Reference Card

## Session Entry Template (Copy & Paste)

```markdown
### Week of DD/MM/YYYY
**Session:** DD/MM/YYYY  
**Time:** H:MM AM/PM - H:MM PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice Date Override:**  
**Invoice Status:** Not Created  
**Invoice Sent:**  
**Invoice Paid:**  
**Payment Due:**

**Tasks:**
- [ ] Task 1

**Completed:**
- [x] Completed task ✅ YYYY-MM-DD
```

## Invoice Status Values

| Status | Meaning | Next Action |
|--------|---------|-------------|
| `Not Created` | Session done, no invoice yet | Generate invoice |
| `Created` | Invoice file exists | Send to client |
| `Sent` | Invoice emailed | Wait for payment |
| `Paid` | Payment received | Done! |

## Invoice Date Override

### Leave Blank (Default)
```markdown
**Invoice Date Override:**
```
→ Uses session date

### Specify Date
```markdown
**Invoice Date Override:** 18/10/2025
```
→ Uses 18/10/2025 instead of session date

### Weekly Billing (Multiple Sessions)
```markdown
### Week of 06/10/2025
**Invoice Date Override:** 08/10/2025

### Week of 08/10/2025
**Invoice Date Override:** 08/10/2025
```
→ Creates single invoice `BF08102025`

## Quick Workflows

### Generate Invoice (AI Command)
```
"Generate invoice for Bronwyn's session on 13/10/2025"
```

### Send Invoice (Manual)
1. Open HTML in Safari
2. ⌘+P → Save as PDF
3. Email to client
4. Update task file:
   ```markdown
   **Invoice Status:** Sent
   **Invoice Sent:** 14/10/2025
   **Payment Due:** 13/11/2025
   ```

### Record Payment (Manual)
```markdown
**Invoice Status:** Paid
**Invoice Paid:** 28/10/2025
```

## Obsidian Reminders

### Session Reminder (Auto-created)
```markdown
- [ ] Session 20/10/2025 - 7:00 AM (@2025-10-20 07:00)
```

### Overdue Invoice (Auto-created when overdue)
```markdown
- [ ] Follow up: Invoice BF13102025 overdue (@2025-11-14)
```

## Common Scenarios

### Scenario: Work Monday, Invoice Friday
```markdown
**Session:** 13/10/2025
**Invoice Date Override:** 18/10/2025
```

### Scenario: Two Sessions, One Invoice
```markdown
**Session:** 06/10/2025
**Invoice Date Override:** 08/10/2025

**Session:** 08/10/2025
**Invoice Date Override:** 08/10/2025
```

### Scenario: Immediate Invoice
```markdown
**Session:** 13/10/2025
**Invoice Date Override:**  (leave blank)
```

## Browser Compatibility

| Browser | Status | Use For |
|---------|--------|---------|
| Safari | ✅ Recommended | PDF generation |
| Chrome | ⚠️ Works for 2-3 items | Preview only |

**Always use Safari for final PDF!**

## File Locations

| Item | Location |
|------|----------|
| Task File | `Clients/{Name}/📝 {Name}_Tasks_2025.md` |
| Invoice HTML | `Clients/{Name}/💰 Invoices/2025/invoice_{Number}.html` |
| Invoice PDF | Save to same folder |

## Payment Terms

- **Terms:** Net 30
- **Due Date:** Invoice Sent + 30 days
- **Overdue:** Reminder created day after due date

## Rate

**Current:** $110/hour AUD

---

**Need Help?** See full documentation:
- `INVOICE_WORKFLOW_SYSTEM.md` - Complete workflow
- `Scripts/INVOICE_GENERATION_README.md` - Technical details
- `Clients/SESSION_TEMPLATE.md` - Template with examples
