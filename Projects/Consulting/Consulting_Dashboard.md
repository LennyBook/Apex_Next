# Consulting Dashboard

**Last Updated:** 17/10/2025  
**Purpose:** Central Command Center for all Client Work. Provides Quick Access to Active Clients, Upcoming Sessions, and Monthly Summaries.

**Navigation:** [[../Apex_Dashboard|← Back to Apex Dashboard]]

---

## 🎯 Workflow Actions

<div class="workflow-buttons">

```button
name 🚀 Start Session
type command
action Shell commands: Execute: /Users/len/Apex_Next/System/Scripts/prompts/start_consulting_session.sh
```
```button
name 📍 Milestone
type command
action Shell commands: Execute: /Users/len/Apex_Next/System/Scripts/prompts/milestone_commit.sh
```
```button
name 🔄 Add Nuance
type command
action Shell commands: Execute: /Users/len/Apex_Next/System/Scripts/prompts/add_nuance.sh
```
```button
name 🔁 Refresh Context
type command
action Shell commands: Execute: /Users/len/Apex_Next/System/Scripts/prompts/refresh_context.sh
```
```button
name ✅ End Session
type command
action Shell commands: Execute: /Users/len/Apex_Next/System/Scripts/prompts/end_session.sh
```

</div>

---

## 👥 **Client Quick Access**

### **Bronwyn Fitzpatrick**
- **Last Session:** [[Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025#Week of 13/10/2025|13/10/2025 (6.75 hours)]]
- **Next Session:** [[Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025#Week of 20/10/2025|20/10/2025 07:00]]
- **Tasks:** [[Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025|📝 Bronwyn_Tasks_2025]]
- **Invoices:** [[Bronwyn_Fitzpatrick/💰 Invoices|💰 Invoices]]
- **Profile:** [[Bronwyn_Fitzpatrick/👤 Bronwyn_Profile|👤 Bronwyn_Profile]]

### **Tim Boyce**
- **Last Session:** [[Tim_Boyce/📝 Tim_Tasks_2025#09/10/2025|09/10/2025 (1.75 hours)]]
- **Next Session:** TBA
- **Tasks:** [[Tim_Boyce/📝 Tim_Tasks_2025|📝 Tim_Tasks_2025]]
- **Invoices:** [[Tim_Boyce/💰 Invoices|💰 Invoices]]
- **Profile:** [[Tim_Boyce/👤 Profile|👤 Profile]]

### **Elizabeth Calnan**
- **Last Session:** TBA
- **Next Session:** TBA
- **Tasks:** [[Elizabeth_Calnan/📝 Elizabeth_Tasks_2025|📝 Elizabeth_Tasks_2025]]
- **Invoices:** [[Elizabeth_Calnan/💰 Invoices|💰 Invoices]]
- **Profile:** [[Elizabeth_Calnan/👤 Profile|👤 Profile]]

### **Jennifer Hole**
- **Last Session:** TBA
- **Next Session:** TBA
- **Tasks:** [[Jennifer_Hole/📝 Jennifer_Tasks_2025|📝 Jennifer_Tasks_2025]]
- **Invoices:** [[Jennifer_Hole/💰 Invoices|💰 Invoices]]
- **Profile:** [[Jennifer_Hole/👤 Profile|👤 Profile]]

### **Alison Hickey**
- **Last Session:** TBA
- **Next Session:** TBA
- **Tasks:** [[Alison_Hickey/📝 Alison_Tasks_2025|📝 Alison_Tasks_2025]]
- **Invoices:** [[Alison_Hickey/💰 Invoices|💰 Invoices]]
- **Profile:** [[Alison_Hickey/👤 Profile|👤 Profile]]

---

## 📅 **Upcoming Sessions**

### **Bronwyn Fitzpatrick**
- [ ] [[Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025#Week of 20/10/2025|Session 20/10/2025 - 7:00 AM / 3:00 PM Sydney]] (@2025-10-20 07:00)
- [ ] [[Bronwyn_Fitzpatrick/📝 Bronwyn_Tasks_2025#Week of 27/10/2025|Session 27/10/2025 - 6:00 AM / 4:00 PM Sydney]] (@2025-10-27 06:00)

### **Tim Boyce**
- [ ] TBA

### **Elizabeth Calnan**
- [ ] TBA

### **Jennifer Hole**
- [ ] TBA

### **Alison Hickey**
- [ ] TBA

---

## 📊 **This Month Summary (October)**

### **Bronwyn Fitzpatrick**
**Sessions Completed:**
- 13/10: 6.75 hours
- 08/10: 1.25 hours (remote)
- 06/10: 5.25 hours
- 03/10: 6.75 hours

**Total:** 20.00 hours

**Sessions Scheduled:**
- 20/10: Session
- 27/10: Session

---

### **Tim Boyce**
**Sessions Completed:**
- 09/10: 1.75 hours

**Total:** 1.75 hours

**Sessions Scheduled:**
- TBA

---

### **Month Total**
**Total Hours:** 21.75 hours  
**Total Clients:** 2 active

---

## 💡 **How to Use This Dashboard**

### **Adding Reminders:**
```markdown
- [ ] ClientName - Description Date (@YYYY-MM-DD HH:MM)
```

**Example:**
```markdown
- [ ] Bronwyn - Session 20/10/2025 07:00 (@2025-10-20 07:00)
```

### **Reminder Sidebar:**
- Click **right sidebar** (top right)
- Click **Reminder** tab
- Shows all reminders with links
- **Now shows unique filenames!** (Bronwyn_Tasks_2025, Tim_Tasks_2025, etc.)

### **After Each Session:**
1. Check off the reminder
2. Update "This Month Summary"
3. Add next session reminder
4. Update client's task file

---

## 💰 Invoice Analytics

### Lifetime Earnings
```dataview
TABLE WITHOUT ID
  "Total Revenue" as Metric,
  "$" + sum(rows.total_amount) as Value
FROM csv("Consulting/invoices_database.csv")
WHERE total_amount
```

### Revenue Per Client
```dataview
TABLE WITHOUT ID
  client as "Client",
  count(rows) as "Sessions",
  "$" + sum(rows.total_amount) as "Total Revenue",
  round(sum(rows.hours), 1) + " hrs" as "Total Hours",
  "$" + round(sum(rows.total_amount) / count(rows), 2) as "Avg/Session"
FROM csv("Consulting/invoices_database.csv")
WHERE client
GROUP BY client
SORT sum(rows.total_amount) DESC
```

### Revenue Per Year
```dataview
TABLE WITHOUT ID
  split(date, "/")[2] as "Year",
  count(rows) as "Invoices",
  "$" + sum(rows.total_amount) as "Revenue",
  round(sum(rows.hours), 1) + " hrs" as "Hours"
FROM csv("Consulting/invoices_database.csv")
WHERE date
GROUP BY split(date, "/")[2]
SORT split(date, "/")[2] DESC
```

### Recent Activity (Last 10 Invoices)
```dataview
TABLE WITHOUT ID
  date as "Date",
  client as "Client",
  hours + " hrs" as "Hours",
  "$" + total_amount as "Amount",
  invoice_number as "Invoice #"
FROM csv("Consulting/invoices_database.csv")
WHERE date
SORT date DESC
LIMIT 10
```

**Update Data:**
```bash
cd /Users/len/Apex_Next/Projects/Consulting/scripts
python3 extract_invoice_data.py \
  '/Users/len/Apex/Projects/Finances/Invoicing/Stored/Paid Invoices' \
  ../invoices_database.csv
```

---

## 📝 **Notes**

**File Naming:**
- Each client has unique task file: `[FirstName]_Tasks_2025.md`
- Better than generic `work_log_2025.md`
- Makes Reminder links useful
- Reflects dual purpose: planning + completed work

**Reminder Format:**
- Include client name in task description
- Include date in description for clarity
- Use `(@date time)` for reminder trigger
- Shows in sidebar with clickable link

**Dashboard Updates:**
- Update after each session
- Add new reminders as scheduled
- Move completed sessions to summary
- Keep "This Week" and "Next Week" current
