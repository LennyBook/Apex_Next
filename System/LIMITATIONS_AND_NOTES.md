# System Limitations and Failed Attempts

**Purpose:** Document things that were tried but didn't work, or known limitations  
**Created:** 17/10/2025

---

## ❌ Failed Attempts

### Obsidian Right Sidebar Icon Labels (17/10/2025)

**Goal:** Add permanent text labels under icons in Obsidian's right sidebar (Reminders, Calendar, etc.)

**Attempted Solution:** CSS snippet to add `::after` pseudo-elements with `attr(aria-label)`

**Why It Failed:**
- Obsidian v1.9.4 has a different DOM structure for tab headers
- Multiple CSS selectors tried:
  - `.workspace-ribbon.mod-right .clickable-icon`
  - `.workspace-tab-header-container .clickable-icon`
  - `.workspace-split.mod-right-split .workspace-tab-header .clickable-icon`
- None successfully targeted the right sidebar icons

**Workaround:** 
- Hover over icons to see tooltip (built-in Obsidian feature)
- Icons become familiar with regular use

**Conclusion:** Not worth further effort - tooltips are sufficient

---

## 📝 Known Limitations

### Obsidian Reminders Plugin

**Issue:** Reminders in code blocks are still parsed as active reminders

**Example:**
```markdown
\`\`\`markdown
- [ ] Example reminder (@2025-10-25 18:00)
\`\`\`
```

**Impact:** Documentation files with example reminders create duplicate entries in sidebar

**Solution:** 
- Remove actual dates from example reminders in documentation
- Use format examples without real dates: `(@YYYY-MM-DD HH:mm)`
- Keep only ONE active reminder per event (in working files, not docs)

**Files Affected:**
- `Daylight_Saving_Schedule.md` - Fixed (removed example dates)
- `Obsidian_Calendar_Setup.md` - Has examples but no dates
- `SETUP_COMPLETE.md` - Has examples but no dates

---

## 🔧 Things That Work Well

### Session Template System
- ✅ 90% token savings (50 vs 500 tokens)
- ✅ `prepare_next_session.sh` script working perfectly
- ✅ First-occurrence replacement with `awk`
- ✅ Automatic backups

### Sentinel Intelligence
- ✅ Pattern detector (separator compliance)
- ✅ Naming validator (file naming conventions)
- ✅ Session template validator
- ✅ Pre-commit hook integration

### DST Schedule System
- ✅ Complete time zone tracking (Sydney ↔ Slovakia)
- ✅ Obsidian reminders with @dates
- ✅ Apple Calendar templates ready
- ✅ Email templates for client
- ✅ Quick reference table

### Obsidian Integration
- ✅ Reminders plugin showing all sessions
- ✅ Desktop notifications (when enabled)
- ✅ Sidebar list of upcoming reminders
- ✅ Clickable links to sessions
- ✅ Time zone display in reminder text

---

## 💡 Future Considerations

### Things to Maybe Try Later

**Obsidian Calendar Integration:**
- Could use Full Calendar plugin for visual calendar view
- Not needed currently - Reminders sidebar is sufficient
- Daily notes not being used, so Calendar plugin disabled

**Automated Time Zone Conversion:**
- Could build Dataview formula for live time display
- Current static reference table is sufficient
- Would need to handle DST changes programmatically

**Session Time Auto-Update:**
- Could script automatic session time updates when DST changes
- Manual update is simple enough (2x per year)
- Risk of automation breaking vs. benefit is low

---

## 📚 Lessons Learned

1. **CSS in Obsidian:** DOM structure changes between versions - CSS snippets may break
2. **Code Blocks:** Reminders plugin parses even inside code blocks - use plain text examples
3. **Simplicity Wins:** Built-in tooltips often better than custom CSS hacks
4. **Documentation:** Keep examples without real dates to avoid confusion
5. **Token Efficiency:** Scripts for repetitive tasks = huge LLM token savings

---

**Last Updated:** 17/10/2025
