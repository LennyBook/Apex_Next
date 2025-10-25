# Invoice Tracker

**Purpose:** Central view of all invoices across all clients  
**Updated:** 12/10/2025

---

## 📊 **All Invoices**

This will become an **Obsidian Base** that automatically aggregates all invoices from client folders.

**For now, manual tracking:**

### **Outstanding Invoices**

| Client | Invoice Date | Amount | Due Date | Status | Location |
|--------|--------------|--------|----------|--------|----------|
| Tim Boyce | 10/10/2025 | $825.00 | 09/11/2025 | Outstanding | [[Tim_Boyce/invoices/invoice_10102025]] |

### **Paid Invoices (Recent)**

| Client | Invoice Date | Amount | Paid Date | Location |
|--------|--------------|--------|-----------|----------|
| - | - | - | - | - |

---

## 🎯 **When Obsidian Bases is Setup**

**This file will become a Base that:**

1. **Automatically finds** all invoice files in `Clients/*/invoices/`
2. **Extracts data:**
   - Client name (from folder)
   - Invoice date
   - Amount due
   - Paid amount
   - Status (Outstanding/Paid)
3. **Displays in table** with sorting/filtering
4. **Allows inline editing** (mark as paid, update amounts)
5. **Shows totals:**
   - Total outstanding
   - Total paid this month
   - Total paid this quarter

**Views:**
- **Outstanding** - All unpaid invoices
- **This Month** - All invoices this month
- **This Quarter** - All invoices this quarter
- **By Client** - Grouped by client
- **All** - Complete history

---

## 📋 **Manual Process (Until Bases Setup)**

**To track invoices:**

1. **Create invoice** in client's invoices folder
2. **Add row** to "Outstanding Invoices" table above
3. **When paid:**
   - Move row to "Paid Invoices" table
   - Update paid date
   - Update client's work_log with payment note

**To see all outstanding:**
- Check this file's "Outstanding Invoices" table

**To see client's invoice history:**
- Go to: `Clients/[ClientName]/invoices/`

---

## 🚀 **Next Steps**

1. **Enable Obsidian Bases** (Settings → Core plugins → Bases)
2. **Create Invoice Base:**
   - Source: `Clients/*/invoices/*.md`
   - Fields: client, date, amount, paid, status
   - Views: Outstanding, This Month, By Client
3. **Replace this manual table** with Base embed
4. **Add buttons:**
   - "Mark as Paid"
   - "Send Reminder"
   - "Generate Invoice"

---

## 💡 **Benefits of Base System**

**Automatic:**
- No manual table updates
- Always current
- No duplicate data

**Visual:**
- Sort by any column
- Filter by status/client/date
- See totals instantly

**Actionable:**
- Click to open invoice
- Inline edit to mark paid
- One-click actions (buttons)

**Comprehensive:**
- See all invoices at once
- Track payment status
- Monitor outstanding amounts
- Analyze revenue trends

---

**This is exactly what Bases is designed for!**
