# Invoice System - Central Reference

**Date:** 12/10/2025  
**Purpose:** Invoice organization and viewing guide

---

## 📁 **Invoice Location**

**Invoices are stored per-client:**

```
Projects/Consulting/Clients/
  ├── Tim_Boyce/invoices/
  ├── Bronwyn_Fitzpatrick/invoices/
  ├── Elizabeth_Calnan/invoices/
  └── [Other clients]/invoices/
```

**Why per-client?**
- All client data in one place
- Easy to find client's invoice history
- Logical organization

**This folder** (`Projects/Consulting/Invoices/`) is for:
- Invoice templates
- Documentation
- Reference

---

## 📄 **Viewing Invoices**

### **Method 1: Obsidian (Recommended)**

1. Open Obsidian
2. Navigate to invoice file (e.g., `invoice_10102025TBoyce.md`)
3. Switch to **Reading View** (Cmd+E or click book icon)
4. HTML/CSS will render properly

### **Method 2: Browser (For Printing)**

1. Open invoice .md file in text editor
2. Copy all content
3. Create new HTML file:
   ```bash
   # Save as invoice.html
   ```
4. Paste content
5. Open in browser (Chrome, Safari, Firefox)
6. Print to PDF or printer

### **Method 3: Marked 2 (macOS App)**

1. Open invoice .md file in Marked 2
2. Renders HTML/CSS automatically
3. Export to PDF or print

---

## 🖨️ **Printing to PDF**

### **From Browser:**

1. Open invoice HTML in browser
2. File → Print (Cmd+P)
3. Destination: **Save as PDF**
4. Paper size: **A4**
5. Margins: **Default**
6. Save

### **From Obsidian:**

1. Open invoice in Reading View
2. Right-click → Print
3. Or use Obsidian PDF export plugin

---

## 📋 **Invoice Format Changes (12/10/2025)**

**Applied to all new invoices:**

- ✅ Title larger (18pt) and bold
- ✅ Hours column right-aligned (lines up)
- ✅ Reduced spacing between sections
- ✅ Client details single block (using `<br>`)
- ✅ Borders around yellow sections
- ✅ Line above Hours/Details table
- ✅ Bottom section has border
- ✅ Extended for A4 layout (min-height: 400px)
- ✅ Paid/Due positioned toward bottom
- ✅ Due amount bold
- ✅ "Thank you for your Business!" bold
- ✅ Professional A4 print layout

---

## 🎨 **Customization**

**To change colors:**
- Yellow sections: `background-color: #E8F4A3;`
- Borders: `border: 1px solid #E8E8E8;`

**To change spacing:**
- Section margins: `margin: 10px 0;`
- Bottom section height: `min-height: 400px;`

**To change fonts:**
- Title: `font-size: 18pt;`
- Paid/Due: `font-size: 14pt;`

---

## 📝 **Template**

Use `invoice_10102025TBoyce.md` as template for new invoices:

1. Copy file
2. Rename with new date and client
3. Update:
   - Date
   - Invoice number
   - Client details
   - Hours/Details table
   - Amounts (Paid/Due)

---

## ✅ **Checklist Before Sending**

- [ ] Date correct
- [ ] Invoice number unique
- [ ] Client details correct
- [ ] Hours calculated correctly
- [ ] Rate correct ($110)
- [ ] Total amount correct
- [ ] Paid amount correct (usually $0.00)
- [ ] Due amount correct (Total - Paid)
- [ ] Printed to PDF
- [ ] PDF looks good on A4
- [ ] Ready to email

---

**Questions?** See main invoice documentation or ask AI.
