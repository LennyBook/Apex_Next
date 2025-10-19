# Consulting Dashboard

**Purpose:** Command Center for All Client Work - Sessions, Invoicing, Analytics, and Metrics Tracking  
**Last Updated:** 17/10/2025

**Navigation:** [[../Apex_Dashboard|← Apex Dashboard]]

---

## 🏃 Actions

<a href="obsidian://shell-commands?vault=Projects&execute=fmrd5w5068" title="Generate invoice from unbilled sessions">💰 Generate Invoice</a> **·** <a href="#" title="Start consulting session">🚀 Start Session</a> **·** <a href="#" title="Update client metrics">📊 Update Metrics</a> **·** <a href="#" title="End session and save context">✅ End Session</a>

---

## 👥 Clients

- **[[Clients/Bronwyn_Fitzpatrick/Bronwyn_Fitzpatrick|Bronwyn Fitzpatrick]]** - Last: 13/10 (6.75h) **·** Next: 20/10 07:00 (3PM Sydney) **·** To Be Billed: 6.75h **·** [[Daylight_Saving_Schedule|⏰ DST]]
- **[[Clients/Tim_Boyce/📝 Tim_Tasks_2025|Tim Boyce]]** - Last: 09/10 (1.75h) **·** Next: TBA **·** To Be Billed: 1.75h
- **[[Clients/Elizabeth_Calnan/📝 Elizabeth_Tasks_2025|Elizabeth Calnan]]** - Last: TBA **·** Next: TBA
- **[[Clients/Jennifer_Hole/📝 Jennifer_Tasks_2025|Jennifer Hole]]** - Last: TBA **·** Next: TBA
- **[[Clients/Alison_Hickey/📝 Alison_Tasks_2025|Alison Hickey]]** - Last: TBA **·** Next: TBA

---

## 📊 This Month (October 2025)

**Total Hours:** 21.75 hours  
**Active Clients:** 2  
**To Be Billed:** 8.50 hours ($935 AUD)

**Breakdown:**
- Bronwyn: 20.00 hours (4 sessions)
- Tim: 1.75 hours (1 session)

---

## 📝 Quick Notes

**After Each Session:**
1. Update client dashboard with completed tasks
2. Add next session to their Future Sessions
3. Update This Month summary above
4. Generate invoice when ready (use 💰 action)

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
