# Automation Strategy: Obsidian, Email, Calendar & Cross-Platform

**Date:** 10/10/2025 07:14 CEST  
**Purpose:** Comprehensive automation strategy for client management workflow

---

## 🎯 **Your Requirements Summary**

### **Core Needs:**
1. ✅ Invoice generation with final review before sending
2. ✅ Quarterly follow-up emails (scheduled reminders)
3. ✅ Annual OS upgrade notifications
4. ✅ Ad-hoc client communications (security, news, updates)
5. ✅ Calendar integration for appointment reminders
6. ✅ Obsidian as central dashboard
7. ✅ Cross-platform compatibility (Mac → Windows)

### **Current Workflow (Dropbox Paper):**
```
DP Paper → Email reminder → Manual calendar entry → Apple Calendar reminder
```

### **Desired Workflow (Obsidian):**
```
Obsidian → Scheduled tasks → Auto-generated emails → Calendar integration → Reminders
```

---

## 📋 **Current Invoice Scripts Explained**

### **What We've Created:**

| Script | Purpose | Status | Use |
|--------|---------|--------|-----|
| **generate_invoice.py** | Original markdown generator | ✅ Working | Deprecated (v1) |
| **generate_invoice_v2.py** | HTML generator with improved formatting | ✅ Working | **USE THIS** |
| **test_invoice_v2.py** | Test script for Tim Boyce | ✅ Working | Testing only |
| **extract_invoice_data.py** | Extract data from 2,013 historical PDFs | ✅ Ready | Historical analysis |
| **merge_client_histories.py** | Merge DP Paper + Computer_Work_2025 | ✅ Complete | One-time migration |
| **split_computer_work_2025.py** | Split into client files | ✅ Complete | One-time migration |

### **How Invoices Are Generated Now:**

**Current Process:**
```bash
# 1. Run test script (manual data entry)
python3 test_invoice_v2.py

# 2. Opens HTML in browser
# Output: invoice_10102025Boyce.html

# 3. You review in browser
# 4. Print to PDF (⌘+P)
# 5. Email manually
```

**What's Missing:**
- ❌ Automatic extraction from work_log_2025.md
- ❌ Obsidian button integration
- ❌ Email template automation
- ❌ Calendar integration

---

## 🍎 **AppleScript vs osascript - Critical Understanding**

### **What's the Difference?**

**AppleScript:**
- ✅ **Language** - The scripting language itself
- ✅ **File extension:** `.scpt` or `.applescript`
- ✅ **Editor:** Script Editor.app (built into macOS)
- ✅ **Purpose:** Automate macOS applications

**osascript:**
- ✅ **Command-line tool** - Runs AppleScript from terminal
- ✅ **Usage:** `osascript script.scpt` or `osascript -e 'tell app...'`
- ✅ **Purpose:** Execute AppleScript from shell/Python

**Relationship:**
```
AppleScript = Language (like Python)
osascript = Interpreter (like python3 command)
```

### **Example:**

**AppleScript file** (`email_invoice.scpt`):
```applescript
tell application "Mail"
    make new outgoing message with properties {subject:"Invoice"}
end tell
```

**Run from terminal:**
```bash
osascript email_invoice.scpt
```

**Run from Python:**
```python
import subprocess
subprocess.run(['osascript', 'email_invoice.scpt'])
```

**Run inline:**
```bash
osascript -e 'tell application "Mail" to activate'
```

### **For Your Use Case:**
- ✅ **Write:** AppleScript files (`.scpt`)
- ✅ **Execute:** Via `osascript` command
- ✅ **Trigger:** From Obsidian Shell Commands plugin
- ✅ **Integrate:** With Python scripts

---

## 🖥️ **Cross-Platform Compatibility Strategy**

### **Your Concern:** "Ensure Apex can be ported to Windows"

**Reality Check:**

| Component | Mac | Windows | Solution |
|-----------|-----|---------|----------|
| **Python scripts** | ✅ | ✅ | Universal (use pathlib) |
| **Shell scripts (.sh)** | ✅ | ⚠️ | Use Python instead |
| **AppleScript** | ✅ | ❌ | Platform-specific layer |
| **Markdown files** | ✅ | ✅ | Universal |
| **HTML files** | ✅ | ✅ | Universal |
| **Obsidian** | ✅ | ✅ | Universal |

### **Architecture for Portability:**

```
┌─────────────────────────────────────────────────┐
│           UNIVERSAL LAYER (Cross-platform)       │
├─────────────────────────────────────────────────┤
│  - Python scripts (.py)                          │
│  - Markdown data (.md)                           │
│  - HTML invoices (.html)                         │
│  - Obsidian vault                                │
│  - Core business logic                           │
└─────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────┐
│        PLATFORM ADAPTER LAYER (OS-specific)      │
├─────────────────────────────────────────────────┤
│  macOS:                    Windows:              │
│  - AppleScript             - PowerShell          │
│  - Mail.app integration    - Outlook integration │
│  - Calendar.app            - Windows Calendar    │
│  - Finder                  - Explorer            │
└─────────────────────────────────────────────────┘
```

### **Implementation:**

**Core Script** (universal):
```python
# generate_invoice.py - Works on Mac AND Windows
def generate_invoice(client_data):
    # Business logic here
    return html_invoice
```

**Platform Adapter** (OS-specific):
```python
# email_adapter.py
import platform

def send_email(to, subject, body, attachment):
    if platform.system() == 'Darwin':  # macOS
        return send_via_applescript(to, subject, body, attachment)
    elif platform.system() == 'Windows':
        return send_via_powershell(to, subject, body, attachment)
```

**Benefits:**
- ✅ Core logic portable
- ✅ Easy to add Windows support later
- ✅ Clean separation of concerns
- ✅ Test on one platform, deploy on both

---

## 📧 **Email Automation Strategy**

### **Your Email Template:**

```
Dear [CLIENT_NAME],

Please find attached invoice for [SERVICES_DESCRIPTION].

Thank you.

Please use banking details as below:
Leonard Keith Gillespie
Account Number 205460753
BSB Code 774-001

Kind Regards,

Len Gillespie
Len Gillespie Consulting Services
Talk to me about what you need

Mob: ‭+421 918 447 298‬
Email: len.gillespie@me.com

NOTICE: This email and any attachments transmitted with it are confidential...
```

### **Implementation:**

**1. Template File** (`templates/email_invoice.txt`):
```
Dear {{CLIENT_NAME}},

Please find attached invoice for {{SERVICES_DESCRIPTION}}.

Thank you.

Please use banking details as below:
Leonard Keith Gillespie
Account Number 205460753
BSB Code 774-001

Kind Regards,

Len Gillespie
Len Gillespie Consulting Services
Talk to me about what you need

Mob: ‭+421 918 447 298‬
Email: len.gillespie@me.com

NOTICE: This email and any attachments transmitted with it are confidential. They may contain confidential information, legally privileged information or copyright material and are intended for the sole use of the individual or entity to whom they are addressed. If you are not the addressee, you should not read, copy, print, use or disclose the information. If you have received this email in error, please contact the originator immediately by return email and delete the message. This notice should not be deleted or altered.
```

**2. Python Script** (`scripts/prepare_invoice_email.py`):
```python
#!/usr/bin/env python3
"""
Prepare invoice email with template
"""

def prepare_invoice_email(client_name, services_description, invoice_pdf):
    """Generate email content from template"""
    
    # Read template
    with open('templates/email_invoice.txt', 'r') as f:
        template = f.read()
    
    # Replace placeholders
    email_body = template.replace('{{CLIENT_NAME}}', client_name)
    email_body = email_body.replace('{{SERVICES_DESCRIPTION}}', services_description)
    
    return email_body
```

**3. AppleScript** (`scripts/send_invoice_email.scpt`):
```applescript
-- Send Invoice Email via Mail.app
-- Usage: osascript send_invoice_email.scpt <recipient> <subject> <body_file> <pdf_file>

on run argv
    set recipientEmail to item 1 of argv
    set emailSubject to item 2 of argv
    set bodyFile to item 3 of argv
    set pdfFile to item 4 of argv
    
    -- Read body from file
    set emailBody to read POSIX file bodyFile as «class utf8»
    
    tell application "Mail"
        set newMessage to make new outgoing message with properties {subject:emailSubject, visible:true}
        
        tell newMessage
            make new to recipient with properties {address:recipientEmail}
            set content to emailBody
            
            -- Attach PDF
            make new attachment with properties {file name:POSIX file pdfFile} at after the last paragraph
        end tell
        
        activate
    end tell
end run
```

**4. Obsidian Button:**
```markdown
# Tim Boyce

`button-email-invoice` Email Invoice
```

**Button runs:**
```bash
python3 scripts/email_invoice_workflow.py Tim_Boyce
```

**Workflow script:**
```python
#!/usr/bin/env python3
import sys
import subprocess
from pathlib import Path

client_name = sys.argv[1]

# 1. Get client email from profile
client_email = get_client_email(client_name)

# 2. Find latest invoice
invoice_pdf = find_latest_invoice(client_name)

# 3. Generate email body
services = "recent consulting services"
email_body = prepare_invoice_email(client_name, services, invoice_pdf)

# 4. Save body to temp file
body_file = '/tmp/email_body.txt'
with open(body_file, 'w') as f:
    f.write(email_body)

# 5. Open Mail.app with pre-filled email
subprocess.run([
    'osascript',
    'scripts/send_invoice_email.scpt',
    client_email,
    'Invoice from Len Gillespie Consulting Services',
    body_file,
    invoice_pdf
])

print(f"✓ Email prepared for {client_name}")
print(f"✓ Review and send from Mail.app")
```

---

## 📅 **Calendar Integration Strategy**

### **Your Current System:**
```
DP Paper reminder → Email → Manual calendar entry → Apple Calendar reminder
```

### **Proposed System:**

**Option 1: Obsidian Calendar Plugin (Recommended)**

**Benefits:**
- ✅ All in Obsidian (no external app)
- ✅ Markdown-based events
- ✅ Visual calendar view
- ✅ Integrates with daily notes
- ✅ Can query with Dataview

**How it works:**
```markdown
# Tim Boyce - work_log_2025.md

## Scheduled Maintenance

- [ ] 2025-10-15 Quarterly checkup @calendar
- [ ] 2026-01-15 Quarterly checkup @calendar
- [ ] 2025-09-15 macOS Sequoia upgrade discussion @calendar
```

**Obsidian Calendar plugin:**
- Shows these on visual calendar
- Reminds you when date approaches
- Can click to open client file

**Option 2: Sync with Apple Calendar**

**Using iCal format:**
```python
# scripts/sync_to_apple_calendar.py
import subprocess
from icalendar import Calendar, Event

def create_calendar_event(client_name, date, description):
    """Create Apple Calendar event via AppleScript"""
    
    script = f'''
    tell application "Calendar"
        tell calendar "Apex Clients"
            make new event with properties {{
                summary:"{client_name} - {description}",
                start date:date "{date} 10:00:00",
                end date:date "{date} 11:00:00"
            }}
        end tell
    end tell
    '''
    
    subprocess.run(['osascript', '-e', script])
```

**Option 3: Hybrid Approach (Best)**

```
Obsidian Calendar (primary)
    ↓
Daily review in Obsidian
    ↓
Click button to sync important events
    ↓
Apple Calendar (backup reminders)
```

---

## 📨 **Follow-Up Email Automation**

### **Your Use Cases:**

1. **Quarterly Checkup** ("ful" = "Follow up from Len")
2. **Annual OS Upgrade**
3. **Ad-hoc Security/News Updates**

### **Implementation:**

**1. Client File Structure:**

```markdown
# Tim Boyce - work_log_2025.md

## Scheduled Communications

### Quarterly Checkups
- Next: 2025-10-15
- Frequency: Every 3 months
- Template: quarterly_checkup

### Annual OS Upgrade
- Next: 2025-09-15 (before macOS release)
- Template: os_upgrade_notification

### Last Communications
- 2025-07-15: Quarterly checkup
- 2025-06-01: Security update (1Password breach)
```

**2. Email Templates:**

**`templates/quarterly_checkup.txt`:**
```
Subject: Follow up from Len

Dear {{CLIENT_NAME}},

I hope this email finds you well.

It's time for our quarterly system checkup and maintenance session. During this session, we'll:

- Update macOS and all applications
- Review system performance
- Address any issues you've been experiencing
- Discuss any new features or improvements
- Ensure your security settings are current

Please let me know your availability over the next few weeks, and we can schedule a time that works for you.

Looking forward to catching up!

Best regards,
Len
```

**`templates/os_upgrade_annual.txt`:**
```
Subject: macOS {{OS_VERSION}} - Upgrade Discussion

Dear {{CLIENT_NAME}},

Apple has announced macOS {{OS_VERSION}}, which will be released publicly in {{RELEASE_MONTH}}.

I've been beta testing this version and am pleased to report that it's stable and includes several useful improvements:

{{KEY_FEATURES}}

I recommend we schedule a session to:
1. Discuss the new features
2. Ensure your system is compatible
3. Plan the upgrade timing
4. Perform the upgrade together

Please let me know your availability, and we can coordinate a convenient time.

Best regards,
Len
```

**3. Automation Script:**

**`scripts/generate_followup_email.py`:**
```python
#!/usr/bin/env python3
"""
Generate follow-up emails based on client schedule
"""

import sys
from datetime import datetime, timedelta
from pathlib import Path

def check_upcoming_communications(client_file):
    """Check if any communications are due"""
    
    # Parse client file for scheduled communications
    with open(client_file, 'r') as f:
        content = f.read()
    
    # Extract scheduled dates
    # Look for patterns like: "Next: 2025-10-15"
    
    upcoming = []
    today = datetime.now()
    
    # Check quarterly (every 3 months)
    last_quarterly = get_last_quarterly_date(content)
    if last_quarterly:
        next_quarterly = last_quarterly + timedelta(days=90)
        days_until = (next_quarterly - today).days
        
        if 0 <= days_until <= 14:  # Due within 2 weeks
            upcoming.append({
                'type': 'quarterly_checkup',
                'date': next_quarterly,
                'days_until': days_until
            })
    
    # Check annual OS upgrade (September each year)
    if today.month == 8:  # August - prepare for September
        upcoming.append({
            'type': 'os_upgrade_annual',
            'date': datetime(today.year, 9, 15),
            'days_until': (datetime(today.year, 9, 15) - today).days
        })
    
    return upcoming

def generate_email(client_name, email_type, template_vars):
    """Generate email from template"""
    
    template_file = f'templates/{email_type}.txt'
    
    with open(template_file, 'r') as f:
        template = f.read()
    
    # Replace variables
    email = template.replace('{{CLIENT_NAME}}', client_name)
    for key, value in template_vars.items():
        email = email.replace(f'{{{{{key}}}}}', value)
    
    return email

# Main execution
if __name__ == '__main__':
    client_file = sys.argv[1]
    client_name = Path(client_file).parent.name.replace('_', ' ')
    
    upcoming = check_upcoming_communications(client_file)
    
    if upcoming:
        for comm in upcoming:
            print(f"📧 {comm['type']} due in {comm['days_until']} days")
            email = generate_email(client_name, comm['type'], {})
            print(email)
            print("\n" + "="*60 + "\n")
    else:
        print("✓ No communications due")
```

**4. Obsidian Dashboard:**

**`COMMUNICATIONS_DASHBOARD.md`:**
```markdown
# Communications Dashboard

## Upcoming Follow-Ups

```dataview
TABLE
  file.name as "Client",
  next_quarterly as "Next Quarterly",
  next_annual as "Next Annual"
FROM "Projects/Consulting/Clients"
WHERE next_quarterly OR next_annual
SORT next_quarterly ASC
```

## This Week's Actions

`button-check-all-clients` Check All Clients for Due Communications

## Quick Actions

`button-quarterly-all` Generate All Quarterly Emails
`button-os-upgrade-all` Generate OS Upgrade Notifications
```

---

## 🔧 **Obsidian Capabilities - What It Can Do**

### **What Obsidian IS:**
- ✅ **Markdown editor** - Edit .md files
- ✅ **File viewer** - Display your data
- ✅ **Query engine** - Dataview plugin queries files
- ✅ **Dashboard** - Visual interface for your data
- ✅ **Plugin platform** - Extend functionality

### **What Obsidian IS NOT:**
- ❌ **System automation tool** - Can't directly control macOS
- ❌ **Email client** - Can't send emails itself
- ❌ **Calendar app** - Can't set system reminders
- ❌ **Programming IDE** - Limited scripting

### **What Obsidian CAN Access:**

**Direct Access:**
- ✅ All .md files in vault
- ✅ File metadata (dates, tags, frontmatter)
- ✅ Links between files
- ✅ Embedded images/PDFs

**Via Plugins:**
- ✅ **Shell Commands** - Run terminal commands
- ✅ **Buttons** - Trigger scripts with clicks
- ✅ **Templater** - Dynamic templates with JavaScript
- ✅ **Dataview** - Query and display data
- ✅ **Calendar** - Visual calendar from markdown
- ✅ **Tasks** - Task management and tracking

**Cannot Access:**
- ❌ System calendar directly
- ❌ Email accounts
- ❌ Browser bookmarks
- ❌ Other applications' data

### **How to Bridge the Gap:**

```
┌────────────────────────────────────────┐
│          OBSIDIAN (Dashboard)          │
│  - View data                           │
│  - Edit .md files                      │
│  - Click buttons                       │
└────────────────────────────────────────┘
                ↓
         Shell Commands Plugin
                ↓
┌────────────────────────────────────────┐
│       PYTHON/SHELL SCRIPTS             │
│  - Business logic                      │
│  - Data processing                     │
│  - Generate emails                     │
└────────────────────────────────────────┘
                ↓
         osascript / AppleScript
                ↓
┌────────────────────────────────────────┐
│         macOS APPLICATIONS             │
│  - Mail.app (send emails)              │
│  - Calendar.app (set reminders)        │
│  - Finder (file operations)            │
└────────────────────────────────────────┘
```

---

## 🎯 **Complete Workflow Architecture**

### **Invoice Workflow:**

```
1. WORK SESSION
   ↓
   Update work_log_2025.md in Obsidian
   - Add date, hours, description
   
2. GENERATE INVOICE
   ↓
   Click [Generate Invoice] button in Obsidian
   ↓
   Python script:
   - Reads work_log_2025.md
   - Extracts billable entries
   - Generates invoice_DDMMYYYYNAME.html
   - Opens in browser
   
3. REVIEW
   ↓
   Review HTML in browser
   - Verify details
   - Check calculations
   
4. CREATE PDF
   ↓
   Print to PDF (⌘+P)
   - Save to Invoices folder
   
5. EMAIL
   ↓
   Click [Email Invoice] button in Obsidian
   ↓
   Python + AppleScript:
   - Reads email template
   - Gets client email from profile
   - Opens Mail.app with pre-filled email
   - Attaches PDF
   
6. SEND
   ↓
   Review email in Mail.app
   - Make any adjustments
   - Hit Send
   
7. ARCHIVE
   ↓
   Automatic:
   - Keep .html in Invoices folder
   - Delete .pdf (can regenerate)
   - Update client file with invoice date
```

### **Follow-Up Workflow:**

```
1. DAILY REVIEW
   ↓
   Open Communications Dashboard in Obsidian
   - See upcoming follow-ups
   - Check due dates
   
2. CHECK DUE COMMUNICATIONS
   ↓
   Click [Check All Clients] button
   ↓
   Python script:
   - Scans all client files
   - Checks scheduled dates
   - Lists communications due within 2 weeks
   
3. GENERATE EMAIL
   ↓
   Click [Generate Quarterly Email] for specific client
   ↓
   Python script:
   - Loads appropriate template
   - Fills in client name
   - Generates email content
   
4. SEND EMAIL
   ↓
   Click [Send Email] button
   ↓
   AppleScript:
   - Opens Mail.app
   - Pre-fills email
   - You review and send
   
5. UPDATE RECORDS
   ↓
   Automatic:
   - Updates "Last Communications" in client file
   - Calculates next due date
   - Updates dashboard
```

### **Calendar Integration:**

```
1. SCHEDULE IN OBSIDIAN
   ↓
   Add to client file:
   - [ ] 2025-10-15 Quarterly checkup @calendar
   
2. OBSIDIAN CALENDAR PLUGIN
   ↓
   Shows on visual calendar
   - Click date to see all events
   - Click event to open client file
   
3. DAILY NOTE
   ↓
   Obsidian shows today's scheduled items
   - Reminders in daily note
   - Links to client files
   
4. OPTIONAL: SYNC TO APPLE CALENDAR
   ↓
   Click [Sync to Calendar] button
   ↓
   AppleScript:
   - Creates event in Apple Calendar
   - Sets reminder (1 day before)
   - Backup notification system
```

---

## 📦 **Recommended Implementation Order**

### **Phase 1: Core Invoice System** (This Week)
1. ✅ HTML invoice generation (DONE)
2. ⏳ Extract data from work_log_2025.md automatically
3. ⏳ Create email template system
4. ⏳ AppleScript for Mail.app integration
5. ⏳ Test end-to-end with one client

### **Phase 2: Obsidian Integration** (Next Week)
6. ⏳ Install Shell Commands plugin
7. ⏳ Install Buttons plugin
8. ⏳ Create buttons in client files
9. ⏳ Test button-triggered workflows
10. ⏳ Create Communications Dashboard

### **Phase 3: Calendar & Follow-Ups** (Following Week)
11. ⏳ Install Calendar plugin
12. ⏳ Add scheduled dates to client files
13. ⏳ Create follow-up email templates
14. ⏳ Build communication checker script
15. ⏳ Test quarterly follow-up workflow

### **Phase 4: Automation & Polish** (Later)
16. ⏳ Automate PDF generation (optional)
17. ⏳ Batch email generation
18. ⏳ Analytics dashboard
19. ⏳ Historical invoice extraction
20. ⏳ Windows compatibility layer

---

## 💡 **Key Decisions Needed**

### **Questions for You:**

1. **Calendar Preference:**
   - Use Obsidian Calendar only?
   - Sync to Apple Calendar as backup?
   - Both?

2. **Email Verification:**
   - Always review before sending? (Recommended: YES)
   - Trust automation for routine emails?

3. **Follow-Up Frequency:**
   - How many days notice for quarterly checkups?
   - When to send OS upgrade notifications?

4. **Bronwyn's .pages Task List:**
   - Extract manually or automate?
   - How often to sync?
   - Format in her client file?

5. **Windows Priority:**
   - Build now or later?
   - Which features need Windows support?

---

## 🚀 **Next Steps**

### **Immediate (Today):**
1. Review current HTML invoice format
2. Test browser → PDF workflow
3. Confirm email template content

### **This Week:**
4. Create email template files
5. Build AppleScript for Mail.app
6. Test invoice → email workflow
7. Extract data from work_log_2025.md automatically

### **Next Week:**
8. Set up Obsidian plugins
9. Create buttons in client files
10. Build Communications Dashboard
11. Test end-to-end workflow

---

**What would you like to tackle first?**
1. Finish invoice automation (extract from .md)?
2. Set up email templates and AppleScript?
3. Configure Obsidian plugins and buttons?
4. Design calendar integration?
5. Something else?

---

**Last Updated:** 10/10/2025 07:14 CEST  
**Status:** Strategic plan complete, ready for implementation  
**Next:** Your decision on priorities
