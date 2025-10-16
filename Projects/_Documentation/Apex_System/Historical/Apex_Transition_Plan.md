---
doc_type: apex_system
topics: [historical, archived]
audience: developer
status: archived
---

# Apex to Obsidian Transition Plan
**Created:** 2025-09-30
**Status:** Planning Phase
**Goal:** Transition from complex Apex system to streamlined Obsidian + Windsurf workflow

---

## Context

### Current Situation
- **Apex System:** Complex domain-based architecture, extensive session management, JSON schemas
- **Pain Points:** 
  - 270/500 Windsurf credits used in 11 days (system redesign)
  - No actual project work completed
  - Empty project directories
  - Analysis paralysis
- **Actual Projects:**
  - Deep Sea NN Wars (Python game)
  - Futures Present Past (Python game)
  - Social media posts (X replies)
  - Articles and books
  - Home renovation
  - Client consulting work

### Current Tools
- **Dropbox Paper:** $15/month (yearly sub) - Client work, task management
- **Windsurf:** $20/month - AI-assisted development
- **Total:** $35/month

### Desired State
- **Obsidian:** FREE - Navigation, task management, overview
- **Windsurf:** $20/month - AI-assisted work
- **Total:** $20/month (save $180/year after DP Paper sub ends)

---

## Key Insights from Discussion

### What Works About Current Workflow
1. ✅ Dropbox Paper's hyperlinked navigation
2. ✅ Collapsible headings
3. ✅ Checkboxes with due dates
4. ✅ Email reminders with direct links
5. ✅ Simple invoice templates
6. ✅ Client work tracking

### What Doesn't Work
1. ❌ Apex complexity (system building instead of work)
2. ❌ Empty project directories
3. ❌ No actual output
4. ❌ Constant redesign cycles
5. ❌ DP Paper: Cumbersome UI, US date format, poor code embedding

### Len's Work Style (Important!)
- **Session length:** 8-12 hours (long sessions!)
- **Projects:** Works on all projects (context switching)
- **Strengths:** Creative, technical knowledge, systems thinking
- **Challenges:** Can get sidetracked, needs structure
- **Preferences:** 
  - Vim for code editing (comfortable)
  - Hyperlinked navigation (like DP Paper)
  - Visual project overview
  - Wants AI to understand his quirks
  - "Yes, and but" for technical decisions
  - "Yes, and" for creative work

---

## Proposed Solution

### Core Stack
1. **Obsidian** (FREE)
   - Navigation hub
   - Task management with due dates
   - Visual project overview
   - Graph view of connections
   - Local markdown files

2. **Windsurf** ($20/month)
   - AI-assisted coding
   - File editing
   - Terminal integration
   - Multiple AI models

3. **Vim** (optional)
   - For code editing if preferred
   - Works on same files

### Key Features to Implement

#### 1. Hub-Based Navigation
Each project has a central hub file:
- Quick links to all project files
- Current focus section
- Last session summary
- Task list
- Session history

#### 2. Session Management
**Start Session:**
- Simple command: "Start session"
- AI reads hub, last session, asks what to work on
- Loads relevant files

**End Session:**
- Simple command: "End session"
- AI creates summary, updates tasks, updates hub
- Suggests git commit
- No tired mistakes

**Switch Projects:**
- "Switch to [project]"
- Graceful shutdown of current project
- Clean start of new project

#### 3. Task Management
- Checkboxes in markdown
- Due dates: `📅 2025-10-07`
- Priorities: `⏫ high`, `🔼 medium`, `🔽 low`
- Email reminders (via plugin or script)
- Calendar integration (via AppleScript)
- Aggregate view of all tasks

#### 4. Client Work Integration
- Secure storage of client data
- Time tracking in 15-min increments
- Invoice generation from templates
- Historical record keeping
- Calendar reminders

---

## Implementation Plan

### Phase 1: Foundation (This Weekend - 4 hours)

**Saturday Morning (2 hours):**
1. Download and install Obsidian
2. Create vault at `/Users/len/MyWork`
3. Install plugins:
   - Tasks (task management)
   - Calendar (visual calendar)
   - Dataview (query files)
4. Create basic folder structure
5. Create master dashboard

**Saturday Afternoon (2 hours):**
1. Create first project hub (Social Media)
2. Export X Reply Log from DP Paper
3. Create session management templates
4. Set up Windsurf rules
5. Save this conversation

**Sunday (2-3 hours):**
1. Create DSNNW project hub
2. Organize existing game code
3. Create session summary template
4. Test workflow: 30 min of actual work
5. Evaluate and adjust

### Phase 2: Incremental Migration (4 weeks)

**Week 1: Social Media**
- Migrate DP Paper content
- Create hub and tasks
- Write actual posts
- Evaluate workflow

**Week 2: DSNNW Game**
- Export game design docs
- Create brain file
- Organize code
- Work on one module

**Week 3: Writing/Articles**
- Export article ideas
- Create hub
- Write one article

**Week 4: Client Work**
- Create client project template
- Test with one client
- Evaluate security/privacy
- Decide on DP Paper transition

### Phase 3: Optimization (Month 2)

**Based on real usage:**
- Identify friction points
- Add automation where needed
- Refine session protocols
- Consider Claude Code if memory is issue

---

## Folder Structure (Proposed)

```
/Users/len/MyWork/
├── _Dashboard.md              # Main hub - start here every day
├── _Prompts/                  # Reusable AI prompts
│   ├── session_start.md
│   ├── session_end.md
│   └── conversations/         # Save important AI conversations
├── .windsurf/
│   └── rules/                 # Windsurf-specific rules
│       ├── session_management.md
│       └── project_rules.md
├── Clients/                   # Client work (secure)
│   ├── _Clients_Hub.md
│   ├── [Client_Name]/
│   │   ├── _Hub.md
│   │   ├── work_log.md
│   │   ├── invoices/
│   │   └── notes/
├── Games/
│   ├── DSNNW/
│   │   ├── _Hub.md           # Project hub
│   │   ├── _Brain.md         # Game concept/lore
│   │   ├── _Current_Focus.md # What you're working on now
│   │   ├── Code/             # Python modules
│   │   ├── Assets/           # Audio, art, story
│   │   ├── Design/           # Design docs
│   │   ├── Tasks/            # Task lists
│   │   └── Sessions/         # Session summaries
│   └── FuturesPresentPast/
│       └── [similar structure]
├── Writing/
│   ├── SocialMedia/
│   │   ├── _Hub.md
│   │   ├── posts.md
│   │   ├── ideas.md
│   │   └── x_reply_log.md
│   ├── Articles/
│   │   ├── _Hub.md
│   │   ├── drafts/
│   │   └── published/
│   └── Books/
│       └── YogaBook/
├── Home/
│   ├── _Hub.md
│   └── renovation.md
└── Archive/                   # Old Apex files for reference
    └── Apex_Archive_2025-09-30/
```

---

## Session Workflow (Detailed)

### Starting Your Day (5 minutes)

1. **Open Obsidian**
   - View `_Dashboard.md`
   - See today's tasks
   - See all projects at a glance

2. **Choose Focus**
   - What do you want to work on?
   - What's most important today?
   - What are you in the mood for?

3. **Open Project Hub**
   - Click project link in dashboard
   - Read "Last Session" section
   - Review current focus

4. **Start Windsurf Session**
   - Open project folder
   - Tell Cascade: "Start session"
   - AI loads context, asks what you want to do

### During Work (8-12 hours)

**Every 2-3 hours:**
- Take break
- Update `_Current_Focus.md` with progress
- Check if you're on track or sidetracked
- AI can prompt: "We've been working for 3 hours. Want to review progress?"

**Switching Projects:**
- Tell Cascade: "Switch to [project]"
- AI wraps up current project
- AI starts new project
- Clean context switch

**If Losing Focus:**
- AI detects rambling or off-topic work
- AI suggests: "Seems like we're getting creative. Want to switch to dialogue writing?"
- Or: "This is complex. Want to take a break?"

### Ending Session (5 minutes)

1. **Tell Cascade: "End session"**
   - AI creates session summary
   - AI updates tasks (checks off completed)
   - AI updates hub
   - AI suggests git commit

2. **Review AI's Work**
   - Read session summary
   - Verify task updates
   - Approve git commit

3. **Done**
   - No tired mistakes
   - Everything documented
   - Ready for next session

---

## Task Management Details

### Task Format
```markdown
- [ ] Task description 📅 2025-10-07 ⏫
- [ ] Another task 📅 2025-10-10 🔼
- [x] Completed task ✅ 2025-09-30
```

### Due Date Behavior
- Type: "10 October 2025" (your preferred format)
- Obsidian converts to: `📅 2025-10-10`
- Click date to see calendar
- Tasks plugin aggregates all due dates

### Email Reminders
**Option A: Obsidian Plugin**
- Tasks plugin can send reminders
- Configure email settings

**Option B: Python Script**
```python
# daily_reminder.py
# Reads tasks due today/tomorrow
# Sends email with links to tasks
# Run via cron job
```

**Option C: Calendar Integration**
```bash
# AppleScript creates calendar entry
# Calendar app sends reminder
# Reminder includes link to Obsidian file
```

### Priority System
- ⏫ Critical (do today)
- 🔼 High (do this week)
- 🔽 Medium (do this month)
- No icon = Low (backlog)

---

## Client Work Specifics

### Requirements
1. ✅ Secure storage (local files, encrypted backup)
2. ✅ Time tracking (15-min increments)
3. ✅ Historical records (never delete)
4. ✅ Invoice generation (from templates)
5. ✅ Calendar reminders (with direct links)

### Client Project Structure
```
Clients/ClientName/
├── _Hub.md                    # Client overview
├── work_log.md                # Time tracking
├── invoices/
│   ├── template.md
│   └── 2025-Q3.md
├── notes/
│   ├── meetings.md
│   └── project_details.md
└── sensitive/                 # Encrypted folder
    └── credentials.md
```

### Time Tracking
```markdown
## Work Log - October 2025

### 2025-10-01
- 09:00-09:15 (0.25h) - Email correspondence
- 09:15-10:00 (0.75h) - Website updates
- 14:00-16:00 (2.00h) - Database migration
**Total: 3.00 hours**

### 2025-10-02
[...]
```

### Invoice Generation
**Template:**
```markdown
# Invoice - [Client Name] - [Period]

**Date:** [DATE]
**Invoice #:** [NUMBER]

## Services Rendered
| Date | Description | Hours | Rate | Amount |
|------|-------------|-------|------|--------|
| 2025-10-01 | Website updates | 0.75 | $100 | $75 |
| 2025-10-01 | Database migration | 2.00 | $100 | $200 |

**Total: $275**
```

**AI can generate this:**
> "Read Clients/ClientName/work_log.md for October. Generate invoice using the template."

---

## AI Model Strategy

### Model Selection by Task Type

**SWE-1 (Windsurf's model):**
- Bug fixes
- Code refactoring
- Quick edits
- ~1 credit per interaction

**Claude Sonnet 4.5:**
- Game design
- Story/dialogue writing
- Complex architecture
- Article writing
- ~3-5 credits per interaction

**GPT-4o:**
- Quick brainstorming
- Simple tasks
- When Claude credits low
- ~2 credits per interaction

### Credit Management
- 500 credits/month
- Use SWE-1 for 60% of work (300 credits)
- Use Claude 4.5 for 30% (150 credits)
- Use GPT-4o for 10% (50 credits)
- **Should stay within budget**

---

## Questions to Answer (Before File Sharing)

### Answered:
1. ✅ Session length: 8-12 hours
2. ✅ Projects per week: All of them
3. ✅ DP Paper pain points: UI, US dates, code embedding
4. ✅ Email for tasks: No, just reminders with links
5. ✅ Time tracking: Yes for clients (15-min increments)

### Additional Insights:
- Prefers vim for code editing
- Needs "focus check" during long sessions
- Creative but can get sidetracked
- Wants AI to adapt to his style
- 20+ years client relationships (trust is critical)
- Perfect security track record (must maintain)

---

## Next Steps

### Immediate (This Conversation):
1. ✅ Create this plan document
2. ⏳ Len shares files:
   - DSNNW hub/tasks
   - Apex hub files
   - DP Paper example (client work)
3. ⏳ Create customized templates based on real files
4. ⏳ Create Windsurf rules file
5. ⏳ Create session management prompts

### This Weekend:
1. Set up Obsidian
2. Create folder structure
3. Migrate first project (Social Media)
4. Test workflow
5. Adjust as needed

### Week 1:
1. Work on actual projects
2. Track what works/doesn't work
3. Refine workflow
4. Evaluate credit usage

### Month 1:
1. Migrate all personal projects
2. Test client work workflow
3. Decide on DP Paper transition
4. Evaluate if Claude Code needed

---

## Success Metrics

### Week 1:
- ✅ 3+ social media posts written
- ✅ 4+ hours DSNNW development
- ✅ 1 article outline drafted
- ✅ Workflow feels smooth

### Month 1:
- ✅ All personal projects migrated
- ✅ Consistent daily progress
- ✅ Staying within Windsurf credits
- ✅ Less time on system, more on work

### Month 3:
- ✅ Client work in Obsidian (if feasible)
- ✅ DP Paper only for archive
- ✅ Considering not renewing DP Paper
- ✅ Actual project outputs (games, articles, posts)

---

## Risk Mitigation

### Potential Issues:

**1. Obsidian learning curve**
- **Mitigation:** Start simple, add features gradually
- **Fallback:** Keep DP Paper during transition

**2. File locking between apps**
- **Mitigation:** Test thoroughly, use file watchers
- **Fallback:** Use vim if needed

**3. Security concerns (client data)**
- **Mitigation:** Encrypted folders, local-only storage
- **Fallback:** Keep sensitive data in DP Paper

**4. Credit usage too high**
- **Mitigation:** Use SWE-1 more, monitor usage
- **Fallback:** Upgrade Windsurf tier or add Claude API

**5. Workflow doesn't fit**
- **Mitigation:** Iterate based on real usage
- **Fallback:** Hybrid approach (some projects in DP Paper)

---

## Notes for Future Reference

### This Conversation:
- **Date:** 2025-09-30
- **Duration:** ~2 hours
- **Key Outcome:** Clear transition plan from Apex to Obsidian
- **Save Location:** `_Prompts/conversations/2025-09-30-apex-transition.md`

### Len's Preferences (Important):
- Long work sessions (8-12 hours)
- Needs structure but wants flexibility
- Creative but can lose focus
- Prefers vim for code
- Wants AI to understand his quirks
- Values security and trust (client work)
- Wants to leverage strengths, mitigate weaknesses

### Key Insights:
- Apex was solving problems that don't exist
- DP Paper works but is expensive and limiting
- Obsidian + Windsurf = best of both worlds
- Focus on actual work, not system building
- Incremental migration is key
- Test with real usage, iterate

---

## Appendix: Resources

### Obsidian Resources:
- Download: https://obsidian.md
- Tasks Plugin: https://github.com/obsidian-tasks-group/obsidian-tasks
- Dataview Plugin: https://github.com/blacksmithgu/obsidian-dataview
- Community Forum: https://forum.obsidian.md

### Windsurf Resources:
- Docs: https://docs.windsurf.com
- Rules Documentation: https://docs.windsurf.com/windsurf/cascade/memories

### Markdown Resources:
- Basic Syntax: https://www.markdownguide.org/basic-syntax/
- Extended Syntax: https://www.markdownguide.org/extended-syntax/

---

**Status:** Plan created, awaiting file sharing to customize templates.
**Next Action:** Len shares DSNNW, Apex, and client work files for analysis.
