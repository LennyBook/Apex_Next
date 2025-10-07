# Client Workflow Plan - Automation & Process

**Purpose:** Document the complete workflow for managing client sessions, from scheduling to invoicing  
**Status:** Planning phase  
**Date:** 07/10/2025

---

## 🎯 Workflow Overview

### **Before Session:**
1. Check upcoming appointments (Obsidian calendar)
2. Review client profile (equipment, health, follow-up items)
3. Review pending tasks from Tasks File
4. Prepare session notes area

### **During Session:**
1. Work with client (video call + remote)
2. Take notes in work log (rough format OK)
3. Mark tasks as completed
4. Add new follow-up items

### **After Session:**
1. AI tidies up your rough notes
2. AI calculates hours and billing
3. AI generates invoice
4. AI updates pending tasks list
5. AI prepares next session template

---

## 📝 Work Log Structure - Improved

### **Proposed Layout:**

```markdown
# Bronwyn Fitzpatrick - Work Log 2025

## NEXT SESSION (Template - Copy & Fill)

### Session: xxx-10-2025
**Start:** xxx  
**End:** xxx  
**With Client:** xxx hours  
**Remote Solo:** xxx hours  
**Total:** xxx hours  
**Amount:** $xxx AUD  
**Invoice:** Not generated  
**Paid:** No

**Summary:**
xxx

**Tasks Completed:**
- [ ] xxx

**Follow-up:**
- [ ] xxx

---

## PENDING FOLLOW-UP ITEMS

### High Priority
- [ ] Turn off Collaboration when using Facetime
- [ ] Organise Health Diary
- [ ] Hearing Aids connect to PC for Facetime Calls

### Medium Priority
- [ ] Cremorne Medical Centre Health records
- [ ] PASSKEYS (Telstra + possibly others)

### Low Priority / Waiting
- [ ] Find way to control iPad remotely
- [ ] iPhone Mirroring control centre access

### Completed (Archive after 30 days)
- [x] Bank Login/Payment issue - sorted (03/10/2025)
- [x] WiFi QR code setup (03/10/2025)

---

## COMPLETED SESSIONS

### October

### Session: 06-10-2025
[... existing format ...]
```

### **How This Works:**

**1. You fill in NEXT SESSION section (rough notes OK):**
```markdown
### Session: 06-10-2025
**Start:** 07:00  
**End:** 12:15  
**With Client:** 5 hours something  
**Remote Solo:** maybe 15 mins  
**Summary:**
worked on tasks file, apple payment, blood pressure stuff

**Tasks Completed:**
- tasks file reorganising
- apple payment checked
- mentioned apple watch

**Follow-up:**
- facetime collaboration thing
- health diary
```

**2. You tell AI: "Process Bronwyn session 06/10/2025"**

**3. AI does:**
- Calculates exact hours (5.00 + 0.25 = 5.25)
- Calculates amount (5.25 × $110 = $577.50)
- Formats summary properly
- Formats tasks as checkboxes
- Moves session to COMPLETED SESSIONS
- Updates PENDING FOLLOW-UP ITEMS
- Creates new NEXT SESSION template
- Asks if you want invoice generated

---

## 📋 Tasks File Integration

### **Current Situation:**
- Bronwyn has Tasks File (Apple Pages format)
- Tracks past, present, future tasks
- Nested multi-part tasks
- You're refining it with her

### **Proposed Workflow:**

**Step 1: Convert Pages → Markdown**
```bash
# Option A: Export from Pages as plain text
# Option B: Use textutil command (macOS)
textutil -convert txt "Task List 2025.pages" -output tasks.txt

# Option C: AI reads screenshot of Pages file
```

**Step 2: AI Parses Tasks**
- Extracts pending items
- Identifies priorities
- Understands nested structure

**Step 3: AI Populates Session Prep**
```markdown
## SESSION PREP - 14/10/2025

### From Bronwyn's Tasks File:
- [ ] Check Apple payment (November - credit card update)
- [ ] Hearing aid connection to PC
- [ ] Health diary organization
- [ ] Facetime collaboration settings

### From Previous Session Follow-up:
- [ ] Turn off Collaboration when using Facetime
- [ ] PASSKEYS setup (Telstra)

### Routine Items:
- [ ] YOGA session (stress relief important)
- [ ] Blood pressure readings check
- [ ] System updates if available
```

**Step 4: During Session**
- You work through list
- Mark items as done
- Add new items as they come up

**Step 5: After Session**
- AI updates Tasks File status
- AI carries forward incomplete items
- AI prepares next session prep

### **Note for Next Week:**
- After Monday 14/10/2025 session with Bronwyn
- You'll provide updated Tasks File
- AI will assess structure and create parser
- We'll test the automation

---

## 🧾 Invoice Generation Process

### **Manual Trigger:**
```markdown
**Invoice:** Generate now  # You change from "Not generated"
```

### **AI Process:**
1. Reads session data (date, hours, amount, tasks)
2. Creates invoice markdown:
   ```markdown
   # Invoice: 06102025BFitzpatrick
   
   **Date:** 06/10/2025
   **Client:** Bronwyn Fitzpatrick
   **Hours:** 5.25
   **Rate:** $110 AUD
   **Amount:** $577.50 AUD
   **Terms:** Net 30
   
   ## Services Provided:
   - Training session (5.00 hours)
   - Remote support (0.25 hours)
   - Tasks: Primary Tasks File reorganization, Apple payment verification, system maintenance
   ```

3. Converts to PDF (using markdown → PDF script)
4. Saves to `invoices/2025/Bronwyn_Fitzpatrick_06102025.pdf`
5. Updates work log:
   ```markdown
   **Invoice:** Generated (Bronwyn_Fitzpatrick_06102025)
   ```

### **When Paid:**
```markdown
**Paid:** Yes (10/10/2025)  # You update this
```

---

## 📁 Reference Files - Index System

### **Proposed Structure:**

```
reference/
├── screenshots/
│   ├── system/
│   ├── network/
│   └── apps/
├── manuals/
├── training/
└── reference_index.md
```

### **Index File (reference_index.md):**

```markdown
# Bronwyn Fitzpatrick - Reference Files Index

**Last Updated:** 07/10/2025  
**Auto-updated:** Yes (AI scans folder on request)

---

## Screenshots

### System
- `Bronwyn_iMac_Sequoia.png` - iMac system info (Sequoia)
- `Bronwyn_iMac.png` - iMac hardware info
- `Bronwyn_Updates.png` - System update settings

### Network
- `Bronwyn_Internet_Speed_April_2023.png` - Speed test results
- `Network_1.png` - Network settings page 1
- `Network_2.png` - Network settings page 2
- `Network_3.png` - Network settings page 3
- `Network_4.png` - Network settings page 4
- `Telstra_DNS_Issue.png` - DNS troubleshooting
- `Bronwyn_Weird_DNS.png` - DNS issue that won't delete
- `iMac_WiFi.png` - WiFi settings

### Apps & Settings
- `Printer_Setup.png` - Canon printer configuration
- `Bronwyn_Account_Recovery.png` - Account recovery setup

### Health
- `Bronwyn_Blood_Pressure_Medication.png` - BP medication info
- `Bronwyn_Blood_Pressure_Reading.png` - BP reading example

### Banking
- `Banking_Engrish_Bronwyn.png` - Banking interface

### Purchases
- `Good_Guys_Fridge_Washer.png` - Appliance purchase info
- `Surge_Protector.png` - Surge protector specs

### Hardware
- `December_2021_ID.png` - Device ID (2021)
- `January_2024_ID.png` - Device ID (2024)

---

## Documents

### WiFi
- `Fitzpatrick_Wi-Fi_QR_Code.pdf` - WiFi QR code (PDF)
- `Fitzpatrick_Wi-Fi_QR_Code.svg` - WiFi QR code (SVG)

### Training Materials
- `Attaching_Signatures_to_Documents_How_To.pdf` - Signature guide
- `Making_&_Changing_Passwords_for_Website.pages` - Password guide

### Client Files
- `Task_List_2025.pages` - Bronwyn's task tracking file

---

## Folders

### Hearing Aids
- (Empty - to be populated)

### Hearing Aids & Accessories Information
- (Empty - to be populated)

### Manuals
- (Empty - to be populated)

---

## Maintenance

**To update this index:**
```
AI command: "Update Bronwyn reference index"
```

**AI will:**
1. Scan `reference/` folder
2. Categorize files by type/content
3. Update this index
4. Note new files added
5. Note files removed
```

### **Auto-Update Mechanism:**
- AI scans folder when you request
- Compares current files vs index
- Adds new entries
- Marks removed files
- Updates "Last Updated" date

**You run:** "Update Bronwyn reference index" after adding files

---

## 🚀 Session Startup Procedure

### **Current System (from .zshrc):**

**Command:**
```bash
ss client-bronwyn
```

**This generates prompt that loads:**
1. Quick_Context.md
2. AI_COLLABORATION_GUIDE.md
3. voice_profile.md
4. how_len_thinks.md
5. Session_Summary_Latest.md
6. PROJECT_STATUS.md
7. DECISIONS.md
8. System/Prompts/technical_mode.txt
9. Projects/Clients/Active/Bronwyn_Fitzpatrick/_Hub.md (to be created)

### **Proposed Addition - Client Session Mode:**

**Enhanced command:**
```bash
ss client-bronwyn --session
```

**This would also load:**
10. Bronwyn_Fitzpatrick/profile.md
11. Bronwyn_Fitzpatrick/work_log_2025.md
12. Bronwyn_Fitzpatrick/PENDING_FOLLOW_UP_ITEMS (section)
13. Bronwyn_Fitzpatrick/SESSION_PREP (if exists)

**AI would then:**
- Confirm client details
- Show pending follow-up items
- Show session prep tasks
- Ask: "Ready to start session notes?"

---

## 📅 Timezone Conversion - Automatic?

### **Current System:**
- TIMEZONE_HELPER.md (manual reference)
- You calculate time difference
- You enter both times manually

### **Proposed Enhancement:**

**Option A: Obsidian Plugin**
- Use "Timelines" or "Full Calendar" plugin
- Set timezone per event
- Auto-converts when viewing

**Option B: Dataview Calculation**
```dataview
TABLE 
  sydney_time,
  sydney_time - dur(9 hours) as bratislava_time
FROM "Projects/Clients/appointments"
```

**Option C: AI Assistance**
- You enter Sydney time only
- AI calculates Bratislava time
- AI adds both to calendar entry

**Recommendation:** Start with Option C (AI assistance), evaluate plugins later.

---

## 🎯 Implementation Plan

### **Phase 1: Current (This Week)**
- ✅ Bronwyn structure created
- ✅ Profile complete
- ✅ Work log with template
- ✅ Timezone helper
- ⏳ Migrate reference files
- ⏳ Create reference index

### **Phase 2: After Monday Session (14/10/2025)**
- ⏳ Test session template (you fill in rough notes)
- ⏳ AI processes and tidies
- ⏳ Assess Bronwyn's Tasks File
- ⏳ Create Tasks File parser
- ⏳ Test task integration

### **Phase 3: Automation (Following Week)**
- ⏳ Implement invoice generation
- ⏳ Test PDF conversion
- ⏳ Implement pending tasks tracking
- ⏳ Create session prep automation
- ⏳ Test full workflow end-to-end

### **Phase 4: Rollout to Other Clients**
- ⏳ Replicate structure for Tim, Alison, Elizabeth, Jennifer
- ⏳ Migrate their data
- ⏳ Test with quarterly sessions
- ⏳ Refine based on different client patterns

---

## 📝 Notes & Decisions

### **Key Principles:**
1. **You input rough notes** - AI tidies and formats
2. **Keep historical data** - Previous equipment, settings, etc.
3. **Automate calculations** - Hours, billing, dates
4. **Track follow-up items** - Pending tasks visible and organized
5. **Reference files indexed** - Easy to find, auto-updated

### **Open Questions:**
1. Tasks File format - assess after Monday session
2. Invoice PDF generation - test markdown → PDF script
3. Calendar integration - which Obsidian plugin?
4. Reference file organization - by date or by category?

### **To Discuss Next:**
- Tasks File structure and parsing
- Invoice template refinement
- Calendar plugin selection
- Reference file migration approach

---

**Last Updated:** 07/10/2025 23:11 CEST  
**Next Review:** After 14/10/2025 session with Bronwyn
