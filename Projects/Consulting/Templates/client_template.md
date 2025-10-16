# ![[CLIENT_PHOTO.jpg|50]] Client Name

---

## 🎯 Quick Actions

<span style="font-size: 1.5em; line-height: 2em;">
<a href="command:shell-commands:generate_invoice_CLIENT" title="Generate Invoice - Create invoice from unbilled sessions">💰</a>
<a href="command:shell-commands:email_invoice_CLIENT" title="Email Invoice - Send invoice to client">📧</a>
<a href="command:shell-commands:email_followup_general_CLIENT" title="Follow-up Email - General check-in">📨</a>
<a href="command:shell-commands:email_followup_quarterly_CLIENT" title="Follow-up Email - Quarterly update">📅</a>
<a href="command:shell-commands:email_followup_annual_CLIENT" title="Follow-up Email - Annual review">📆</a>
<a href="command:shell-commands:move_completed_tasks_CLIENT" title="Move Completed Tasks - Transfer checked tasks from Ongoing to current session">✅</a>
</span>

---

## 🧭 Navigation

### External Files
[[CLIENT_Profile|Profile]] · [[CLIENT_Workflow_Guide|Workflow]] · [[CLIENT_history_complete|History Archive]] · [[💰 Invoices/YEAR|Invoices]]

### Internal Sections
[[#📅 Upcoming Sessions|Upcoming]] · [[#📋 Ongoing Tasks|Tasks]] · [[#📊 Recent Sessions|Recent]] · [[#📚 Session History|History]] · [[#📝 Notes for Len|Len Notes]] · [[#💬 Notes for CLIENT|Client Notes]] · [[#📧 Communications Log|Comms]]

---

## 📅 Upcoming Sessions

**Next 4 Sessions:**
- [ ] Session: Monday DD/MM/YYYY - TIME (@YYYY-MM-DD HH:MM)
- [ ] Session: Monday DD/MM/YYYY - TIME (@YYYY-MM-DD HH:MM)
- [ ] Session: Monday DD/MM/YYYY - TIME (@YYYY-MM-DD HH:MM)
- [ ] Session: Monday DD/MM/YYYY - TIME (@YYYY-MM-DD HH:MM)

**Note:** Adjust times for timezone/DST as needed

[[#🧭 Navigation|↑ Back to top]]

---

## 📋 Ongoing Tasks

**Note:** When you complete a task, it will automatically move to the session where it was completed.

- [ ] Task item 1
- [ ] Task item 2
- [ ] Task item 3

[[#🧭 Navigation|↑ Back to top]]

---

## 📊 Recent Sessions

**Last 4 Sessions for Context:**

### Session: Monday DD/MM/YYYY
**Time:** HH:MM AM - HH:MM PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice:** Not Created | Sent: TBA | Paid: TBA

**Completed:**
- [x] Task completed during session ✅ YYYY-MM-DD

---

### Session: Monday DD/MM/YYYY
**Time:** HH:MM AM - HH:MM PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice:** Not Created | Sent: TBA | Paid: TBA

**Completed:**
- [x] Task completed during session ✅ YYYY-MM-DD

---

### Session: Monday DD/MM/YYYY
**Time:** HH:MM AM - HH:MM PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice:** Not Created | Sent: TBA | Paid: TBA

**Completed:**
- [x] Task completed during session ✅ YYYY-MM-DD

---

### Session: Monday DD/MM/YYYY
**Time:** HH:MM AM - HH:MM PM = X.XX hours + Remote X.XX hours. Total = X.XX hours  
**Invoice:** Not Created | Sent: TBA | Paid: TBA

**Completed:**
- [x] Task completed during session ✅ YYYY-MM-DD

[[#🧭 Navigation|↑ Back to top]]

---

## 📚 Session History

**Archive:** All completed sessions moved here after invoicing. For sessions before CURRENT_YEAR, see [[CLIENT_history_complete|History Archive]].

### Month YYYY

**Session: DD/MM/YYYY**
**Time:** X.XX hours  
**Completed:** Brief summary of work done.

[[#🧭 Navigation|↑ Back to top]]

---

## 📝 Notes for Len

**Technical:**
- Note about client setup
- Note about special considerations

**To Investigate:**
- [ ] Item to research or test

[[#🧭 Navigation|↑ Back to top]]

---

## 💬 Notes for CLIENT

**Key Principles:**
- Principle 1
- Principle 2
- Principle 3

[[#🧭 Navigation|↑ Back to top]]

---

## 📧 Communications Log

**Recent:**
- YYYY-MM-DD: Communication summary
- YYYY-MM-DD: Communication summary

**Email Templates:** See [[CLIENT_Workflow_Guide#Email Templates|Workflow Guide - Email Templates]]

[[#🧭 Navigation|↑ Back to top]]

---

**Last Updated:** DD/MM/YYYY

---

## 📋 Setup Instructions for New Client

1. **Replace placeholders:**
   - CLIENT → Client's first name (lowercase for file links)
   - Client Name → Full name
   - CLIENT_PHOTO.jpg → Actual photo filename
   - YEAR → Current year
   - DD/MM/YYYY → Actual dates
   - TIME → Session times

2. **Create shell command scripts:**
   - Copy Bronwyn's scripts as templates
   - Update paths and client name
   - Register in Shell Commands plugin

3. **Create supporting files:**
   - CLIENT_Profile.md (contact, equipment, health)
   - CLIENT_Workflow_Guide.md (processes, templates)
   - CLIENT_history_complete.md (historical archive)

4. **Export client photo:**
   - From macOS Contacts
   - Resize to 500x500px
   - Save as CLIENT_contact.jpg
   - Convert to proper JPEG: `sips -s format jpeg input.jpg --out output.jpg`

5. **Test all buttons:**
   - Verify shell commands work
   - Test invoice generation
   - Test task movement
   - Check tooltips display correctly

6. **Customize for client:**
   - Adjust session frequency
   - Modify ongoing tasks
   - Update navigation links
   - Add client-specific notes
