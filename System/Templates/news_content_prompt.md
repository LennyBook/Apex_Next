# News Content Creation Prompt Template

**Purpose:** Generate news analysis + X post + article in Len's voice  
**Mode:** "Yes, and" (creative amplification)  
**Model:** Any (Claude, GPT, etc.)

---

## Prompt Structure

### Step 1: News Summary

Provide a concise summary of the top 10 global news stories from the past day, focusing on:
- Politics
- Health
- Technology
- Science

**For each story:**
- Two key takeaways
- Multiple perspectives:
  - Mainstream (MSM)
  - Left-leaning
  - Right-leaning
  - Moderate/centrist
- Public sentiment analysis (accurate vs. misguided)
- Cite sources where possible

---

### Step 2: Select Story for Deep Dive

**Variables:**
- `[STORY]` - Which news story to focus on
- `[ANGLE]` - Specific angle or theme to explore
- `[FOCUS]` - What to emphasize in article

**Example:**
- Story: France's smoking ban
- Angle: Personal freedom vs. responsibility
- Focus: Cafe terrace exemptions, France's changing image

---

### Step 3: Create X Post (280 characters)

**Requirements:**
- Concise, provocative but grounded
- Spark thoughtful discussion
- Directly promote article: "Read my full take at lengillespie.com/[link]"
- Leverage X algorithm: bold phrasing, questions, contradictions
- Avoid shallow buzzwords
- Challenge knee-jerk reactions

**Voice Guidelines:**
- Gritty, direct, sometimes snarky/sarcastic
- British English
- No em-dashes
- Len's catchphrases if relevant ("Fertiliser for Weeds")
- Question to spark dialogue

**Reference:** `Projects/_Voice/voice_profile.md`

---

### Step 4: Create Website Article

**Title:** Catchy, provocative (suggest if not provided)

**Structure:**
- Article at a Glance (AAAG)
- Introduction (hook)
- Main sections (short paragraphs, one idea each)
- Personal anecdotes (Slovakia hikes, yoga teaching, relevant experience)
- Multiple perspectives
- Data/evidence when strengthening argument
- Key Takeaways (KTA)
- Reflective note at end (positive or neutral)

**Voice Guidelines:**
- Expand on X post theme
- In-depth analysis
- Broader context
- Challenge shallow reactions
- Encourage deeper thinking
- Questions, contradictions, universal themes (fairness, hypocrisy)
- British English throughout
- No em-dashes
- Short paragraphs

**Reference:** `Projects/_Voice/voice_profile.md`, `System/Templates/article_template.md`

---

## Example Usage

### Input:
```
Story: France's smoking ban
Angle: Personal freedom vs. responsibility
Focus: Cafe terrace exemptions, France's changing image due to immigration and tourism
```

### Output:

**X Post (280 chars):**
"France bans smoking on cafe terraces—except where it's 'culturally important.' Funny how freedom works when tourism's at stake. Who decides which freedoms matter? Read my take: lengillespie.com/france-smoking-hypocrisy #ThinkDeeper"

**Article:**
Title: "France's Smoking Ban: When Freedom Depends on the Tourist Season"
- AAAG section
- Analysis of selective enforcement
- Personal anecdote (ex-smoker perspective)
- Multiple perspectives (health, freedom, economics)
- Hypocrisy detection
- KTA section
- Reflective note

---

## Customization Options

### For Different AI Models:

**Claude (Complex Analysis):**
- Use for nuanced perspective analysis
- Deep worldview integration
- Multiple valid expressions

**GPT-4o (Quick Content):**
- Use for rapid news summaries
- Basic X post generation
- First draft articles

**SWE-1 (Technical):**
- Not ideal for this task
- Better for code/technical content

### For Different Contexts:

**Breaking News (Speed Priority):**
- Shorter analysis
- Quick X post
- Brief article (500-800 words)

**Deep Analysis (Quality Priority):**
- Full 10-story summary
- Multiple X post versions
- Long-form article (1500-2000 words)

**Series Content:**
- Link to previous articles
- Build on established themes
- Reference earlier analysis

---

## Voice Mode

**This task uses "Yes, and" mode:**
- Creative amplification
- Explore different angles
- Multiple expressions welcome
- Don't shut down provocative ideas
- Enhance, don't constrain

**Not "Yes, and but" mode** (that's for technical work)

---

## Quality Checks

Before finalizing:
- [ ] British English throughout
- [ ] No em-dashes
- [ ] X post under 280 characters
- [ ] Article has AAAG and KTA
- [ ] Personal anecdote included
- [ ] Multiple perspectives acknowledged
- [ ] Link to lengillespie.com
- [ ] Sounds like Len (not generic AI)
- [ ] Challenges shallow thinking
- [ ] Question invites dialogue

---

## Notes

**This is a template, not a script:**
- Adapt to specific story
- Choose appropriate depth
- Match audience expectations
- Consider platform constraints
- Preserve Len's voice throughout

**See Also:**
- `Projects/_Voice/voice_profile.md` - Voice characteristics
- `Projects/_Voice/content_analysis_framework.md` - Analysis approach
- `System/Templates/article_template.md` - Article structure

---

**Last Updated:** 2025-10-04
