# Obsidian Bases Setup - Invoice Tracking

**Date:** 12/10/2025  
**Priority:** HIGH - Solves your invoice tracking need  
**Time:** 30 minutes

---

## 🎯 **What You Want**

> "I would like to be easily able to see all outstanding invoices in a simple way without having to check each client's invoices folder for them."

**Solution:** Obsidian Bases

---

## 📊 **What Bases Will Give You**

**One central view showing:**
- All invoices across all clients
- Outstanding vs Paid status
- Amounts due
- Due dates
- Click to open invoice
- Sort/filter by any field
- See totals (outstanding, paid this month, etc.)

**No manual updates needed** - Bases automatically finds and displays all invoices.

---

## 🚀 **Setup Steps**

### **Step 1: Enable Bases Plugin (2 min)**

1. Open Obsidian
2. Settings (Cmd+,)
3. Core plugins
4. Find "Bases" (should be there - it's a new core plugin)
5. Toggle ON
6. Close settings

### **Step 2: Add Properties to Invoice Files (5 min)**

Each invoice needs frontmatter (YAML properties) at the top:

```markdown
---
client: Tim Boyce
invoice_date: 2025-10-10
amount_due: 825.00
amount_paid: 0.00
status: outstanding
due_date: 2025-11-09
---

<rest of invoice content>
```

**Do this for Tim Boyce's invoice now** (test with one).

### **Step 3: Create Invoice Base (10 min)**

1. Open `invoice_tracker.md`
2. Delete the manual table
3. Add Base:
   - Click "Add Base" or use command palette
   - Source: `Clients/*/invoices/*.md` (or similar pattern)
   - Select fields to display:
     - client
     - invoice_date
     - amount_due
     - amount_paid
     - status
     - due_date
4. Configure views:
   - **Outstanding:** Filter where `status = outstanding`
   - **Paid:** Filter where `status = paid`
   - **This Month:** Filter by invoice_date
5. Save Base

### **Step 4: Test (5 min)**

1. View the Base - does it show Tim Boyce's invoice?
2. Try sorting by date
3. Try filtering to Outstanding only
4. Click invoice link - does it open?
5. Try inline editing (change status to "paid")

### **Step 5: Add More Invoices (5 min)**

1. Create invoice for Bronwyn (if needed)
2. Add properties to top
3. Check if it appears in Base automatically

---

## 📋 **Invoice Property Template**

**Copy this to top of every invoice:**

```yaml
---
client: [Client Name]
invoice_date: YYYY-MM-DD
amount_due: 0.00
amount_paid: 0.00
status: outstanding
due_date: YYYY-MM-DD
notes: ""
---
```

**Status values:**
- `outstanding` - Not paid yet
- `paid` - Fully paid
- `partial` - Partially paid
- `overdue` - Past due date

---

## 🎨 **Base Views to Create**

### **View 1: Outstanding Invoices**
- Filter: `status = outstanding`
- Sort: `due_date` (ascending)
- Shows: All unpaid invoices, soonest due first

### **View 2: This Month**
- Filter: `invoice_date` in current month
- Sort: `invoice_date` (descending)
- Shows: All invoices created this month

### **View 3: By Client**
- Group by: `client`
- Sort: `invoice_date` (descending)
- Shows: Invoices grouped by client

### **View 4: All Invoices**
- No filter
- Sort: `invoice_date` (descending)
- Shows: Complete history

---

## 💡 **Advanced Features (Later)**

**Once basic Base is working:**

1. **Calculated fields:**
   - Total outstanding (sum of amount_due where status=outstanding)
   - Revenue this month
   - Revenue this quarter

2. **Buttons:**
   - "Mark as Paid" button (changes status)
   - "Send Reminder" button (opens email)
   - "Generate New Invoice" button (creates from template)

3. **Dashboard:**
   - Embed Base in main dashboard
   - Show key metrics (outstanding, paid this month)
   - Quick access to create new invoice

---

## ✅ **Success Criteria**

**You'll know it's working when:**

- [ ] You can see all invoices in one place
- [ ] You can filter to Outstanding only
- [ ] You can click to open any invoice
- [ ] New invoices appear automatically
- [ ] You can mark invoices as paid inline
- [ ] You can see total outstanding amount

---

## 🚧 **Troubleshooting**

**Base doesn't show invoices:**
- Check file path pattern matches
- Check properties are valid YAML
- Check Base source folder is correct

**Can't edit inline:**
- Check Base edit mode is enabled
- Check properties are editable

**Properties not showing:**
- Check YAML frontmatter is at very top of file
- Check YAML syntax (proper indentation, colons, quotes)

---

## 📝 **Next Session Plan**

**Tomorrow (before Bronwyn session):**

1. Enable Bases plugin (2 min)
2. Add properties to Tim Boyce invoice (3 min)
3. Create basic Invoice Base (10 min)
4. Test it works (5 min)

**Total: 20 minutes**

**Then you'll have:**
- Central invoice tracking
- No manual updates needed
- Easy to see outstanding invoices
- Foundation for automation

---

**This is exactly what you need!** Bases solves the "data together but easy to see all" problem perfectly.
