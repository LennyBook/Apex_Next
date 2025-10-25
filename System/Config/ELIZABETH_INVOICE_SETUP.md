---
doc_type: action-plan
purpose: "Generate invoice for Elizabeth Calnan using old file format"
last_updated: 2025-10-25
---

# Elizabeth Calnan Invoice - Immediate Action

## Current Status

**File:** `/Users/Len/Projects/Consulting/Clients/Elizabeth_Calnan/Elizabeth_Tasks_2025.md`

**Problem:**
- Elizabeth has old format (task list, not structured sessions)
- No profile file exists (needed for email sending)
- Invoice scripts expect structured format

**Solution:**
1. Create minimal profile file for Elizabeth
2. Manually extract invoice data from old file
3. Create invoice using scripts
4. Set up new dashboard format for future

---

## Step 1: Create Elizabeth Profile File

**Create:** `/Users/Len/Projects/Consulting/Clients/Elizabeth_Calnan/Elizabeth_Calnan_Profile.md`

```markdown
# Elizabeth Calnan - Client Profile

## Contact Information
- **Name:** Elizabeth Calnan
- **Email:** [You'll need to add this]
- **Phone:** [If available]
- **Mobile:** [If available]

## Billing
- **Rate:** $110/hour
- **Invoice Prefix:** EC
- **Payment Terms:** Net 30

## Address
[Add if needed for invoices]

## Notes
- Prefers email contact
- Based in Australia
- [Any other relevant notes]
```

**Required info:** You need Elizabeth's email for the profile

---

## Step 2: Extract Invoice Data from Old File

**From Elizabeth_Tasks_2025.md, October section:**

```
21/10/2025 Remote 1.25 hours - System & App updates, testing
21/10/2025 10:36-13:14 call - Security, 1Password, Watchtower, Passkeys (~2.6 hours)
```

**Total October work:** ~3.85 hours for Elizabeth

**To create invoice:**
1. Session date: 21/10/2025
2. Hours: 3.85 (or round to 3.75-4.0)
3. Categories: Systems configuration. Security configuration. Testing.
4. Amount: 3.85 × $110 = $423.50

---

## Step 3: Create Invoice Template Entry

**For Elizabeth's new dashboard** (or manually create):

```markdown
## Invoice for 21 October 2025 Session

**Date:** 21/10/2025
**Hours:** 3.85
**Amount:** $423.50 AUD

### Services:
- Remote support: System & App updates, testing (1.25 hours)
- Security configuration: 1Password, Watchtower, Passkeys setup (2.6 hours)

### Invoice Number:** EC_21102025
```

---

## Step 4: Generate Invoice Via Script

**Once profile is created:**

```bash
cd /Users/len/Apex_Next/Users/Len/Projects/Consulting/Scripts

# Option A: If Elizabeth has structured dashboard
python3 generate_invoice_with_line_items.py
# Interactive: enter 21/10/2025 when asked

# Option B: Manual creation (if old format causes issues)
python3 generate_invoice.py
# Manually enter Elizabeth's data
```

**Output:**
- Elizabeth_Calnan/invoices/EC_21102025.html
- Elizabeth_Calnan/invoices/EC_21102025.pdf

Or (more likely):
- Outstanding/To Send/EC_21102025.html
- Outstanding/To Send/EC_21102025.pdf

---

## Step 5: Send Invoice

```bash
python3 send_invoice.py EC_21102025
```

**What happens:**
1. Looks up Elizabeth's email from profile
2. Opens Mail.app with pre-filled email
3. You drag PDF into email
4. You click Send
5. Script moves PDF to Outstanding/Sent/ (or equivalent)

---

## Questions Needing Answers

1. **Elizabeth's email:** What is her email address? (needed for profile)
2. **Invoice accuracy:** Does 3.85 hours match your records? (Oct 21 session)
3. **Old file cleanup:** Should we keep Elizabeth_Tasks_2025.md or create new dashboard format first?
4. **Future sessions:** If Elizabeth has more sessions, should we create Elizabeth_Calnan.md dashboard (like Bronwyn)?

---

## Long-Term Solution

**For all clients (Elizabeth, Tim, etc.):**

1. **Create profile file** - Minimal, but required:
   - Name, email, rate, invoice prefix
   - Once per client, reusable

2. **Create dashboard** - Structured sessions (like Bronwyn):
   - Dates, times, tasks, checkboxes
   - One per client

3. **Use scripts** - Same process for all:
   - Generate → Send → Move/Track
   - Consistent across clients

---

## Immediate Next Steps

### Right Now (5 minutes)
- [ ] Provide Elizabeth's email address
- [ ] Confirm 21/10/2025 work was 3.85 hours total

### Then (10 minutes)
- [ ] Create Elizabeth_Calnan_Profile.md with email
- [ ] Create Elizabeth_Calnan.md dashboard (new format)
- [ ] Extract old sessions as completed entries

### Then (5 minutes)
- [ ] Run generate script for 21/10/2025 invoice
- [ ] Send via script
- [ ] Move to Sent/ when complete

### Future (next week)
- [ ] Create Tim_Boyce dashboard + profile
- [ ] Standardize all client formats
- [ ] Test complete workflow with all three clients

---

**Status:** Blocked waiting for Elizabeth's email address and confirmation of hours
