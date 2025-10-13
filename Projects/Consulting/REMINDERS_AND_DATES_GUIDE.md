# Reminders & Dates Guide for Obsidian

**Date:** 13/10/2025  
**Purpose:** How to use reminders, dates, and completion dates in client work logs

---

## 📅 **Reminder Format**

### **Basic Syntax:**
```markdown
- [ ] Task description (@2025-10-20)
- [ ] Task with time (@2025-10-20 07:00)
```

**The `(@date)` format triggers the Reminder plugin.**

### **Examples:**
```markdown
- [ ] Session with Bronwyn (@2025-10-20 07:00)
- [ ] Follow-up call (@2025-10-27)
- [ ] Monthly review (@2025-10-31)
- [ ] Quarterly check-in (@2025-12-15 14:00)
```

---

## 🔔 **Viewing Reminders**

### **In Sidebar:**
1. Click **right sidebar icon** (top right)
2. Look for **Reminder** tab
3. Shows all upcoming reminders sorted by date

### **Reminder will show:**
- Task description
- Date/time
- Which file it's in
- Click to jump to task

---

## 📊 **Dashboard for Upcoming Work**

### **Option 1: Simple Manual Section**

**At top of each client file:**
```markdown
# October 2025

## 📅 Upcoming Sessions
- [ ] 20/10/2025 - Session with Bronwyn (@2025-10-20 07:00)
- [ ] 27/10/2025 - Follow-up call (@2025-10-27 07:00)

## Present (Work on during session)
- [ ] Task 1
- [ ] Task 2

## Future (For next session)
- [ ] Task 3
- [ ] Task 4
```

### **Option 2: Central Dashboard (Recommended)**

**Create:** `Projects/Consulting/_Dashboard.md`

```markdown
# Consulting Dashboard

## 📅 Upcoming Sessions (Next 2 Weeks)

### This Week
- [ ] Bronwyn - 20/10/2025 07:00 (@2025-10-20 07:00)
- [ ] Tim - 22/10/2025 14:00 (@2025-10-22 14:00)

### Next Week
- [ ] Bronwyn - 27/10/2025 07:00 (@2025-10-27 07:00)
- [ ] Elizabeth - 29/10/2025 10:00 (@2025-10-29 10:00)

## 🔔 Follow-ups Needed
- [ ] Bronwyn - Appetite for Change (@2025-10-14)
- [ ] Tim - OS upgrade (@2025-10-15)

## 📋 Active Clients
- [[Bronwyn_Fitzpatrick/_Hub|Bronwyn]] - Last: 13/10, Next: 20/10
- [[Tim_Boyce/_Hub|Tim]] - Last: 09/10, Next: 22/10
- [[Elizabeth_Calnan/_Hub|Elizabeth]] - Last: 05/10, Next: 29/10
```

**This gives you one place to see all upcoming work!**

---

## ✅ **Completion Dates**

### **The Problem:**
When you check off a task, Obsidian adds today's date:
```markdown
- [x] Task ✅ 2025-10-13
```

**This is fine for current tasks, but wrong for historical tasks.**

---

### **Solution 1: Disable Auto-Completion Date**

**Tasks Plugin Settings:**
1. Settings → Community plugins → Tasks
2. Find **"Set done date on every completed task"**
3. Toggle **OFF**

**Now checking tasks won't add dates automatically.**

---

### **Solution 2: Manual Completion Dates**

**For current work:**
```markdown
- [x] Task completed today ✅ 2025-10-13
```

**For historical work:**
```markdown
- [x] Task completed in August ✅ 2025-08-15
```

**Just edit the date manually after checking.**

---

### **Solution 3: Different Format for Historical Tasks**

**Current tasks (with auto-date):**
```markdown
## October 2025
- [ ] Current task
- [x] Completed today ✅ 2025-10-13
```

**Historical tasks (no checkbox, just record):**
```markdown
## August 2025
### 15/08/2025 - 5.5 hours
- Fixed contacts issue
- Updated health diary
- Completed medication review
```

**No checkboxes = no auto-date problem!**

---

## 🎯 **Recommended Workflow**

### **For Active Work (Current Month):**
```markdown
## October 2025

## 📅 Upcoming Sessions
- [ ] 20/10/2025 - Session with Bronwyn (@2025-10-20 07:00)
- [ ] 27/10/2025 - Follow-up call (@2025-10-27 07:00)

## Present (Work on during session)
- [ ] Fix contacts issue
- [ ] Update health diary

## Future (For next session)
- [ ] iPad remote control
- [ ] Calendar training
```

### **For Completed Work (Session Records):**
```markdown
## Completed Sessions

### 13/10/2025 - 6.25 hours (5.75 + Remote .50)
**Completed:**
- Fixed contacts issue
- Updated health diary
- Discussed calendar usage

**Notes:**
- Bronwyn now understands contacts better
- Calendar is for scheduling, not diary keeping
- Next session: 20/10/2025
```

**No checkboxes in completed sections = no date issues!**

---

## 📋 **Date Format Reference**

### **For Reminders (Obsidian Reminder plugin):**
```markdown
(@2025-10-20)           # Date only
(@2025-10-20 07:00)     # Date and time
(@2025-10-20 14:30)     # Afternoon appointment
```

### **For Session Headings (Your format):**
```markdown
## 13/10/2025 5.75 + Remote .50. Total = 6.25.
## TBA 20/10/2025 xxx = xxx + Remote xxx. Total = xxx.
```

**These are different!**
- Reminder format: `(@YYYY-MM-DD)` in task
- Session heading: `DD/MM/YYYY` in heading

---

## 🚀 **Setting Up Your Dashboard**

### **Step 1: Create Central Dashboard**

Create: `/Projects/Consulting/_Dashboard.md`

### **Step 2: Add Upcoming Sessions**

```markdown
## 📅 This Week
- [ ] Bronwyn - 20/10 07:00 (@2025-10-20 07:00)
- [ ] Tim - 22/10 14:00 (@2025-10-22 14:00)
```

### **Step 3: Check Reminder Sidebar**

1. Open Obsidian
2. Click right sidebar
3. Click Reminder tab
4. Should show your upcoming sessions!

### **Step 4: Update After Each Session**

After completing a session:
1. Check off the reminder task
2. Add next session date
3. Update client's work log

---

## 💡 **Completion Date at Start of Line**

**You asked:** "Is there a way for new tasks that are checked off to add the completion date to the start of the line?"

**Answer:** Not automatically, but you can format manually:

**Instead of:**
```markdown
- [x] Task description ✅ 2025-10-13
```

**Use:**
```markdown
- [x] 2025-10-13 - Task description
```

**Or in session records:**
```markdown
### 13/10/2025 - Session
- Fixed contacts issue
- Updated health diary
```

**This puts the date first and avoids auto-date issues.**

---

## ✅ **Summary**

### **For Reminders:**
- Use `(@YYYY-MM-DD)` format in tasks
- Shows in Reminder sidebar
- Can add time: `(@YYYY-MM-DD HH:MM)`

### **For Dashboard:**
- Create `_Dashboard.md` in Consulting folder
- List upcoming sessions with reminders
- Update after each session

### **For Completion Dates:**
- **Option 1:** Disable auto-date in Tasks settings
- **Option 2:** Edit dates manually for historical tasks
- **Option 3:** Don't use checkboxes for completed work

### **For Historical Tasks:**
- Use session headings with date
- List completed work without checkboxes
- No auto-date issues!

---

---

## ✅ **UPDATE: Dashboard Created!**

**File:** `/Projects/Consulting/_Dashboard.md`

**Features:**
- Central view of all upcoming sessions
- Organized by timeframe (this week, next week, this month)
- Follow-ups needed section
- Active clients with clickable links
- Monthly summary
- Instructions for use

**File Naming Updated:**
- All client files renamed: `[FirstName]_Tasks_2025.md`
- Bronwyn_Tasks_2025.md
- Tim_Tasks_2025.md
- Elizabeth_Tasks_2025.md
- Jennifer_Tasks_2025.md
- Alison_Tasks_2025.md

**Benefits:**
- Unique filenames (not all "work_log_2025")
- Reminder sidebar links now show which client
- Better reflects dual purpose (planning + completed work)

**Reminder Format Updated:**
```markdown
- [ ] Bronwyn - Session 20/10/2025 07:00 (@2025-10-20 07:00)
- [ ] Tim - OS Upgrade 22/10/2025 (@2025-10-22)
```

**Now includes client name in description for clarity!**
