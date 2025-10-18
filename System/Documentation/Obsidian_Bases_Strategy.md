# Obsidian Bases Strategy

**Purpose:** Documents how Obsidian Bases plugin is used for data aggregation and querying  
**Created:** 18/10/2025  
**Status:** Active strategy

---

## 🎯 What is Obsidian Bases?

Obsidian Bases is a plugin that treats your vault as a database, allowing you to:
- Query files using YAML frontmatter
- Aggregate data across multiple files
- Create dynamic dashboards
- Filter, sort, and display information

**Key Principle:** Every file with YAML frontmatter becomes a database record.

---

## 📋 YAML Frontmatter Requirements

### **Git Pre-Commit Enforcement**

Our pre-commit hook (`System/Config/git/pre-commit.sh`) enforces:
- ✅ All markdown files MUST have YAML frontmatter
- ✅ Frontmatter must be valid YAML
- ✅ Frontmatter must contain required fields (varies by file type)
- ❌ Commits are BLOCKED if frontmatter is missing or invalid

**This ensures Bases always has clean, queryable data.**

---

## 🏗️ Frontmatter Schema by File Type

### **1. Client Files**

**Location:** `Users/Len/Projects/Consulting/Clients/[Client]/[Client].md`

**Required Fields:**
```yaml
---
doc_type: client_dashboard
client_name: Bronwyn Fitzpatrick
client_status: active
rate_aud: 110
currency: AUD
start_date: 2024-01-15
total_sessions: 45
lifetime_earnings_aud: 4950
last_session: 2025-10-14
next_session: 2025-10-21
---
```

**Bases Queries:**
- List all active clients
- Calculate total lifetime earnings
- Find clients with upcoming sessions
- Sort by last session date

### **2. Session Records**

**Location:** Within client dashboard sections (October 2025, November 2025, etc.)

**Embedded in Markdown:**
```markdown
## October 2025

### ✅ Monday 14/10/2025 - SK 6:00 AM / SYD 3:00 PM
**Duration:** 1 hour  
**Rate:** $110 AUD/hour  
**Amount:** $110 AUD  
**Status:** Completed ✅
```

**Note:** Sessions are embedded in client files, not separate files. Bases can still query them via parent file frontmatter.

### **3. System Documentation**

**Location:** `System/Documentation/`

**Required Fields:**
```yaml
---
doc_type: system_documentation
category: backup
subcategory: [policy, automation]
audience: [developer, user]
status: active
created: 2025-10-18
updated: 2025-10-18
---
```

**Bases Queries:**
- List all system docs by category
- Find docs for specific audience
- Show recently updated docs

### **4. Task Files**

**Location:** `System/Tasks/Active/` or `System/Tasks/Planned/`

**Required Fields:**
```yaml
---
doc_type: task
status: active
priority: high
topics: [intelligence, validation, metrics]
created: 2025-10-17
---
```

**Bases Queries:**
- List all active tasks
- Filter by priority
- Group by topic

### **5. Intelligence Metrics**

**Location:** `Users/Len/Intelligence/metrics/`

**Required Fields:**
```yaml
---
doc_type: intelligence_metric
metric_type: consulting_earnings
generated: 2025-10-18T09:30:00
period: monthly
year: 2025
month: 10
---
```

**Bases Queries:**
- Show latest metrics
- Compare month-over-month
- Display metric trends

### **6. Session History**

**Location:** `Users/Len/Session_History/[YYYY-MM-DD]/`

**Required Fields:**
```yaml
---
doc_type: session_summary
session_date: 2025-10-18
session_type: development
focus: apex_restructure
duration_hours: 3
commits: 12
status: complete
---
```

**Bases Queries:**
- List recent sessions
- Calculate total development time
- Find sessions by focus area

---

## 🔍 Common Bases Queries

### **Active Clients Dashboard**

```dataview
TABLE 
  client_name as "Client",
  rate_aud as "Rate",
  total_sessions as "Sessions",
  lifetime_earnings_aud as "Earnings",
  last_session as "Last Session"
FROM "Consulting/Clients"
WHERE doc_type = "client_dashboard" AND client_status = "active"
SORT lifetime_earnings_aud DESC
```

### **System Documentation by Category**

```dataview
TABLE 
  category,
  audience,
  updated as "Last Updated"
FROM "_System/Documentation"
WHERE doc_type = "system_documentation" AND status = "active"
SORT updated DESC
```

### **Active Tasks by Priority**

```dataview
TABLE 
  topics,
  status,
  created
FROM "_System/Tasks"
WHERE doc_type = "task" AND status = "active"
SORT priority DESC, created ASC
```

### **Recent Sessions**

```dataview
TABLE 
  session_type as "Type",
  focus as "Focus",
  duration_hours as "Hours",
  commits as "Commits"
FROM "_Session_History"
WHERE doc_type = "session_summary"
SORT session_date DESC
LIMIT 10
```

### **Monthly Consulting Earnings**

```dataviewjs
// Calculate total earnings by month
const clients = dv.pages('"Consulting/Clients"')
  .where(p => p.doc_type === "client_dashboard");

let total = 0;
for (let client of clients) {
  total += client.lifetime_earnings_aud || 0;
}

dv.header(2, `Total Lifetime Earnings: $${total} AUD`);
```

---

## 📊 Dashboard Integration

### **Consulting Dashboard**

**File:** `Users/Len/Projects/Consulting/Consulting_Dashboard.md`

**Bases Sections:**
1. **Active Clients** - Query all active clients
2. **This Month's Earnings** - Calculate current month revenue
3. **Upcoming Sessions** - Show next scheduled sessions
4. **Recent Activity** - Last 5 completed sessions

### **Apex System Dashboard**

**File:** `Users/Len/Projects/📊_apex_dashboard.md`

**Bases Sections:**
1. **Active Tasks** - Query System/Tasks/Active/
2. **Recent Sessions** - Query Session_History/
3. **System Health** - Query Intelligence metrics
4. **Documentation Status** - Query System/Documentation/

### **Intelligence Dashboard** (Future)

**File:** `Users/Len/Intelligence/Intelligence_Dashboard.md`

**Bases Sections:**
1. **Consulting Metrics** - Lifetime earnings, monthly trends
2. **Script Health** - Execution counts, error rates
3. **System Health** - File counts, validation status
4. **Recent Observations** - Latest intelligence data

---

## 🔧 Implementation Guidelines

### **When Creating New Files**

1. **Always include YAML frontmatter**
   - Pre-commit hook will block commits without it
   - Choose appropriate `doc_type`
   - Include all required fields for that type

2. **Use consistent field names**
   - `client_name` not `clientName` or `name`
   - `session_date` not `date` or `session`
   - Consistency enables reliable queries

3. **Use ISO date format**
   - `2025-10-18` not `18/10/2025`
   - Enables proper sorting and comparison
   - Can display in any format in queries

4. **Include status field**
   - `active`, `complete`, `archived`, `planned`
   - Enables filtering by current state

### **When Updating Existing Files**

1. **Update frontmatter when content changes**
   - Change `updated` date
   - Update `status` if applicable
   - Increment version if tracking

2. **Keep frontmatter accurate**
   - Bases queries rely on frontmatter
   - Inaccurate frontmatter = incorrect dashboards
   - Update immediately, not later

### **When Creating Queries**

1. **Test queries in Dataview first**
   - Verify results are correct
   - Check performance with many files
   - Refine before adding to dashboard

2. **Document complex queries**
   - Add comments explaining logic
   - Note any assumptions
   - Make maintenance easier

3. **Use descriptive column names**
   - `as "Client"` not `as "c"`
   - Dashboards should be self-explanatory

---

## 🎯 Intelligence System Integration

### **How Intelligence System Uses Bases**

**Data Collection:**
1. Intelligence collectors generate JSON/JSONL files
2. Each file has YAML frontmatter
3. Frontmatter includes metadata (type, date, period)

**Data Display:**
1. Bases queries read frontmatter
2. Dataview/DataviewJS processes data
3. Dashboards display live metrics

**Data Analysis:**
1. Intelligence analyzers query via Bases
2. Detect patterns and anomalies
3. Generate reports with recommendations

**Example Flow:**
```
consulting_collector.py
  ↓ generates
consulting_metrics_2025-10.json (with YAML frontmatter)
  ↓ queried by
Bases/Dataview
  ↓ displayed in
Consulting Dashboard
```

---

## ⚠️ Important Notes

### **Frontmatter is Enforced, Not Optional**

- Pre-commit hook validates all markdown files
- Missing frontmatter = blocked commit
- Invalid YAML = blocked commit
- This is by design - ensures data quality

### **Symlinks Enable System-Wide Queries**

Via symlinks (`_System`, `_Intelligence`, `_Session_History`):
- Bases can query System documentation
- Bases can query Intelligence metrics
- Bases can query Session history
- All from within Obsidian vault

### **Frontmatter ≠ Full Content**

- Frontmatter is metadata (structured)
- Content is body (unstructured)
- Bases queries use frontmatter
- Full-text search uses content
- Both are valuable, serve different purposes

### **Performance Considerations**

- Bases queries are fast with hundreds of files
- Thousands of files may slow down
- Use filters to limit query scope
- Cache complex calculations in generated metrics

---

## 🔄 Migration Strategy

### **Existing Files Without Frontmatter**

**Phase 1: Identify**
```bash
# Find markdown files without frontmatter
grep -L "^---" Users/Len/Projects/**/*.md
```

**Phase 2: Add Frontmatter**
- Manually add to important files
- Script to add basic frontmatter to others
- Pre-commit hook prevents new files without it

**Phase 3: Enhance**
- Add more fields as needed
- Refine doc_types
- Improve query accuracy

### **Onboarding New Data**

When importing data from outside Apex:
1. Add appropriate YAML frontmatter
2. Choose correct doc_type
3. Place in correct location
4. Verify Bases can query it
5. Update relevant dashboards

---

## 📚 Related Documentation

- [[Obsidian_Vault_Configuration]] - How vault structure works with symlinks
- [[Intelligence_System_Design]] - How Intelligence system generates queryable data
- [[Script_Conventions]] - How scripts generate files with frontmatter

---

## 📝 Strategy History

**18/10/2025:** Initial strategy documented
- YAML frontmatter required for all files
- Pre-commit enforcement active
- Symlinks enable system-wide queries
- Intelligence system integration planned

---

**This strategy is REQUIRED for Apex data management. All files must comply with frontmatter requirements.**
