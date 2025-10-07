# How to Run a Client Session - Complete Guide

**Purpose:** Step-by-step guide for managing client sessions from start to finish  
**Integrates:** .zshrc commands, AI modes, Obsidian, work logs, invoicing  
**Last Updated:** 07/10/2025

---

## 🚀 Before the Session

### **Step 1: Check Schedule**

**In Obsidian:**
- Open `Projects/Clients/TIMEZONE_HELPER.md`
- Confirm session time (Sydney ↔ Bratislava)
- Check for DST transitions

**Typical Bronwyn Session:**
- **Sydney:** 15:00 or 16:00 (3:00PM or 4:00PM)
- **Bratislava:** 06:00-08:00 (depending on season)

### **Step 2: Review Client Profile**

**Open:** `Projects/Clients/Active/Bronwyn_Fitzpatrick/profile.md`

**Check:**
- Equipment (current setup)
- Health information (medications, conditions)
- Yoga notes (if applicable)
- Pending follow-up items

### **Step 3: Review Work Log**

**Open:** `Projects/Clients/Active/Bronwyn_Fitzpatrick/work_log_2025.md`

**Look at:**
- **PENDING FOLLOW-UP ITEMS** section
- Last session notes
- Incomplete tasks

### **Step 4: Prepare Session Notes**

**In work_log_2025.md:**
- Scroll to **NEXT SESSION** template
- Copy the entire template
- Paste below it (creates new session entry)
- Fill in date: `xxx-10-2025` → `14-10-2025`
- Leave other `xxx` fields for during/after session

---

## 🎬 Starting the Session

### **Step 1: Start AI Session**

**In terminal:**
```bash
ss client-bronwyn
```

**This generates a prompt. Copy it.**

### **Step 2: Paste into Windsurf/Cline**

**AI will load:**
1. Quick_Context.md (your preferences)
2. AI_COLLABORATION_GUIDE.md (how to work with you)
3. voice_profile.md (your writing style)
4. how_len_thinks.md (your thinking patterns)
5. Session_Summary_Latest.md (recent work)
6. PROJECT_STATUS.md (big picture)
7. DECISIONS.md (settled questions)
8. technical_mode.txt (technical mode for client work)
9. Bronwyn_Fitzpatrick/_Hub.md (client hub - to be created)

### **Step 3: AI Confirms Context**

**AI will confirm:**
- ✅ Your name: Len
- ✅ Language: British English
- ✅ Date format: DD/MM/YYYY
- ✅ Icons: ✅ 🔨 📋 ⚠️ 💡 🎯 🔄
- ✅ Current focus: Client - Bronwyn
- ✅ What we're working on

### **Step 4: Load Client Context**

**You say:**
```
Load Bronwyn's profile and work log. Show me pending follow-up items.
```

**AI will:**
- Read profile.md
- Read work_log_2025.md
- Show pending follow-up items
- Show last session summary
- Ask: "Ready to start session notes?"

---

## 💻 During the Session

### **Step 1: Connect with Client**

**Video call + Remote Desktop:**
- Facetime or Skype
- Google Remote Desktop (primary)
- Or Facetime screen sharing (backup)

### **Step 2: Take Rough Notes**

**In work_log_2025.md (NEXT SESSION section):**

**Fill in as you go:**
```markdown
### Session: 14-10-2025
**Start:** 07:00  
**End:** (fill in when done)  
**With Client:** (estimate as you go)  
**Remote Solo:** (fill in after)  

**Summary:**
worked on health diary, apple payment checked, yoga session, blood pressure

**Tasks Completed:**
- health diary organised
- apple payment november test
- yoga - stress relief focus
- blood pressure readings updated

**Follow-up:**
- hearing aids pc connection
- passkeys telstra
```

**Don't worry about:**
- Perfect formatting
- Exact hours (estimate is fine)
- Complete sentences
- Checkbox formatting

**AI will tidy this up later.**

### **Step 3: Mark Tasks as Done**

**In PENDING FOLLOW-UP ITEMS section:**
- Change `[ ]` to `[x]` for completed items
- Add new items as they come up

### **Step 4: Note Time When Done**

**Fill in:**
```markdown
**End:** 12:15
```

---

## ✅ After the Session

### **Step 1: Calculate Hours**

**You estimate:**
- With client: ~5 hours
- Remote solo: ~15 minutes

**Fill in rough numbers:**
```markdown
**With Client:** 5 hours  
**Remote Solo:** 15 mins
```

### **Step 2: Tell AI to Process**

**In Windsurf/Cline chat:**
```
Process Bronwyn session 14-10-2025:
- Calculate exact hours and billing
- Tidy up my notes
- Format tasks properly
- Move to COMPLETED SESSIONS
- Update PENDING FOLLOW-UP ITEMS
- Create new NEXT SESSION template
```

### **Step 3: AI Processes Session**

**AI will:**

**A) Calculate hours:**
```markdown
**With Client:** 5.00 hours  
**Remote Solo:** 0.25 hours  
**Total:** 5.25 hours  
**Amount:** $577.50 AUD
```

**B) Tidy summary:**
```markdown
**Summary:**
Health diary organization, Apple payment verification (November credit card test), yoga session (stress relief focus), blood pressure readings updated.
```

**C) Format tasks:**
```markdown
**Tasks Completed:**
- [x] Health diary organised
- [x] Apple payment November test verified
- [x] Yoga session - stress relief focus
- [x] Blood pressure readings updated

**Follow-up:**
- [ ] Hearing aids PC connection setup
- [ ] PASSKEYS Telstra configuration
```

**D) Move session to COMPLETED SESSIONS**

**E) Update PENDING FOLLOW-UP ITEMS:**
- Remove completed items
- Add new follow-up items
- Reorganize by priority

**F) Create new NEXT SESSION template**

### **Step 4: Review AI's Work**

**AI will show you:**
- Formatted session
- Updated pending items
- New template

**You say:** "Looks good" or "Change [specific thing]"

### **Step 5: Generate Invoice (Optional)**

**If ready to invoice:**
```
Generate invoice for Bronwyn session 14-10-2025
```

**AI will:**
- Create invoice markdown
- Convert to PDF
- Save to `invoices/2025/Bronwyn_Fitzpatrick_14102025.pdf`
- Update work log: `**Invoice:** Generated (Bronwyn_Fitzpatrick_14102025)`

**If not ready yet:**
- Leave as `**Invoice:** Not generated`
- Generate later when needed

---

## 📧 Sending Invoice to Client

### **Step 1: Locate Invoice**

**File:** `Projects/Clients/Active/Bronwyn_Fitzpatrick/invoices/2025/Bronwyn_Fitzpatrick_14102025.pdf`

### **Step 2: Email to Client**

**To:** bronwyn.fitzpatrick@icloud.com  
**Subject:** Invoice 14102025BFitzpatrick - $577.50 AUD  
**Body:**
```
Hi Bronwyn,

Please find attached invoice for our session on 14/10/2025.

Amount: $577.50 AUD
Terms: Net 30

Thank you!

Len
```

### **Step 3: Mark as Sent**

**In work_log_2025.md:**
```markdown
**Invoice:** Sent (14/10/2025)
```

### **Step 4: Mark as Paid (When Received)**

**When payment received:**
```markdown
**Paid:** Yes (20/10/2025)
```

---

## 🔄 Health Check (Every 2-3 Hours)

**If session is long (>3 hours):**

**In terminal:**
```bash
hc
```

**Copy output, paste into AI chat.**

**AI will verify:**
- Still remembers your name, preferences
- Still using icons
- Still knows current focus
- Context is healthy

**If context degraded:**
```bash
cr  # Context refresh
```

---

## 🛑 Ending AI Session

**When completely done for the day:**

**In terminal:**
```bash
se client-bronwyn
```

**Copy output, paste into AI chat.**

**AI will:**
- Create session summary for today
- Copy to Session_Summary_Latest.md
- Commit everything to Git
- Confirm completion

**You run:**
```bash
source ~/.zshrc  # Reload if .zshrc was updated
```

---

## 📋 Quick Reference

### **Commands:**

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `ss client-bronwyn` | Start client session | Beginning of work |
| `hc` | Health check | Every 2-3 hours |
| `cr` | Context refresh | If AI forgets things |
| `se client-bronwyn` | End session | End of work day |

### **Files:**

| File | Purpose | When to Use |
|------|---------|-------------|
| `profile.md` | Client info | Before session (review) |
| `work_log_2025.md` | Session tracking | During/after session |
| `TIMEZONE_HELPER.md` | Time conversion | Scheduling |
| `CLIENT_WORKFLOW_PLAN.md` | Process overview | Reference |

### **AI Commands:**

| Command | What AI Does |
|---------|--------------|
| "Load Bronwyn's profile and work log" | Reads client files |
| "Show pending follow-up items" | Lists incomplete tasks |
| "Process Bronwyn session [date]" | Tidies notes, calculates billing |
| "Generate invoice for Bronwyn session [date]" | Creates PDF invoice |
| "Update Bronwyn reference index" | Scans reference folder |

---

## 🎯 Tips for Smooth Sessions

### **Do:**
- ✅ Review profile before session (equipment, health)
- ✅ Check pending follow-up items
- ✅ Take rough notes during session (AI tidies later)
- ✅ Mark tasks as done in real-time
- ✅ Let AI calculate hours and billing
- ✅ Run health check on long sessions

### **Don't:**
- ❌ Worry about perfect formatting during session
- ❌ Calculate hours manually (AI does this)
- ❌ Forget to mark completed tasks
- ❌ Skip session end procedure (creates summary)

### **Remember:**
- Your rough notes are fine - AI tidies them
- AI calculates hours in 15-minute increments
- Billing is automatic (hours × $110 AUD)
- Follow-up items carry forward automatically
- Git commits preserve everything

---

## 🔧 Troubleshooting

### **"AI doesn't remember client details"**
**Solution:** Run `ss client-bronwyn` again to reload context

### **"Can't find work log file"**
**Solution:** Check you're in `/Users/len/Apex_Next/` directory

### **"Hours calculation wrong"**
**Solution:** Tell AI: "Recalculate hours: 5.00 with client + 0.25 remote"

### **"Invoice not generating"**
**Solution:** Check markdown → PDF script is working, or ask AI to troubleshoot

### **"Pending items not updating"**
**Solution:** Tell AI: "Update pending follow-up items from session [date]"

---

## 📚 Related Documents

- **HOW_TO_START_AND_END_SESSIONS.md** - General session management
- **CLIENT_WORKFLOW_PLAN.md** - Detailed workflow and automation plans
- **TIMEZONE_HELPER.md** - Slovakia ↔ Sydney time conversion
- **AI_COLLABORATION_GUIDE.md** - How AI should work with you

---

## 🎓 Learning Path

### **Week 1: Basic Flow**
- Practice starting/ending sessions
- Fill in session template
- Let AI tidy your notes

### **Week 2: Automation**
- Test invoice generation
- Use pending follow-up items
- Try health checks

### **Week 3: Advanced**
- Integrate Tasks File
- Use session prep automation
- Optimize workflow

### **Week 4: Rollout**
- Apply to other clients
- Refine based on experience
- Document improvements

---

**Last Updated:** 07/10/2025 23:11 CEST  
**Next Update:** After first real session test (14/10/2025)
