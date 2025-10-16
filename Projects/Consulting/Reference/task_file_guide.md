# Tasks File Structure Guide

**Date:** 13/10/2025  
**Purpose:** Standard structure for client task files (invoice automation ready)

---

## 📋 **File Structure**

### **Section 1: Work in Progress / Follow-up Items**

**Purpose:** Ongoing items that span multiple sessions

```markdown
## Work in Progress / Follow-up Items

### Ongoing Technical
- [ ] Item 1
- [ ] Item 2

### Tax & Financial
- [ ] Item 1

### Notes
- Important notes about workflow
```

**This section:**
- Always at top of file
- Contains ongoing/recurring items
- Not tied to specific sessions
- Moved here from Profile

---

### **Section 2: Upcoming Sessions**

**Purpose:** Future sessions with reminders

```markdown
## 📅 Upcoming Sessions (with reminders)

- [ ] Session 20/10/2025 (@2025-10-20 07:00)
- [ ] Follow-up call 27/10/2025 (@2025-10-27 07:00)
```

**This section:**
- Shows what's coming up
- Triggers reminders in Obsidian
- Links from Dashboard jump here
- Update after each session

---

### **Section 3: Monthly Sections**

**Purpose:** Organize work by month

```markdown
## October 2025

### Week of 20/10/2025
**Session:** 20/10/2025  
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 0.50 hours. Total = 6.25 hours

**Completed:**
- [x] Task 1
- [x] Task 2

**In Progress:**
- [ ] Task 3
```

**Each week has:**
- Heading with date
- Time tracking line (for invoices)
- Tasks/completed items

---

## ⏱️ **Time Tracking Format**

**Critical for invoice automation!**

### **Standard Format:**
```markdown
**Time:** START - END = X.XX hours + Remote X.XX hours. Total = X.XX hours
```

### **Examples:**

**In-person session:**
```markdown
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 0.50 hours. Total = 6.25 hours
```

**Remote only:**
```markdown
**Time:** Remote 1.25 hours. Total = 1.25 hours
```

**Future session (TBA):**
```markdown
**Time:** TBA - TBA = X.XX hours + Remote X.XX hours. Total = X.XX hours
```

### **Format Rules:**

1. **Always include "Time:" label**
2. **Session hours format:** `START - END = X.XX hours`
3. **Remote hours format:** `+ Remote X.XX hours`
4. **Total format:** `Total = X.XX hours`
5. **Use decimal hours** (not minutes): 5.75 not 5:45
6. **Consistent spacing** for parsing

---

## 🔧 **Invoice Generation**

**The invoice script will:**
1. Parse the time tracking lines
2. Extract: date, session hours, remote hours, total
3. Calculate: total hours × rate
4. Generate invoice with line items

**Example parsing:**
```
Week of 13/10/2025
Time: 7:00 AM - 1:15 PM = 5.75 hours + Remote 0.50 hours. Total = 6.25 hours
```

**Extracts:**
- Date: 13/10/2025
- Session: 5.75 hours
- Remote: 0.50 hours
- Total: 6.25 hours
- Amount: 6.25 × $110 = $687.50

---

## 📝 **Adding New Sessions**

### **Before Session:**

1. **Add to Upcoming Sessions:**
```markdown
- [ ] Session 27/10/2025 (@2025-10-27 07:00)
```

2. **Create week section:**
```markdown
### Week of 27/10/2025
**Session:** 27/10/2025  
**Time:** TBA - TBA = X.XX hours + Remote X.XX hours. Total = X.XX hours

**Tasks:**
- [ ] Task 1
- [ ] Task 2
```

### **After Session:**

1. **Check off reminder:**
```markdown
- [x] Session 27/10/2025 (@2025-10-27 07:00)
```

2. **Update time tracking:**
```markdown
**Time:** 7:00 AM - 1:30 PM = 6.00 hours + Remote 0.25 hours. Total = 6.25 hours
```

3. **Mark tasks complete:**
```markdown
**Completed:**
- [x] Task 1
- [x] Task 2
```

4. **Add next session to Upcoming:**
```markdown
- [ ] Session 03/11/2025 (@2025-11-03 07:00)
```

---

## 🎯 **Benefits of This Structure**

### **For You:**
- ✅ Clear organization by week/session
- ✅ Easy to see what's coming up
- ✅ All follow-up items in one place
- ✅ Consistent format across all clients

### **For Invoice Automation:**
- ✅ Parseable time format
- ✅ Consistent structure
- ✅ Date + hours + rate = automatic calculation
- ✅ No manual invoice creation needed

### **For Client:**
- ✅ Clear record of work done
- ✅ Transparent time tracking
- ✅ Easy to review past sessions
- ✅ Professional documentation

---

## 🔗 **Dashboard Integration**

**Dashboard links directly to sections:**

```markdown
### **Bronwyn Fitzpatrick**
- **Next Session:** [[Bronwyn_Tasks_2025#📅 Upcoming Sessions|20/10/2025 07:00]]
- **Quick Links:**
  - [[Bronwyn_Tasks_2025#Work in Progress / Follow-up Items|Follow-ups]]
  - [[Bronwyn_Tasks_2025#October 2025|October Work]]
```

**Click link → Jump to exact section**

---

## 📊 **Example: Complete Month**

```markdown
## October 2025

### Week of 27/10/2025
**Session:** 27/10/2025  
**Time:** 7:00 AM - 1:00 PM = 5.50 hours + Remote 0.50 hours. Total = 6.00 hours

**Completed:**
- [x] Fixed iPad remote control issue
- [x] Updated health diary

---

### Week of 20/10/2025
**Session:** 20/10/2025  
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 0.50 hours. Total = 6.25 hours

**Completed:**
- [x] Appetite for Change appointment setup
- [x] Mosman Medical info updated

---

### Week of 13/10/2025
**Session:** 13/10/2025  
**Time:** 7:00 AM - 1:15 PM = 5.75 hours + Remote 0.50 hours. Total = 6.25 hours

**Completed:**
- [x] Fixed contacts issue
- [x] Discussed calendar usage
```

**Invoice script reads this and generates:**
```
October 2025 Invoice
- 13/10: 6.25 hours × $110 = $687.50
- 20/10: 6.25 hours × $110 = $687.50
- 27/10: 6.00 hours × $110 = $660.00
Total: $2,035.00
```

---

## ✅ **Checklist for New Client Files**

When setting up a new client:

- [ ] Create Tasks file with this structure
- [ ] Add Work in Progress section at top
- [ ] Add Upcoming Sessions section
- [ ] Create current month section
- [ ] Use consistent time tracking format
- [ ] Add to Dashboard with section links
- [ ] Test reminder triggers
- [ ] Test Dashboard links

---

## 🚀 **Next Steps**

1. **Test with Bronwyn** (tomorrow's session)
2. **Verify time tracking format** works for invoice script
3. **Apply to other clients** (Tim, Elizabeth, Jennifer, Alison)
4. **Build invoice generation script** (uses this format)

---

**This structure is now the standard for all client task files!**
