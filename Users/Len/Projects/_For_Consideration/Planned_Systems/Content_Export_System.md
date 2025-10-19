# Content Export System

**Created:** 2025-10-01
**Purpose:** Convert articles to multiple formats (HTML, PDF, social posts)

---

## Overview

This system converts your markdown articles to:
1. ✅ **Website HTML** - Styled, responsive, SEO-optimized
2. ✅ **PDF** - Formatted for reading/printing
3. ✅ **E-book (EPUB)** - For e-readers
4. ✅ **Social Media Posts** - Promotional content
5. ✅ **Email Newsletter** - Formatted for email

---

## Export Commands (AI)

### **When User Says: "/export html"**

**AI Procedure:**

1. **Read Article**
   ```
   Load markdown file
   Parse frontmatter (title, date, tags)
   Extract sections
   ```

2. **Generate HTML**
   ```html
   <!DOCTYPE html>
   <html lang="en-GB">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>[Article Title] | Len's Blog</title>
       <meta name="description" content="[First paragraph or custom description]">
       <meta name="keywords" content="[tags from frontmatter]">
       <meta name="author" content="Len">
       <meta property="og:title" content="[Article Title]">
       <meta property="og:description" content="[Description]">
       <meta property="og:image" content="[Featured image URL]">
       <meta property="og:url" content="[Article URL]">
       <link rel="stylesheet" href="/css/article.css">
   </head>
   <body>
       <article class="article-content">
           <header class="article-header">
               <h1>[Article Title]</h1>
               <div class="article-meta">
                   <time datetime="[YYYY-MM-DD]">[Formatted Date]</time>
                   <span class="reading-time">[X] min read</span>
                   <div class="article-tags">
                       [Tags as links]
                   </div>
               </div>
           </header>
           
           <div class="article-glance">
               <h2>Article at a Glance</h2>
               [Key points as formatted list]
           </div>
           
           <div class="article-body">
               [Converted markdown content with proper HTML structure]
           </div>
           
           <div class="article-takeaways">
               <h2>Key Takeaways</h2>
               [Formatted takeaways]
           </div>
           
           <div class="article-related">
               <h2>Related Content</h2>
               [Related article cards with thumbnails]
           </div>
           
           <footer class="article-footer">
               <div class="article-navigation">
                   [Previous/Next article links]
               </div>
               <div class="article-share">
                   [Social sharing buttons]
               </div>
           </footer>
       </article>
   </body>
   </html>
   ```

3. **Apply Styling**
   ```css
   /* Responsive design */
   /* Typography optimized for reading */
   /* Code syntax highlighting */
   /* Mobile-friendly */
   ```

4. **Save Output**
   ```
   Save to: Websites/Main_Site/content/[article-slug].html
   ```

---

### **When User Says: "/export pdf"**

**AI Procedure:**

1. **Read Article**
2. **Generate PDF-formatted HTML**
   ```html
   <!-- Optimized for print -->
   <!-- Page breaks at logical points -->
   <!-- Table of contents -->
   <!-- Page numbers -->
   ```

3. **Convert to PDF**
   ```bash
   # Using pandoc or similar
   pandoc article.md -o article.pdf \
     --pdf-engine=xelatex \
     --toc \
     --number-sections \
     --highlight-style=tango
   ```

4. **Save Output**
   ```
   Save to: Articles/published/pdf/[article-slug].pdf
   ```

---

### **When User Says: "/export social"**

**AI Procedure:**

1. **Read Article**
2. **Extract Key Points**
3. **Generate Social Posts**

**Post 1: Announcement**
```
🎯 New article: [Title]

[Hook - first compelling sentence]

What you'll learn:
• [Key point 1]
• [Key point 2]
• [Key point 3]

Read more: [link]

#[relevant] #[hashtags]
```

**Post 2: Key Insight**
```
[Compelling quote or insight from article]

This is what I learned while [context].

Full article: [link]

#[hashtags]
```

**Post 3: Question/Engagement**
```
[Thought-provoking question from article]

I explored this in my latest article about [topic].

What's your experience with this?

[link]

#[hashtags]
```

**Post 4: Thread (X/Twitter)**
```
🧵 Thread: [Article Topic]

1/ [Hook and context]

2/ [First key point with example]

3/ [Second key point with example]

4/ [Third key point with example]

5/ [Conclusion and link]

Full article: [link]
```

**Post 5: Visual Quote**
```
[Generate image with quote from article]
[Article title and URL at bottom]
```

4. **Save Outputs**
   ```
   Save to: Writing/SocialMedia/posts.md
   Add section: "Promoting: [Article Title]"
   ```

---

### **When User Says: "/export all"**

**AI Procedure:**

1. Export HTML
2. Export PDF
3. Export social posts
4. Generate newsletter version
5. Update registries
6. Create checklist

**Output:**
```
✅ Exported to HTML: Websites/Main_Site/content/article.html
✅ Exported to PDF: Articles/published/pdf/article.pdf
✅ Created 5 social posts: Writing/SocialMedia/posts.md#article-promo
✅ Updated article registry
✅ Created publishing checklist

Ready to publish!
```

---

## Related Content Banners

### **AI Generates HTML for Related Articles**

```html
<div class="related-article-card">
    <img src="[thumbnail]" alt="[Article title]">
    <div class="card-content">
        <h3><a href="[url]">[Article Title]</a></h3>
        <p>[First 100 characters of article]...</p>
        <a href="[url]" class="read-more">Read more →</a>
    </div>
</div>
```

### **AI Determines Related Content**

**Criteria:**
1. Same topic/tags
2. Same series
3. Referenced in article
4. Similar audience level
5. Complementary concepts

**Example:**
```
Article: "Neural Networks in Gaming"

Related content AI suggests:
1. "Python for Game Development" (complementary skill)
2. "DSNNW: Building an AI Game" (concrete example)
3. "Machine Learning Basics" (prerequisite knowledge)
```

---

## Project Promotion Banners

### **AI Generates Promotional Banners**

**For Books:**
```html
<div class="promo-banner book-promo">
    <img src="[book-cover]" alt="[Book title]">
    <div class="promo-content">
        <h4>📚 Related Book</h4>
        <h3>[Book Title]</h3>
        <p>[Brief description related to article topic]</p>
        <a href="[link]" class="cta-button">Learn More</a>
    </div>
</div>
```

**For Games:**
```html
<div class="promo-banner game-promo">
    <img src="[game-screenshot]" alt="[Game title]">
    <div class="promo-content">
        <h4>🎮 Try It Yourself</h4>
        <h3>[Game Title]</h3>
        <p>See these concepts in action in my game.</p>
        <a href="[link]" class="cta-button">Play Now</a>
    </div>
</div>
```

**For Guides:**
```html
<div class="promo-banner guide-promo">
    <div class="promo-content">
        <h4>📖 Free Guide</h4>
        <h3>[Guide Title]</h3>
        <p>Get my comprehensive guide on [topic].</p>
        <a href="[link]" class="cta-button">Download Free</a>
    </div>
</div>
```

### **AI Decides Where to Place Banners**

**Placement logic:**
1. **After introduction** - If guide/book is prerequisite
2. **Mid-article** - If example/tool is referenced
3. **Before takeaways** - If next step in learning
4. **After article** - If related but not essential

**Example:**
```markdown
## Introduction
[Content...]

<!-- AI inserts: Book banner if it's prerequisite -->

## Main Content
[Content...]

<!-- AI inserts: Game banner when mentioning DSNNW -->

## Key Takeaways
[Content...]

<!-- AI inserts: Guide banner as next step -->
```

---

## CSS Styling (AI Generates)

### **When User Says: "Style this article for my website"**

**AI Procedure:**

1. **Read Current Site CSS**
   ```
   Load: Websites/Main_Site/css/article.css
   Understand: Color scheme, typography, layout
   ```

2. **Read Article Content**
   ```
   Identify: Code blocks, images, lists, quotes
   Determine: What styling needed
   ```

3. **Generate Custom CSS**
   ```css
   /* Article-specific styling */
   .article-content {
       max-width: 800px;
       margin: 0 auto;
       padding: 2rem;
       font-family: 'Georgia', serif;
       line-height: 1.8;
       color: #333;
   }
   
   .article-header h1 {
       font-size: 2.5rem;
       margin-bottom: 1rem;
       color: #1a1a1a;
   }
   
   .article-glance {
       background: #f8f9fa;
       border-left: 4px solid #007bff;
       padding: 1.5rem;
       margin: 2rem 0;
   }
   
   .article-body code {
       background: #f4f4f4;
       padding: 0.2rem 0.4rem;
       border-radius: 3px;
       font-family: 'Monaco', monospace;
   }
   
   .article-body pre {
       background: #2d2d2d;
       color: #f8f8f2;
       padding: 1.5rem;
       border-radius: 5px;
       overflow-x: auto;
   }
   
   .related-article-card {
       border: 1px solid #e0e0e0;
       border-radius: 8px;
       padding: 1rem;
       margin: 1rem 0;
       transition: box-shadow 0.3s;
   }
   
   .related-article-card:hover {
       box-shadow: 0 4px 12px rgba(0,0,0,0.1);
   }
   
   @media (max-width: 768px) {
       .article-content {
           padding: 1rem;
       }
       
       .article-header h1 {
           font-size: 1.8rem;
       }
   }
   ```

4. **Apply to Article**
5. **Show Preview**

---

## Automation Workflow

### **Complete Publishing Flow**

**User:**
```
"I've finished my article on task dependencies. Publish it."
```

**AI:**
```
Publishing article: "Managing Task Dependencies"

Step 1: Checking article...
✅ Title present
✅ Content complete
✅ Images added
✅ Links verified
✅ British English spelling
✅ Voice profile match

Step 2: Generating exports...
✅ HTML version created
✅ PDF version created
✅ 5 social posts created
✅ Newsletter version created

Step 3: Updating registries...
✅ Added to article registry
✅ Updated topics map
✅ Linked related content

Step 4: Publishing...
✅ Uploaded to website
✅ Set publication date
✅ Generated sitemap entry
✅ Created RSS feed entry

Step 5: Promotion ready...
✅ Social posts saved to Writing/SocialMedia/posts.md
✅ Newsletter draft in Writing/Newsletter/draft.md
✅ Related articles updated with links

Article published: https://yoursite.com/task-dependencies

Next steps:
1. Review social posts and schedule
2. Send newsletter (draft ready)
3. Monitor comments/feedback

Want me to schedule the social posts?
```

---

## Summary

This system:
1. ✅ Converts markdown to multiple formats
2. ✅ Generates styled HTML for website
3. ✅ Creates PDF for download
4. ✅ Produces social media posts
5. ✅ Adds related content banners
6. ✅ Promotes your projects
7. ✅ Automates tedious formatting

**One article, multiple outputs, all automated.**

Ready to export your first article?
