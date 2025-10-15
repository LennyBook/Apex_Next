# Bronwyn Fitzpatrick - Client Files Overview

**Last Updated:** 15/10/2025

---

## 📁 File Structure

### **📋 Bronwyn_Client_File.md** ⭐ PRIMARY FILE
**Purpose:** Active work - current year sessions and tasks  
**Use for:** Daily workflow, session tracking, task management

**Contains:**
- Compact client card with photo
- Quick actions (invoice, email templates)
- Internal navigation dashboard
- Upcoming sessions (next 4 weeks)
- Ongoing tasks
- Recent sessions (last 3 for context)
- Session history (2025 completed sessions)
- Notes and communications (at bottom)

**Workflow:**
1. Check upcoming sessions
2. Review ongoing tasks
3. After session: Document in Recent Sessions
4. Generate invoice when ready
5. Move old sessions to History section

---

### **👤 Bronwyn_Profile.md**
**Purpose:** Reference data - contact, equipment, health  
**Use for:** Looking up contact details, equipment info, yoga notes

**Contains:**
- Full contact details and address
- Equipment list (current and previous)
- Network & services (WiFi, passwords)
- Health information (relevant for yoga)
- Technical notes (system specs)
- Yoga practice notes and exercises
- Payment information

**Update when:** Contact changes, new equipment, health updates

---

### **📖 Bronwyn_Workflow_Guide.md**
**Purpose:** Process documentation - how to work with Bronwyn  
**Use for:** Understanding Bronwyn-specific workflows and protocols

**Contains:**
- Session patterns and billing rules
- Communication protocols
- Remote access procedures
- Email templates
- Troubleshooting guide
- Success metrics

**Update when:** Workflow changes, new procedures established

---

### **📚 client_history_complete.md**
**Purpose:** Historical archive (2013-2024)  
**Use for:** Reference to past work and context

**Contains:**
- All sessions from 2013-2024
- Historical notes and context
- Major milestones and changes
- Equipment history

**Update:** At end of each year, move completed sessions from Client File

---

## 🔄 Annual Workflow

**At End of Year:**
1. Move all 2025 sessions from Client File to History Archive
2. Create new Client File for 2026 (copy template)
3. Archive 2025 Client File for reference
4. Update Profile with any changes
5. Review and update Workflow Guide

---

## 🎯 Quick Start

**For Daily Work:**
- Open [[📋 Bronwyn_Client_File|Client File]]
- Check [[#📅 Upcoming Sessions|Upcoming Sessions]]
- Review [[#📋 Ongoing Tasks|Ongoing Tasks]]

**For Reference:**
- Contact/Equipment: [[👤 Bronwyn_Profile|Profile]]
- Processes: [[Bronwyn_Workflow_Guide|Workflow Guide]]
- History: [[client_history_complete|History Archive]]

**For Actions:**
- Generate invoice: Use button in Client File
- Email templates: Use buttons in Client File
- Add sessions: Use generate_upcoming_sessions.py script

---

## 🛠️ Scripts

**Invoice Generation:**
```bash
/Users/len/Apex_Next/System/Scripts/prompts/generate_invoice_bronwyn.sh
```

**Generate Upcoming Sessions:**
```bash
python3 /Users/len/Apex_Next/Projects/Consulting/Scripts/generate_upcoming_sessions.py list 4
```

**Generate Session Template:**
```bash
python3 /Users/len/Apex_Next/Projects/Consulting/Scripts/generate_upcoming_sessions.py template 21/10/2025
```

---

## 📝 Notes

**File Organization Principles:**
- **One source of truth** - Each piece of info lives in one place
- **Workflow-optimized** - Files organized by usage frequency
- **Clear boundaries** - Each file has specific purpose
- **Easy navigation** - Cross-links between files
- **Scalable** - Template for other clients

**Bronwyn-Specific:**
- Weekly sessions (Mondays)
- No quarterly updates (incremental approach)
- Task collaboration via Apple Pages
- Combination of computer support and yoga
- Health considerations important

---

**This structure serves as the template for all client files.**
