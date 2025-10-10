# Context for Next Session: Invoice System & Automation

**Date:** 2025-10-10  
**Time:** 07:57 CEST  
**Status:** User at client meeting, returning in ~2 hours

---

## 🎯 **Where We Are**

### **Just Completed:**
1. ✅ Client data reorganization (6 clients)
2. ✅ Invoice HTML generation system (v2 with improved formatting)
3. ✅ Strategic documentation (4 comprehensive guides)
4. ✅ Architecture design (cross-platform, portable)
5. ✅ Session summary created

### **Current State:**
- Working invoice generation: `test_invoice_v2.py`
- Example created: `invoice_10102025Boyce.html` ($825.00)
- All client histories merged properly
- Documentation complete and committed

---

## 🚀 **Next Steps (Agreed Priority)**

### **Phase 1: Core Invoice System** (Start when user returns)

**1. Parse work_log_2025.md Automatically** (2-3 hours)
```python
# Need to build:
def extract_billable_entries(work_log_file):
    """
    Parse work_log_2025.md and extract:
    - Date
    - Hours
    - Description
    - Return list of billable items
    """
```

**Example Input** (from `Tim_Boyce/work_log_2025.md`):
```markdown
## October
### 09 October 2025 - 1.75 hours
- Update iPhone to iOS 26
- Update iPad to iOS 26
- Sort Bigpond email issue

### 06-07 October 2025 - 5.75 hours
- OSX Tahoe upgrade
- Systems configuration
```

**Expected Output:**
```python
[
    {
        'date': '09/10/2025',
        'hours': 1.75,
        'description': 'End-user Support. Remote Support. iOS upgrades...'
    },
    {
        'date': '06-07/10/2025',
        'hours': 5.75,
        'description': 'Remote Support. OSX Tahoe upgrade. Systems configuration...'
    }
]
```

**2. Create Email Template System** (1 hour)

**Templates Needed:**
- `templates/email_invoice.txt` - Invoice delivery
- `templates/email_quarterly_followup.txt` - Quarterly checkup
- `templates/email_os_upgrade.txt` - Annual OS upgrade
- `templates/email_adhoc.txt` - Security/news updates

**Template Format:**
```
Subject: {{SUBJECT}}

Dear {{CLIENT_NAME}},

{{BODY}}

{{SIGNATURE}}
```

**User's Signature:**
```
Kind Regards,

Len Gillespie
Len Gillespie Consulting Services
Talk to me about what you need

Mob: ‭+421 918 447 298‬
Email: len.gillespie@me.com

NOTICE: This email and any attachments transmitted with it are confidential...
```

**3. Build AppleScript for Mail.app** (1 hour)

**Script:** `scripts/send_email.scpt`

**Functionality:**
- Read template file
- Replace variables (CLIENT_NAME, etc.)
- Get client email from profile
- Open Mail.app with pre-filled email
- Attach PDF if provided
- Leave open for user review
- User hits Send manually

**4. Test End-to-End** (1 hour)
- Generate invoice for Tim Boyce
- Create email from template
- Open Mail.app
- Verify all fields correct
- Test with 1-2 other clients

---

## 📋 **Important User Preferences**

### **Email System:**
- ✅ Templates stored outside Mail.app
- ✅ Pre-fill: recipient, subject, body, signature
- ✅ User makes minor edits before sending
- ✅ **Always review before sending** (critical requirement)
- ✅ No accidental sends

### **Calendar Integration:**
- User currently uses Apple Calendar with recurring appointments
- Considering Obsidian Calendar plugin
- Will share screenshots when returns
- Wants 1-2 weeks advance notice for follow-ups

### **Client .md File = Source of Truth:**
- Pre-filled sections with dates
- Obsidian/scripts read from this
- All interactions logged here
- Queryable by Dataview and AI

### **Bronwyn Special Case:**
- Weekly sessions (no quarterly cycle)
- .pages Task List → manual copy/paste to .md
- Incremental updates during/after sessions

### **AI Integration:**
- Claude assists daily workflow
- Helps with invoice extraction (2,000+ PDFs)
- Assists email composition
- User maintains manual control

### **Documentation:**
- Document everything in detail
- Workflow diagrams essential
- Presentable to others
- Wife may use on Windows (low priority)

---

## 🔧 **Technical Context**

### **What's Installed:**
- macOS Tahoe (latest)
- Python 3.13
- pandoc 3.8.2
- pdfplumber 0.11.7
- reportlab 4.4.3
- Obsidian (multiple plugins)

### **What Works:**
- HTML invoice generation (`generate_invoice_v2.py`)
- Browser print-to-PDF
- Client data structure
- Comprehensive documentation

### **What's Next:**
- Automatic data extraction from .md
- Email template system
- AppleScript integration
- Obsidian buttons

---

## 📊 **User's Business Context**

### **Invoice Frequency:**
- 4-10 invoices per month
- Not high volume
- Automation for quality, not speed
- Professional follow-ups important

### **Client Base:**
- 6 clients (5 active + 1 archived)
- Quarterly checkups (except Bronwyn)
- Annual OS upgrade discussions
- Ad-hoc requests via SMS/email

### **Communication Types:**
1. **Invoices** - After work sessions
2. **Quarterly Follow-ups** - Every 3 months, 1-2 weeks advance
3. **Annual OS Upgrades** - Before public release (user beta tests)
4. **Ad-hoc Updates** - Security, news, software recommendations

### **Historical Data:**
- 2,013 PDF invoices (1999-2025)
- Need to extract for financial analysis
- AI will help with this task

---

## 🎯 **User's Vision**

### **Workflow:**
```
OLD: DP Paper → Email reminder → Manual calendar → Apple Calendar
NEW: Obsidian → Client .md file → Auto-generate → Review → Send
```

### **Key Principles:**
1. Client .md file = source of truth
2. Obsidian = visual dashboard
3. Scripts = automation layer
4. AI = assistant (not required)
5. Manual control maintained

### **End Goal:**
- Update client .md file in Obsidian
- Click button to generate invoice
- Click button to prepare email
- Review and send
- All logged automatically

---

## 💬 **Questions User Will Answer (When Returns)**

1. Share Apple Calendar screenshots for integration discussion
2. Share past follow-up email examples for template creation
3. Confirm email template wording and tone
4. Decide on Obsidian Calendar vs Apple Calendar sync

---

## 📁 **File Locations**

### **Client Data:**
```
/Apex_Next/Projects/Consulting/Clients/
├── Bronwyn_Fitzpatrick/
├── Tim_Boyce/
├── Alison_Hickey/
├── Jennifer_Hole/
└── Elizabeth_Calnan/
    ├── client_history_complete.md
    ├── work_log_2025.md
    └── profile.md
```

### **Scripts:**
```
/Apex_Next/Projects/Consulting/scripts/
├── generate_invoice_v2.py      ← Production script
├── test_invoice_v2.py          ← Test script
└── extract_invoice_data.py     ← For historical PDFs
```

### **Documentation:**
```
/Apex_Next/Projects/Consulting/
├── INVOICE_SYSTEM_COMPLETE.md
├── INVOICE_WORKFLOW.md
├── WORKFLOW_STRATEGY.md
└── AUTOMATION_STRATEGY.md
```

### **Templates (To Create):**
```
/Apex_Next/Projects/Consulting/templates/
├── email_invoice.txt
├── email_quarterly_followup.txt
├── email_os_upgrade.txt
└── email_adhoc.txt
```

---

## 🔍 **Code Snippets to Remember**

### **Current Invoice Generation:**
```python
# test_invoice_v2.py
client_info = {
    'name': 'Tim Boyce',
    'address': ['15 Bromborough Road', 'Roseville, NSW 2069'],
    'phone': '9416 2730',
    'mobile': '0407 336 535',
    'email': 'tim.boyce@icloud.com'
}

line_items = [
    {
        'date': '06-07/10/2025',
        'hours': 5.75,
        'description': 'Remote Support. OSX Tahoe upgrade...'
    }
]

invoice_html = generator.generate_invoice_html(
    client_info, line_items, invoice_number, invoice_date
)
```

### **What We Need to Build:**
```python
# Auto-extract from work_log_2025.md
def parse_work_log(file_path):
    """Parse work log and return billable entries"""
    # Read file
    # Find entries with hours
    # Extract date, hours, description
    # Return structured data
    pass

# Email template system
def prepare_email(template_name, variables):
    """Load template and replace variables"""
    # Read template file
    # Replace {{VARIABLE}} with values
    # Return email content
    pass

# AppleScript integration
def open_mail_with_email(recipient, subject, body, attachment=None):
    """Open Mail.app with pre-filled email"""
    # Call osascript
    # Pre-fill all fields
    # Attach PDF if provided
    # Open for user review
    pass
```

---

## 🎓 **Key Learnings from This Session**

1. **HTML is stable** - Safe for long-term invoice storage
2. **Browser PDF is best** - For manual workflows with verification
3. **Obsidian is powerful** - But needs external scripts for system integration
4. **AppleScript bridges gap** - Between Obsidian and macOS apps
5. **Cross-platform needs planning** - Universal layer + platform adapters
6. **Templates are flexible** - Easy to maintain and customize
7. **User verification critical** - Always review before sending
8. **Documentation prevents loss** - Comprehensive guides preserve context

---

## ⚠️ **Critical Requirements**

### **Must Have:**
- ✅ User reviews all emails before sending
- ✅ Client .md file is source of truth
- ✅ Manual control maintained (can work without AI/Obsidian)
- ✅ Everything documented in detail
- ✅ Workflow diagrams for clarity

### **Nice to Have:**
- ⏳ Full automation (later phase)
- ⏳ Windows support (low priority)
- ⏳ Batch processing (if needed)

---

## 📝 **Session Handoff**

**When user returns:**
1. Confirm priorities (Phase 1 tasks)
2. Start with parsing work_log_2025.md
3. Create email templates
4. Build AppleScript for Mail.app
5. Test end-to-end workflow

**User will provide:**
- Apple Calendar screenshots
- Past follow-up email examples
- Feedback on template wording
- Calendar integration preferences

**Expected Duration:**
- Parsing script: 1-2 hours
- Email templates: 1 hour
- AppleScript: 1 hour
- Testing: 1 hour
- **Total: 4-5 hours**

---

**Status:** ✅ Ready for Phase 1 implementation  
**Next:** Parse work_log_2025.md automatically  
**User Returns:** ~2 hours (around 10:00 CEST)
