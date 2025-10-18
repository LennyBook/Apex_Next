# Obsidian Reminders Plugin - Known Limitation

**Date:** 2025-10-18  
**Status:** Known Issue - Plugin Design Limitation

## The Problem

The **Obsidian Reminders** plugin has a UX design limitation:
- Reminder links in the sidebar **only work when the source file is in Edit mode**
- This is counter-intuitive: Reading mode should allow all links to work
- Edit mode should be for editing links, not clicking them

## Current Workaround

**To click reminder links:**
1. Toggle to Edit mode: `Cmd+E` (or `Alt+E` on Windows keyboard)
2. Click the reminder link
3. Toggle back to Reading mode: `Cmd+E`

## Why This Happens

This is a **plugin limitation**, not an Obsidian design decision:
- Other plugins (Dataview, Tasks) handle this correctly
- Their links work in Reading mode as expected
- The Reminders plugin generates sidebar links that require Edit mode

## Better Alternatives

Consider switching to:

### **1. Obsidian Tasks Plugin** (Recommended)
- Better maintained and more feature-rich
- Links work correctly in Reading mode
- More powerful query syntax
- Better integration with Dataview

### **2. Built-in Calendar Plugin**
- Native Obsidian functionality
- Works seamlessly in all modes
- Good for session scheduling

### **3. Dataview Plugin**
- Can create custom reminder queries
- Full control over display
- Works in Reading mode

## Current Setup

We're keeping the Reminders plugin for now because:
- ✅ It works (with the Edit mode workaround)
- ✅ Existing reminders are already set up
- ✅ Simple syntax: `(@YYYY-MM-DD HH:MM)`

## Future Consideration

If the Edit mode toggle becomes too annoying, we can:
1. Migrate to Tasks plugin
2. Update all reminder syntax
3. Create migration script

## CSS Adjustments Made

To minimize the need to toggle modes:
- Increased editor width to 1800px
- Actions fit on one line in Edit mode
- Consistent emoji sizing across modes
- Slightly smaller font in Edit mode (0.95em)

---

**Recommendation:** Use Reading mode by default, toggle to Edit mode only when clicking reminder links.
