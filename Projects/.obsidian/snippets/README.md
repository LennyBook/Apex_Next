# Obsidian CSS Snippets for Apex

**Purpose:** Custom styling for Apex dashboards and workflow in Obsidian

---

## Available Snippets

### 1. `dashboard-styling.css`
**Purpose:** Larger emojis and better visibility for dashboards  
**Applies to:** All dashboard files (Apex_Dashboard, Consulting_Dashboard, Client Dashboards)

**Features:**
- Emojis 20-30% larger (better for high-res monitors)
- Section labels (📁, 📑, 📚) more visible
- Better line spacing for readability

**Enable:** Settings → Appearance → CSS snippets → Toggle ON

---

### 2. `layout-and-buttons.css`
**Purpose:** Wider content area and inline button layout  
**Applies to:** All Obsidian files in Apex_Next

**Features:**
- Content width: 1400px (instead of default ~700px)
- Workflow buttons display inline (not stacked vertically)
- Better use of screen space

**Enable:** Settings → Appearance → CSS snippets → Toggle ON

---

## How to Enable

1. Open Obsidian Settings (⚙️)
2. Go to **Appearance**
3. Scroll to **CSS snippets**
4. Click refresh icon (🔄) if snippets don't appear
5. Toggle ON the snippets you want

**Recommended:** Enable both for best dashboard experience

---

## Customization

### Adjust Emoji Size
Edit `dashboard-styling.css`:
```css
a[href*="obsidian://"] {
    font-size: 1.3em;  /* Change to 1.5em for larger */
}
```

### Adjust Content Width
Edit `layout-and-buttons.css`:
```css
.markdown-preview-view .markdown-preview-sizer {
  max-width: 1400px !important;  /* Change to 1600px for wider */
}
```

---

## Troubleshooting

**Snippets not appearing?**
- Click refresh icon (🔄) in CSS snippets section
- Restart Obsidian

**Changes not applying?**
- Toggle snippet OFF then ON
- Reload Obsidian (Ctrl/Cmd + R)

**Conflicts with theme?**
- Try disabling theme temporarily
- Some themes override snippet styles
