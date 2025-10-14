# Reflections Dashboard

**Purpose:** Query and explore captured reflections for reuse in writing and AI collaboration

---

## 📊 All Reflections

```dataview
TABLE topic, mode, applies_to, date_captured as "Date", status
FROM "reflections"
SORT date_captured DESC
```

---

## 🔍 By Topic

### Amplification & Reduction
```dataview
TABLE applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(topic, "amplification") OR contains(topic, "reduction")
SORT date_captured DESC
```

### AI Collaboration
```dataview
TABLE applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(topic, "ai-collaboration")
SORT date_captured DESC
```

### Context & Modes
```dataview
TABLE applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(topic, "context") OR contains(topic, "mode")
SORT date_captured DESC
```

### Creative Process
```dataview
TABLE applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(topic, "creative") OR contains(topic, "writing")
SORT date_captured DESC
```

---

## 📝 By Application

### For Writing
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(applies_to, "writing")
SORT date_captured DESC
```

### For Game Design
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(applies_to, "game-design")
SORT date_captured DESC
```

### For Teaching
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(applies_to, "teaching")
SORT date_captured DESC
```

### For Social Media
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(applies_to, "social-media")
SORT date_captured DESC
```

---

## 🎯 By Mode

### Creative Mode
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(mode, "creative")
SORT date_captured DESC
```

### Technical Mode
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(mode, "technical")
SORT date_captured DESC
```

### Philosophical
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(mode, "philosophical")
SORT date_captured DESC
```

---

## 🔗 By Connections

### Aphorism Paradox
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(connections, "aphorism-paradox")
SORT date_captured DESC
```

### Cargo Cults
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(connections, "cargo-cults")
SORT date_captured DESC
```

### Fourth Wall Breaking
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(connections, "fourth-wall-breaking")
SORT date_captured DESC
```

### DSNNW
```dataview
TABLE topic, date_captured as "Date"
FROM "reflections"
WHERE contains(connections, "DSNNW")
SORT date_captured DESC
```

---

## 📚 For Series: Human/AI Interaction

```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE series_material = "human-ai-interaction"
SORT date_captured DESC
```

---

## 🎨 Active vs Archived

### Active Reflections
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE status = "active"
SORT date_captured DESC
```

### Archived Reflections
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE status = "archived"
SORT date_captured DESC
```

---

## 📅 By Date

### This Month
```dataview
TABLE topic, applies_to
FROM "reflections"
WHERE date_captured >= date(today) - dur(30 days)
SORT date_captured DESC
```

### This Week
```dataview
TABLE topic, applies_to
FROM "reflections"
WHERE date_captured >= date(today) - dur(7 days)
SORT date_captured DESC
```

### Today
```dataview
TABLE topic, applies_to
FROM "reflections"
WHERE date_captured = date(today)
```

---

## 🔎 Custom Queries

### Search by Keyword
Replace `[keyword]` with your search term:
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(file.content, "[keyword]")
SORT date_captured DESC
```

### Multiple Topics
```dataview
TABLE topic, applies_to, date_captured as "Date"
FROM "reflections"
WHERE contains(topic, "amplification") AND contains(topic, "context")
SORT date_captured DESC
```

---

## 💡 Quick Actions

**To create new reflection:**
1. Run `ai-reflect` in terminal
2. Paste prompt in AI chat
3. Share your thought
4. AI creates reflection file with metadata

**To find reflections:**
1. Use queries above
2. Click on reflection to open
3. Read verbatim statement + AI interpretation
4. Use as source material for writing

**To build on reflection:**
1. Find relevant reflection
2. Share with AI in new chat
3. AI references your exact words
4. Build new content from source

---

**Last Updated:** 2025-10-05
