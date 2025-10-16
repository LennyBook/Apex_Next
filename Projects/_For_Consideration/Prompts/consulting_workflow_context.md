# Consulting Workflow Context - Apex_Next

**Last Updated:** 2025-10-10  
**Purpose:** Persistent context for consulting business automation

---

## 🎯 **System Overview**

### **Project:** Apex_Next Consulting Management System
**Goal:** Automate client management, invoicing, and communications while maintaining manual control

### **Core Principle:**
**Client .md file = Source of Truth**
- All work logged here
- All communications recorded here
- Obsidian queries this
- Scripts read from this
- AI analyzes this

---

## 👥 **Client Base**

### **Active Clients (5):**
1. **Bronwyn Fitzpatrick** - Weekly sessions, special workflow
2. **Tim Boyce** - Quarterly checkups
3. **Alison Hickey** - Quarterly checkups
4. **Jennifer Hole** - Quarterly checkups
5. **Elizabeth Calnan** - Quarterly checkups

### **Archived (1):**
6. **Rachel Hole** - No longer active

### **Client File Structure:**
```
/Clients/[Name]/
├── client_history_complete.md  ← Full archive (read-only)
├── work_log_2025.md            ← Current year (edit in Obsidian)
├── profile.md                   ← Contact/equipment info
└── communications/              ← SMS/email archives
```

---

## 📊 **Business Metrics**

### **Invoice Frequency:**
- 4-10 invoices per month
- Not high volume
- Automation for quality and professionalism

### **Communication Types:**
1. **Invoices** - After work sessions
2. **Quarterly Follow-ups** - Every 3 months, 1-2 weeks advance notice
3. **Annual OS Upgrades** - Before public release (user beta tests)
4. **Ad-hoc Updates** - Security, news, software recommendations

### **Historical Data:**
- 2,013 PDF invoices (1999-2025)
- 26 years of consulting history
- Need to extract for financial analysis

---

## 🔧 **Technical Stack**

### **Environment:**
- macOS Tahoe (latest)
- Python 3.13
- Obsidian (primary dashboard)
- Mail.app (email)
- Apple Calendar (currently, considering Obsidian Calendar)

### **Dependencies:**
- pandoc 3.8.2
- pdfplumber 0.11.7
- reportlab 4.4.3
- fpdf2 2.8.4

### **File Formats:**
- `.md` - Working data (client logs, notes)
- `.html` - Invoice source (single source of truth)
- `.pdf` - Client delivery (generated when needed)

---

## 📋 **Workflow Architecture**

### **Invoice Workflow:**
```
1. Work Session
   ↓
2. Update work_log_2025.md in Obsidian
   ↓
3. Click [Generate Invoice] button
   ↓
4. Python script:
   - Reads work_log_2025.md
   - Extracts billable entries
   - Generates invoice_DDMMYYYYNAME.html
   - Opens in browser
   ↓
5. Review HTML in browser
   ↓
6. Print to PDF (⌘+P)
   ↓
7. Click [Email Invoice] button
   ↓
8. AppleScript:
   - Opens Mail.app
   - Pre-fills email with template
   - Attaches PDF
   ↓
9. User reviews and sends
   ↓
10. Archive (keep .html, delete .pdf)
```

### **Follow-Up Workflow:**
```
1. Daily Review in Obsidian
   ↓
2. Communications Dashboard shows upcoming tasks
   ↓
3. Click [Check All Clients] button
   ↓
4. Python script scans client files for due dates
   ↓
5. Click [Generate Email] for specific client
   ↓
6. Python loads template, fills variables
   ↓
7. Click [Send Email] button
   ↓
8. AppleScript opens Mail.app with pre-filled email
   ↓
9. User reviews and sends
   ↓
10. Update client file with communication date
```

---

## 🎨 **Invoice Format Specifications**

### **Design Requirements:**
- ✅ Sans-serif fonts (modern, professional)
- ✅ Yellow header boxes (#E8F4A3)
- ✅ Bold labels (Email, Address, Home, Mobile)
- ✅ Colored email links (#0066CC)
- ✅ Reduced spacing (tight, clean layout)
- ✅ Proper address line breaks (mailing label format)
- ✅ Print-optimized CSS

### **Invoice Number Format:**
`DDMMYYYYLASTNAME` (e.g., `10102025Boyce`)

### **Rate:**
$110 AUD per hour

### **Banking Details:**
```
Leonard Keith Gillespie
Account Number 205460753
BSB Code 774-001
```

---

## 📧 **Email Templates**

### **Template Variables:**
- `{{CLIENT_NAME}}` - Client's first name
- `{{SERVICES_DESCRIPTION}}` - Brief description
- `{{SUBJECT}}` - Email subject
- `{{BODY}}` - Main content
- `{{SIGNATURE}}` - Standard signature

### **Standard Signature:**
```
Kind Regards,

Len Gillespie
Len Gillespie Consulting Services
Talk to me about what you need

Mob: ‭+421 918 447 298‬
Email: len.gillespie@me.com

NOTICE: This email and any attachments transmitted with it are confidential. They may contain confidential information, legally privileged information or copyright material and are intended for the sole use of the individual or entity to whom they are addressed. If you are not the addressee, you should not read, copy, print, use or disclose the information. If you have received this email in error, please contact the originator immediately by return email and delete the message. This notice should not be deleted or altered.
```

### **Keyboard Shortcuts:**
- `ful` → "Follow up from Len"
- `inv` → "Invoice from - Len Gillespie Consulting Services"

---

## 🔌 **Obsidian Integration**

### **Plugins Used:**
- Shell Commands (run scripts)
- Buttons (action buttons)
- Templater (dynamic templates)
- Dataview (query data)
- Calendar (visual calendar)
- Tasks (task management)

### **What Obsidian Can Do:**
- ✅ Edit .md files
- ✅ Query data with Dataview
- ✅ Visual dashboard
- ✅ Run shell commands
- ✅ Trigger scripts via buttons

### **What Obsidian Cannot Do:**
- ❌ Direct system control
- ❌ Send emails itself
- ❌ Set calendar reminders
- ❌ Access other apps directly

### **Solution:**
```
Obsidian → Shell Commands Plugin → Python/Shell Scripts → osascript → macOS Apps
```

---

## 🍎 **AppleScript Integration**

### **AppleScript vs osascript:**
- **AppleScript** = Language (like Python)
- **osascript** = Interpreter (like `python3` command)

### **Usage:**
```bash
# Run AppleScript file
osascript script.scpt

# Run inline
osascript -e 'tell application "Mail" to activate'

# From Python
subprocess.run(['osascript', 'script.scpt'])
```

### **Purpose:**
- Bridge Obsidian to macOS applications
- Open Mail.app with pre-filled emails
- Create Calendar events
- File operations

---

## 🌐 **Cross-Platform Strategy**

### **Architecture:**
```
┌─────────────────────────────────────────┐
│   UNIVERSAL LAYER (Cross-platform)      │
│   - Python scripts                      │
│   - Markdown data                       │
│   - HTML invoices                       │
│   - Obsidian vault                      │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│   PLATFORM ADAPTER (OS-specific)        │
│   macOS: AppleScript                    │
│   Windows: PowerShell (future)          │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│   SYSTEM APPS                           │
│   macOS: Mail.app, Calendar.app         │
│   Windows: Outlook, Calendar (future)   │
└─────────────────────────────────────────┘
```

### **Portability:**
- Core logic in Python (universal)
- Platform-specific adapters
- Clean separation of concerns
- Windows support: low priority, future phase

---

## 🤖 **AI Integration**

### **AI Role:**
- Claude assists daily workflow
- Helps extract data from 2,000+ PDF invoices
- Assists email composition
- Analyzes financial patterns
- Suggests improvements

### **Critical Requirement:**
**User maintains manual control**
- Can work without AI
- Can work without Obsidian
- All tasks doable manually
- AI is assistant, not requirement

---

## 📅 **Calendar System**

### **Current System:**
- Apple Calendar with recurring appointments
- Reminders trigger follow-up emails
- Manual entry after client confirms
- Next follow-up: 3 months after consultation

### **Proposed System:**
- Client .md file has scheduled dates
- Obsidian Calendar shows visual timeline
- Optional sync to Apple Calendar
- 1-2 weeks advance notice for follow-ups

### **Special Cases:**
- **Bronwyn:** Weekly sessions, no quarterly cycle
- **Others:** Quarterly checkups every 3 months

---

## 📝 **Documentation Requirements**

### **User's Philosophy:**
- Document everything in detail
- Workflow diagrams essential
- Presentable to others
- Wife may use on Windows (future)
- Want to understand "what, how, and why"

### **Documentation Created:**
1. `INVOICE_SYSTEM_COMPLETE.md` - Complete system overview
2. `INVOICE_WORKFLOW.md` - File management and workflow
3. `WORKFLOW_STRATEGY.md` - PDF generation and Obsidian integration
4. `AUTOMATION_STRATEGY.md` - Complete automation architecture

---

## 🎯 **Implementation Phases**

### **Phase 1: Core Invoice System** (Current)
1. ✅ HTML invoice generation
2. ⏳ Extract data from work_log_2025.md
3. ⏳ Email template system
4. ⏳ AppleScript for Mail.app
5. ⏳ Test end-to-end

### **Phase 2: Obsidian Integration** (Next)
6. ⏳ Shell Commands plugin
7. ⏳ Buttons plugin
8. ⏳ Button configurations
9. ⏳ Communications Dashboard

### **Phase 3: Calendar & Follow-Ups** (Later)
10. ⏳ Calendar plugin
11. ⏳ Scheduled dates in client files
12. ⏳ Follow-up email templates
13. ⏳ Communication checker script

### **Phase 4: Automation & Polish** (Future)
14. ⏳ Historical invoice extraction
15. ⏳ Analytics dashboard
16. ⏳ Batch processing
17. ⏳ Windows compatibility

---

## ⚠️ **Critical Requirements**

### **Must Have:**
- ✅ User reviews all emails before sending
- ✅ Client .md file is source of truth
- ✅ Manual control maintained
- ✅ Everything documented
- ✅ Workflow diagrams

### **User Preferences:**
- Templates stored outside Mail.app
- Pre-fill everything (recipient, subject, body, signature)
- User makes minor edits only
- Always review before sending
- No accidental sends

---

## 📊 **Key Scripts**

### **Production:**
- `generate_invoice_v2.py` - HTML invoice generator
- `extract_invoice_data.py` - Process historical PDFs

### **Testing:**
- `test_invoice_v2.py` - Test with Tim Boyce data

### **Utilities:**
- `merge_client_histories.py` - Merge DP Paper + Computer_Work
- `split_computer_work_2025.py` - Split into client files

### **To Build:**
- `parse_work_log.py` - Extract billable entries from .md
- `prepare_email.py` - Generate emails from templates
- `send_email.scpt` - AppleScript for Mail.app
- `check_communications.py` - Find due follow-ups

---

## 🔍 **Important Context**

### **User Background:**
- 26 years consulting (1999-2025)
- Moving from Dropbox Paper to Obsidian
- Uses Claude AI for daily workflow
- Values quality and professionalism
- Wants timely, professional follow-ups

### **Business Philosophy:**
- Automation for quality, not speed
- Ensure nothing overlooked
- Professional client relationships
- Maintain high standards

### **Technical Preferences:**
- Understand the system deeply
- Can maintain manually if needed
- Document for others
- Portable, well-architected code

---

## 📁 **Key File Locations**

### **Client Data:**
`/Apex_Next/Projects/Consulting/Clients/[Name]/`

### **Scripts:**
`/Apex_Next/Projects/Consulting/scripts/`

### **Templates:**
`/Apex_Next/Projects/Consulting/templates/`

### **Invoices:**
`/Apex_Next/Projects/Consulting/Invoices/`

### **Documentation:**
`/Apex_Next/Projects/Consulting/`

### **Session History:**
`/Apex_Next/System/Session_History/`

---

## 💡 **Key Insights**

1. **HTML is stable** - Safe for long-term storage
2. **Browser PDF is best** - For manual workflows
3. **Obsidian is powerful** - But needs external scripts
4. **AppleScript bridges gap** - To macOS applications
5. **Templates are flexible** - Easy to maintain
6. **User verification critical** - Always review before sending
7. **Documentation prevents loss** - Preserve context
8. **Cross-platform needs planning** - Universal + adapters

---

**Use this context when:**
- Starting new sessions about consulting workflow
- Building invoice automation
- Creating email templates
- Designing Obsidian integration
- Planning calendar system
- Discussing client management

**Last Session:** 2025-10-09 to 2025-10-10 (15 hours)  
**Next Priority:** Parse work_log_2025.md automatically  
**Status:** Phase 1 in progress
