# Workflow Strategy: File Formats, PDF Generation & Obsidian Integration

**Date:** 10/10/2025 06:22 CEST  
**Purpose:** Strategic analysis of invoice workflow and Obsidian integration

---

## 🎯 Core Questions

1. **PDF Generation:** Browser vs installed tools?
2. **HTML Longevity:** Is HTML a safe long-term format?
3. **Obsidian Integration:** How to run workflows from Obsidian?
4. **Email Automation:** Generate emails with PDF attachments?
5. **End-to-End Flow:** .md → invoice → email → archive?

---

## 📊 **What's Installed on Your System**

### **PDF Tools:**
```
✅ pandoc 3.8.2          - Document converter (installed)
❌ pdflatex              - LaTeX engine (NOT installed)
❌ wkhtmltopdf           - Discontinued (NOT installed)
❌ prince                - Commercial tool (NOT installed)
```

### **Python PDF Libraries:**
```
✅ fpdf2 2.8.4           - Simple PDF generation
✅ reportlab 4.4.3       - Professional PDF creation (BEST OPTION)
✅ pdfplumber 0.11.7     - PDF text extraction
✅ weasyprint 66.0       - HTML to PDF (has dependency issues)
```

### **Native macOS:**
```
✅ Print to PDF          - Built-in, always works
✅ Safari Export         - Native PDF export
✅ Chrome Print          - What you currently use
```

---

## 🔍 **Analysis: HTML vs Markdown for Invoices**

### **HTML Longevity Concerns:**

**Your Question:** "HTML is not going anywhere but how it's handled will often change - is this a concern?"

**Answer:** Valid concern, but **HTML is actually MORE stable than you think:**

#### **HTML Stability:**
- ✅ **HTML 5 (2014)** - Current standard, extremely stable
- ✅ **Backward compatible** - HTML from 1995 still renders
- ✅ **Universal support** - Every device can read it
- ✅ **Self-contained** - Inline CSS means no external dependencies
- ✅ **Future-proof** - W3C committed to backward compatibility

#### **What Changes:**
- ❌ **CSS features** - New styling options added (doesn't break old)
- ❌ **JavaScript APIs** - Not relevant for static invoices
- ✅ **Core HTML** - Extremely stable (table, div, p, span unchanged for 20+ years)

#### **Comparison:**

| Format | Longevity | Readability | Portability | Risk |
|--------|-----------|-------------|-------------|------|
| **.md** | ✅ Excellent | ✅ Human-readable | ✅ Universal | ⚠️ Rendering varies |
| **.html** | ✅ Excellent | ⚠️ Technical | ✅ Universal | ✅ Consistent rendering |
| **.pdf** | ✅ Excellent | ❌ Binary | ✅ Universal | ✅ Fixed forever |
| **.json** | ✅ Excellent | ⚠️ Technical | ✅ Universal | ⚠️ Structure-dependent |

### **Recommendation for Invoices:**

**Use HTML as source, generate PDF for clients:**

**Why?**
1. **HTML = Source of Truth**
   - Precise formatting control
   - Consistent rendering
   - Easy to regenerate PDF
   - Can view/verify anytime

2. **PDF = Client Delivery**
   - Fixed format (won't change)
   - Professional appearance
   - Universal compatibility
   - Legal/archival standard

3. **Markdown = Working Data**
   - Client work logs
   - Notes and documentation
   - Easy to edit in Obsidian
   - Human-readable

---

## 🖨️ **PDF Generation: Browser vs Installed Tools**

### **Option 1: Browser Print-to-PDF (Current)**

**What you're doing now:**
- Chrome → Print → Save as PDF
- Using Dropbox Paper template system

**Pros:**
- ✅ Always available (no dependencies)
- ✅ Reliable and consistent
- ✅ High quality output
- ✅ No installation needed
- ✅ Preview before saving

**Cons:**
- ❌ Manual process (can't automate)
- ❌ Requires human intervention
- ❌ Can't batch process

**Best for:** Manual invoice creation (your current workflow)

---

### **Option 2: ReportLab (Python)**

**What it is:**
- Professional PDF generation library
- Industry standard (used by major companies)
- Pure Python, no external dependencies

**Pros:**
- ✅ Fully automated
- ✅ Precise control over layout
- ✅ Can generate from .md data
- ✅ Batch processing possible
- ✅ Already installed on your system

**Cons:**
- ❌ Requires coding the layout
- ❌ More complex than HTML
- ❌ Harder to preview/adjust

**Best for:** Automated invoice generation at scale

---

### **Option 3: Pandoc + LaTeX**

**What it is:**
- Academic/professional document system
- Markdown → PDF via LaTeX engine

**Pros:**
- ✅ Markdown-native
- ✅ Professional typography
- ✅ Can automate

**Cons:**
- ❌ Requires installing LaTeX (3+ GB)
- ❌ Complex to customize
- ❌ Overkill for invoices
- ❌ Steep learning curve

**Best for:** Academic papers, books (NOT invoices)

---

### **Option 4: WeasyPrint (HTML → PDF)**

**What it is:**
- Converts HTML to PDF
- CSS-based styling

**Pros:**
- ✅ HTML input (easy to design)
- ✅ Can automate
- ✅ Good for web-based layouts

**Cons:**
- ❌ Dependency issues (you experienced this)
- ❌ Requires system libraries (gobject, pango)
- ❌ Fragile on macOS

**Best for:** Linux servers (NOT recommended for your use case)

---

## 🎯 **Recommended Approach**

### **Hybrid Strategy:**

```
┌─────────────────────────────────────────────────────────┐
│                    INVOICE WORKFLOW                      │
└─────────────────────────────────────────────────────────┘

1. WORKING DATA (.md)
   ↓
   Client work logs in Obsidian
   - work_log_2025.md
   - Easy to edit and update
   
2. GENERATE INVOICE (.html)
   ↓
   Python script extracts data
   - generate_invoice_v2.py
   - Creates formatted HTML
   
3. REVIEW & APPROVE
   ↓
   Open in browser
   - Verify details
   - Check formatting
   
4. CREATE PDF (Manual or Auto)
   ↓
   Option A: Browser Print (⌘+P)
   Option B: ReportLab automation
   
5. EMAIL TO CLIENT
   ↓
   Attach PDF
   - Standard email template
   - Can automate with AppleScript
   
6. ARCHIVE
   ↓
   Keep .html (source)
   Delete .pdf (can regenerate)
```

---

## 🔧 **Obsidian Integration**

### **What Obsidian CAN Do:**

1. **View/Edit Markdown Files** ✅
   - Your client work logs
   - Notes and documentation
   - All your .md files

2. **Run Shell Commands** ✅
   - Via Shell Commands plugin
   - Execute Python scripts
   - Trigger workflows

3. **Custom Buttons** ✅
   - Buttons plugin
   - Click to generate invoice
   - Click to send email

4. **Templater** ✅
   - Dynamic templates
   - Insert data automatically
   - Create new files from templates

5. **Dataview Queries** ✅
   - Query your data
   - Show invoice history
   - Track payments

### **What Obsidian CANNOT Do:**

1. **Native PDF Generation** ❌
   - Must use external tools
   - Can trigger them via plugins

2. **Email Sending** ❌
   - Must use Mail.app or script
   - Can trigger via AppleScript

3. **Complex Automation** ❌
   - Limited scripting
   - Best to use external scripts

---

## 🚀 **Proposed Obsidian Workflow**

### **Setup:**

1. **Install Plugins:**
   - Shell Commands (run scripts)
   - Buttons (create action buttons)
   - Templater (templates)
   - Dataview (queries)

2. **Create Custom Commands:**
   ```bash
   # In Shell Commands plugin, add:
   
   Command: Generate Invoice
   Shell: python3 /path/to/generate_invoice_v2.py {{file_path}}
   
   Command: Open Invoice
   Shell: open /path/to/Invoices/invoice_{{date}}.html
   
   Command: Email Invoice
   Shell: osascript /path/to/email_invoice.scpt {{invoice_file}}
   ```

3. **Add Buttons to Client Files:**
   ```markdown
   # Tim Boyce
   
   `button-generate-invoice` Generate Invoice
   `button-email-invoice` Email Invoice
   
   ## Work Log 2025
   ...
   ```

### **Workflow from Obsidian:**

```
┌────────────────────────────────────────┐
│   OBSIDIAN INVOICE WORKFLOW            │
└────────────────────────────────────────┘

1. Open client work log in Obsidian
   - Tim_Boyce/work_log_2025.md

2. Update work entries
   - Add new session details
   - Mark hours

3. Click "Generate Invoice" button
   - Runs Python script
   - Creates HTML invoice
   - Opens in browser

4. Review invoice in browser
   - Verify details
   - Print to PDF (⌘+P)

5. Click "Email Invoice" button
   - Opens Mail.app
   - Attaches PDF
   - Pre-fills template

6. Send email
   - Review and send
   - Archive automatically
```

---

## 📧 **Email Automation**

### **Option 1: AppleScript (Recommended)**

**Create:** `/scripts/email_invoice.scpt`

```applescript
-- Email Invoice AppleScript
-- Usage: osascript email_invoice.scpt <client_name> <invoice_pdf>

on run argv
    set clientName to item 1 of argv
    set invoicePDF to item 2 of argv
    
    -- Get client email from database
    set clientEmail to getClientEmail(clientName)
    
    tell application "Mail"
        set newMessage to make new outgoing message with properties {subject:"Invoice for Services", visible:true}
        
        tell newMessage
            make new to recipient with properties {address:clientEmail}
            
            set content to "Hi " & clientName & ",

Please find attached the invoice for recent services.

Payment details are included in the invoice.

Thank you for your business!

Best regards,
Len Gillespie
Len Gillespie Consulting Services
Email: len.gillespie@me.com"
            
            -- Attach PDF
            make new attachment with properties {file name:invoicePDF as POSIX file}
        end tell
        
        activate
    end tell
end run
```

### **Option 2: Python + Mail.app**

```python
import subprocess

def send_invoice_email(client_name, client_email, invoice_pdf):
    """Send invoice via Mail.app using AppleScript"""
    
    script = f'''
    tell application "Mail"
        set newMessage to make new outgoing message with properties {{subject:"Invoice for Services"}}
        tell newMessage
            make new to recipient with properties {{address:"{client_email}"}}
            set content to "Hi {client_name},\\n\\nPlease find attached..."
            make new attachment with properties {{file name:"{invoice_pdf}" as POSIX file}}
        end tell
        activate
    end tell
    '''
    
    subprocess.run(['osascript', '-e', script])
```

---

## 📁 **Complete Workflow Architecture**

### **File Structure:**

```
/Apex_Next/Projects/Consulting/
│
├── Clients/
│   └── Tim_Boyce/
│       ├── client_history_complete.md    # Archive (read-only)
│       ├── work_log_2025.md              # EDIT HERE in Obsidian
│       ├── profile.md                    # Contact info
│       └── .obsidian/                    # Buttons config
│
├── Invoices/
│   ├── invoice_10102025Boyce.html        # Source (keep)
│   └── invoice_10102025Boyce.pdf         # Generated (temp)
│
├── scripts/
│   ├── generate_invoice_v2.py            # HTML generator
│   ├── generate_invoice_pdf.py           # ReportLab version
│   ├── email_invoice.scpt                # AppleScript
│   └── obsidian_commands.sh              # Shell commands
│
└── templates/
    ├── invoice_template.html             # HTML template
    └── email_template.txt                # Email template
```

### **Data Flow:**

```
┌─────────────────────────────────────────────────────────────┐
│                    DATA FLOW                                 │
└─────────────────────────────────────────────────────────────┘

OBSIDIAN (Dashboard)
    ↓
work_log_2025.md (Edit here)
    ↓
[Button: Generate Invoice]
    ↓
generate_invoice_v2.py
    ↓
invoice_DDMMYYYYNAME.html (Source)
    ↓
Browser (Review)
    ↓
Print to PDF (⌘+P or automated)
    ↓
invoice_DDMMYYYYNAME.pdf (Temp)
    ↓
[Button: Email Invoice]
    ↓
email_invoice.scpt
    ↓
Mail.app (Pre-filled)
    ↓
Send to Client
    ↓
Archive .html (delete .pdf)
```

---

## 🎯 **Recommendations**

### **For Your Workflow:**

1. **Keep using browser Print-to-PDF** ✅
   - Reliable, no dependencies
   - High quality
   - Easy to verify before sending

2. **Use HTML as invoice source** ✅
   - Better than .md for precise formatting
   - More stable than you think
   - Easy to regenerate PDF

3. **Integrate with Obsidian via plugins** ✅
   - Shell Commands plugin
   - Buttons for quick actions
   - Keep .md for working data

4. **Automate email with AppleScript** ✅
   - Native macOS integration
   - Pre-fill templates
   - Attach PDF automatically

5. **Consider ReportLab for future** ⏳
   - If you need full automation
   - For batch processing
   - When workflow is stable

### **Phase 1: Now (Manual)**
```
Obsidian → Edit .md → Run script → HTML → Browser → PDF → Email
```

### **Phase 2: Semi-Automated (Next)**
```
Obsidian → Click button → HTML → Auto-PDF → Click email → Send
```

### **Phase 3: Fully Automated (Future)**
```
Obsidian → Click button → PDF + Email → Done
```

---

## 🔧 **Next Steps**

### **Immediate:**
1. Test current HTML → Browser → PDF workflow
2. Verify formatting meets your needs
3. Document any adjustments

### **Short Term:**
4. Install Obsidian plugins (Shell Commands, Buttons)
5. Create custom commands for invoice generation
6. Test button-triggered workflows

### **Medium Term:**
7. Create AppleScript for email automation
8. Set up email templates
9. Test end-to-end flow

### **Long Term:**
10. Consider ReportLab for full automation
11. Build invoice analytics dashboard
12. Integrate payment tracking

---

## 💡 **Key Insights**

1. **HTML is safe** - More stable than you think, excellent for invoices
2. **Browser PDF is best** - For your use case (manual, verified)
3. **Obsidian can integrate** - Via plugins and scripts
4. **Automation is possible** - AppleScript + Python
5. **Hybrid approach wins** - Manual where needed, automated where beneficial

---

**Questions to Consider:**

1. How many invoices per month? (Determines automation value)
2. How important is verification? (Manual vs automated)
3. Comfort level with Obsidian plugins?
4. Need for batch processing?
5. Email template requirements?

---

**Last Updated:** 10/10/2025 06:22 CEST  
**Status:** Strategic analysis complete  
**Next:** Discuss and decide on implementation approach
