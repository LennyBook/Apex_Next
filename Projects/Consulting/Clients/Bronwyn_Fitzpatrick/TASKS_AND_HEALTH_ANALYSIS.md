# Bronwyn Fitzpatrick - Tasks & Health Data Analysis

**Date:** 08/10/2025  
**Purpose:** Analyze Bronwyn's Tasks List and Blood Pressure tracking systems  
**Goal:** Integrate into Len's workflow for session preparation and health monitoring

---

## 📋 Tasks List 2025 - Analysis

### **Structure Overview:**

**File:** Task List 2025.pages (Apple Pages format)

**Sections:**
1. **Sections in this file** - Table of contents
   - Completed Tasks
   - Present
   - Ongoing and Future

2. **Present** - Current active tasks
3. **Ongoing and Future** - Upcoming/planned tasks
4. **Completed Tasks** - Historical record
   - Back to the Task List (navigation link)
   - Past (archived completed items)

### **Task Organization:**

**Present Section Contains:**
- Immediate action items
- Tasks requiring attention during next session
- Examples from screenshot:
  - "I want a Neon green iPhone case"
  - "Quick Jobs (on email to work) - furniture to keep (no ring mat to concert in same footprint) by up to 1 inch on 30 October 2025"
  - "Been there/done that now can be for the week which means - Hi"
  - "Helen Gudmundsen - was a nurse"

**Ongoing and Future Section Contains:**
- Longer-term projects (usually 3 months)
- Items waiting for specific conditions
- Examples:
  - "Ongoing from today - usually 3 months"
  - "Connect to home WiFi before upgrading internet and to own internet wifi questions to them"
  - "Formal task needs information - discuss the budget in the next look"
  - "About how comes a need into private and public accounts - From/Pro"
  - Various technical tasks about iPad, computer setup, etc.

**Completed Tasks Section:**
- Historical record
- Organized by time period (Past)
- Examples include:
  - "Update Firmware - Mac - New version 15"
  - "St George Bank - Visit office - 20/08/2025 - New Account - check anything to own account to avoid charges"
  - Various completed technical tasks, account setups, etc.

### **Key Observations:**

**1. Natural Language Format:**
- Tasks written in Bronwyn's own words
- Not always perfectly structured
- Context-dependent (makes sense to her and you)

**2. Nested Information:**
- Main task with sub-details
- Dates embedded in text
- Notes and context mixed with tasks

**3. Time-Based Organization:**
- Present (now)
- Ongoing/Future (3 months typical)
- Completed/Past (archive)

---

## 🩺 Blood Pressure Tracking - Analysis

### **Current System:**

**File:** Blood Pressure.pages (Apple Pages format)

**Structure:**
```
Blood Pressure 2025

August

Thursday 21
6:30PM
107/62 70
194/95 68
2:45pm
165/65 73
190/79 72

Friday 22
6:30AM 119/59 61 1/2 tablet after breakfast

Saturday 23
7:15AM
173/60 62
120/61 68 1/2 Ramil after breakfast

[etc...]
```

**Data Format:**
- Month heading (August)
- Day of week + Date (Thursday 21)
- Time of reading (6:30PM, 6:30AM, etc.)
- Reading format: Systolic/Diastolic Pulse
- Medication notes (1/2 tablet after breakfast, 1/2 Ramil, etc.)
- Symptoms/notes (Normal, after breakfast, etc.)

### **CSV Export Structure:**

**Headers:**
```
DATE,TIME,READING,PULSE,READINGS,SYMPTOMS,MEDICATION
```

**Example Data:**
```
14/01/2019,6.00am,175-66,73,,,
,1.30pm,174-71,65,,,
,6.00pm,180-68,71,,,
15/01/2019,6.30am,158-69,65,,,
```

**Format Notes:**
- Date in DD/MM/YYYY format
- Multiple readings per day (separate rows)
- Empty date cells for same-day readings
- Reading format: Systolic-Diastolic
- Pulse in separate column

### **Historical Data:**

**2019-2024 CSV:**
- 392 rows of data
- Consistent format throughout
- Multiple readings per day
- Spans 6 years (2019-2024)

**2025 CSV:**
- 10 rows (current year)
- Same format
- Includes medication column: "Tritace, Ramipril 1.25mg"

---

## 🎯 Integration Strategy

### **1. Tasks List Integration**

#### **Option A: Copy/Paste Approach (Easiest)**

**Workflow:**
1. Before session, you open Bronwyn's Task List 2025.pages (via iCloud/Chrome)
2. You copy "Present" section text
3. You paste into your session prep area
4. AI formats into checklist

**Example:**

**You paste:**
```
I want a Neon green iPhone case
Quick Jobs (on email to work) - furniture to keep
Helen Gudmundsen - was a nurse
```

**AI formats:**
```markdown
## SESSION PREP - 14/10/2025

### From Bronwyn's Tasks (Present):
- [ ] iPhone case - Neon green (shopping item)
- [ ] Quick Jobs - furniture to keep (email to work)
- [ ] Helen Gudmundsen contact - was a nurse (follow-up)

### From Ongoing/Future:
- [ ] WiFi setup before internet upgrade
- [ ] Budget discussion for next look
- [ ] iPad/computer setup tasks
```

**Pros:**
- ✅ Simple (no file conversion)
- ✅ You control what's included
- ✅ Works with current .pages format
- ✅ No automation needed

**Cons:**
- ⚠️ Manual step each time
- ⚠️ Requires you to open her file

#### **Option B: Screenshot Approach**

**Workflow:**
1. You screenshot "Present" section of her Tasks file
2. You save to reference folder
3. AI reads screenshot and extracts tasks
4. AI creates session prep checklist

**Pros:**
- ✅ Visual record of her file
- ✅ AI can read and parse
- ✅ No file conversion

**Cons:**
- ⚠️ Screenshot step required
- ⚠️ AI parsing may miss nuances
- ⚠️ Extra file to manage

#### **Option C: PDF Conversion**

**Workflow:**
1. Export Task List 2025.pages → PDF
2. Convert PDF → PNG (batch)
3. AI reads PNG and extracts tasks
4. AI creates session prep

**Pros:**
- ✅ Automated conversion possible
- ✅ AI can read images

**Cons:**
- ⚠️ Export step required
- ⚠️ PDF → PNG conversion
- ⚠️ More complex workflow

#### **Recommendation:**

**Start with Option A (Copy/Paste):**
- Simplest
- Most reliable
- You see what's included
- Takes ~30 seconds before session

**Workflow:**
```markdown
## Before Session (5 minutes):

1. Open Bronwyn's Task List 2025.pages (iCloud)
2. Copy "Present" section
3. Tell AI: "Create session prep from Bronwyn's tasks"
4. Paste copied text
5. AI formats into checklist
6. Review and adjust
```

---

### **2. Blood Pressure Integration**

#### **Current Situation:**

**Bronwyn uses:** Blood Pressure.pages (visual, easy for her)  
**You have:** CSV exports (2019-2024, 2025)  
**Need:** Track trends, note concerns, reference during sessions

#### **Proposed Solution:**

**A) Keep Her System As-Is:**
- Bronwyn continues using Blood Pressure.pages
- She finds it easy and familiar
- Visual format works for her

**B) You Reference CSV When Needed:**
- CSV exports available for analysis
- AI can read CSV and identify trends
- You discuss with Bronwyn during sessions

**C) Add to Session Notes:**
```markdown
### Session: 14-10-2025

**Health Check:**
- Blood pressure readings reviewed
- Recent readings: 107/62 (21/8), 119/59 (22/8), 173/60 (23/8)
- Medication: Ramipril 1.25mg (1/2 tablet after breakfast)
- Trend: [Normal/Elevated/Concerning]
- Action: [Continue monitoring/Adjust medication/Contact doctor]
```

#### **AI Analysis Capability:**

**You can ask AI:**
```
Analyze Bronwyn's blood pressure trends from CSV:
- Average readings last 30 days
- Identify any concerning patterns
- Compare to previous months
- Note medication changes
```

**AI will:**
- Read 2025-Blood Pressure Readings.csv
- Calculate averages (systolic, diastolic, pulse)
- Identify highs/lows
- Note medication correlation
- Provide summary for discussion

#### **Workflow:**

**Before Session:**
```
AI: "Analyze Bronwyn's recent blood pressure data"
```

**AI Response:**
```markdown
## Blood Pressure Analysis - Last 30 Days

**Average Readings:**
- Systolic: 145 mmHg (range: 107-194)
- Diastolic: 65 mmHg (range: 59-79)
- Pulse: 70 bpm (range: 61-73)

**Trends:**
- Morning readings generally lower (107-120 systolic)
- Afternoon/evening readings higher (165-194 systolic)
- Medication timing: 1/2 tablet after breakfast

**Concerns:**
- Elevated reading 194/95 on 21/8 (6:30PM)
- Consider discussing with doctor if pattern continues

**Recommendations:**
- Continue monitoring
- Note any symptoms with high readings
- Discuss medication timing with doctor
```

**During Session:**
- Discuss findings with Bronwyn
- Update her on trends
- Adjust monitoring if needed

**After Session:**
- Note in session summary
- Flag any concerns for follow-up

---

## 🔄 Recommended Workflow

### **Session Preparation (Day Before):**

**1. Check Bronwyn's Tasks (2 minutes):**
- Open Task List 2025.pages (iCloud)
- Review "Present" section
- Copy relevant tasks

**2. AI Creates Session Prep:**
```
AI: "Create session prep for Bronwyn 14/10/2025"
[Paste copied tasks]
```

**3. AI Analyzes Health Data (if needed):**
```
AI: "Analyze Bronwyn's blood pressure - last 30 days"
```

**4. Review Session Prep:**
- Check tasks make sense
- Add your own pending items
- Note any special concerns

### **During Session:**

**1. Work Through Checklist:**
- Mark tasks as completed
- Add new tasks as they arise
- Note health discussions

**2. Update Blood Pressure (if discussed):**
- Review recent readings with Bronwyn
- Note any concerns
- Update medication info if changed

### **After Session:**

**1. AI Processes Session:**
- Tidies notes
- Marks completed tasks
- Updates pending items
- Moves completed to archive

**2. Update Bronwyn's File (Optional):**
- Mark completed tasks in her Task List
- Or tell her what's done (she updates)

---

## 📝 Implementation Plan

### **Phase 1: This Week (Test with Monday Session)**

**Before Monday 14/10/2025:**
1. ✅ Open Bronwyn's Task List 2025.pages
2. ✅ Copy "Present" section
3. ✅ Test copy/paste → AI formatting
4. ✅ Review session prep

**During Monday Session:**
1. ✅ Work through prep checklist
2. ✅ Take rough notes as usual
3. ✅ Mark tasks completed

**After Monday Session:**
1. ✅ AI processes notes
2. ✅ Evaluate workflow
3. ✅ Refine if needed

### **Phase 2: Following Week**

**If copy/paste works well:**
- Continue using it
- Refine AI formatting
- Add health data analysis

**If copy/paste is tedious:**
- Try screenshot approach
- Or PDF conversion
- Evaluate automation options

### **Phase 3: Ongoing**

**Establish routine:**
- Day before session: Prep checklist
- During session: Work through tasks
- After session: AI processes and archives
- Monthly: Review completed tasks, update systems

---

## 💡 Additional Ideas

### **1. Task Categories:**

**AI could categorize tasks:**
```markdown
### SESSION PREP - 14/10/2025

**Shopping/Purchases:**
- [ ] iPhone case - Neon green

**Technical Setup:**
- [ ] WiFi setup before internet upgrade
- [ ] iPad/computer configuration

**Health:**
- [ ] Blood pressure review
- [ ] Medication check

**Administrative:**
- [ ] Helen Gudmundsen contact follow-up
- [ ] Email tasks
```

### **2. Priority Flags:**

**AI could flag urgent items:**
```markdown
**HIGH PRIORITY:**
- [ ] 🔴 Blood pressure elevated - discuss with doctor

**MEDIUM PRIORITY:**
- [ ] 🟡 WiFi setup (needed before upgrade)

**LOW PRIORITY:**
- [ ] 🟢 iPhone case shopping
```

### **3. Health Trends Dashboard:**

**Create monthly summary:**
```markdown
## Bronwyn Health Summary - October 2025

**Blood Pressure:**
- Average: 145/65 (within acceptable range)
- Trend: Stable
- Medication: Ramipril 1.25mg (consistent)

**Concerns:**
- None currently

**Next Review:** November 2025
```

---

## 🎯 Questions for Discussion

### **1. Tasks List:**
- **Q:** Is copy/paste approach acceptable, or do you want full automation?
- **Q:** Should AI categorize tasks, or keep them as-is?
- **Q:** Do you update Bronwyn's file after session, or does she?

### **2. Blood Pressure:**
- **Q:** How often do you want AI to analyze trends?
- **Q:** Should analysis be automatic before each session?
- **Q:** What threshold should trigger a concern flag?

### **3. Session Prep:**
- **Q:** Where should session prep live? (work_log, separate file, or both?)
- **Q:** How far in advance do you want to prep? (day before, morning of?)
- **Q:** Should AI suggest tasks based on patterns?

### **4. Workflow:**
- **Q:** Is this integration worth the effort, or too complex?
- **Q:** Would simpler approach (just reference her file during session) be better?
- **Q:** Any other data sources to integrate?

---

## ✅ Next Steps

**Immediate:**
1. Decide on Tasks List integration approach (copy/paste vs screenshot vs PDF)
2. Test with Monday 14/10/2025 session
3. Evaluate and refine

**This Week:**
1. Implement chosen approach
2. Test blood pressure analysis
3. Document what works

**Ongoing:**
1. Refine workflow based on experience
2. Add automation where valuable
3. Keep it simple and sustainable

---

**Last Updated:** 08/10/2025 10:06 CEST  
**Next Review:** After 14/10/2025 session
