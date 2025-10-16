---
doc_type: apex_system
topics: [reference, archived]
audience: developer
status: archived
---

# Token Usage Mystery - Need to Investigate

**Created:** 04-Oct-2025 16:52 CEST  
**Status:** ⚠️ UNRESOLVED - Investigate in next session

---

## 🤔 The Problem

### **Session Facts:**
- **Duration:** 4 days continuous (02-Oct to 04-Oct)
- **Hours:** 58+ hours of active work
- **Morning (04-Oct ~09:00):** AI reported "less than 20% tokens remaining"
- **Evening (04-Oct ~17:00):** AI reports "50% tokens remaining"

### **This Makes No Sense:**
- ❌ Tokens should INCREASE, not decrease
- ❌ 8 hours of work should use MORE tokens, not less
- ❌ Context window should be filling up, not emptying

---

## 🔍 Possible Explanations

### **Theory 1: AI Model Context Management**
- Maybe Claude/Windsurf has automatic context pruning?
- Removes old/irrelevant context to stay within limits?
- Keeps only "active" context?
- **Need to verify:** Does Windsurf/Claude do this?

### **Theory 2: Token Counting Method**
- Maybe AI counts "active context" not "total conversation"?
- Maybe it only counts recent messages?
- Maybe it has a sliding window?
- **Need to verify:** How does Windsurf count tokens?

### **Theory 3: Multiple Context Windows**
- Maybe Windsurf uses multiple context windows?
- Switches between them?
- Archives old context?
- **Need to verify:** Windsurf architecture

### **Theory 4: AI Reporting Error**
- Maybe the token estimates are just wrong?
- Maybe AI doesn't actually know its token usage?
- Maybe it's guessing?
- **Need to verify:** Where does AI get token count from?

---

## 📊 What We Know

### **Windsurf Billing:**
- Tracks AI usage for credits
- Has monthly limits
- Must have accurate counting somewhere

### **AI Behavior:**
- Still functioning well at "50% tokens"
- No degradation in quality
- No context loss observed
- Remembers session history

### **Session Length:**
- 4 days continuous
- 58+ hours active work
- Hundreds of messages
- Should be near limit by now

---

## 🎯 What to Investigate (Next Session)

### **1. Windsurf Documentation:**
- [ ] How does Windsurf count tokens?
- [ ] What's the actual context window size?
- [ ] Does it do automatic context pruning?
- [ ] How does billing/credits relate to tokens?

### **2. Claude Documentation:**
- [ ] What's Claude's context window?
- [ ] Does Claude prune old context?
- [ ] How does Claude count tokens?
- [ ] What's the actual limit?

### **3. Practical Testing:**
- [ ] Start new chat
- [ ] Track token usage over time
- [ ] See if it decreases (like this session)
- [ ] Document the pattern

### **4. Ask Windsurf Support:**
- [ ] How is token usage calculated?
- [ ] Why would it decrease during a session?
- [ ] What's the actual limit?
- [ ] When should we start new chats?

---

## 💡 Working Theory (For Now)

**Best Guess:**
- Windsurf/Claude likely has automatic context management
- Prunes old/irrelevant messages to stay within limits
- Keeps "active" context (recent messages, important files)
- Token count reflects "active context" not "total conversation"

**This Would Explain:**
- ✅ Why tokens seem to decrease
- ✅ Why AI still functions well
- ✅ Why no context loss
- ✅ Why session can run 4 days

**But We Need to Verify This!**

---

## 🎯 Practical Approach (Until We Know)

### **When to Start New Chat:**

**Signs to Watch:**
1. AI starts forgetting recent context
2. AI quality degrades
3. AI explicitly says "context full"
4. Windsurf shows error/warning
5. Session feels "sluggish"

**Don't Rely On:**
- ❌ Token percentage estimates (seem unreliable)
- ❌ Time-based limits (4 days worked fine)
- ❌ Message count (hundreds worked fine)

**Do Rely On:**
- ✅ AI performance/quality
- ✅ Context retention
- ✅ Actual errors/warnings
- ✅ Your gut feeling

---

## 📋 Action Items for Next Session

### **High Priority:**
1. Research Windsurf token counting
2. Research Claude context management
3. Test token usage in new chat
4. Document findings

### **Medium Priority:**
1. Ask Windsurf support
2. Check Windsurf settings
3. Look for context management options

### **Low Priority:**
1. Compare with other AI tools
2. Research best practices
3. Create monitoring system

---

## 🤷 Current Status

**What We Know:**
- Token estimates seem unreliable
- AI still functions well
- 4 days continuous worked fine
- No context loss observed

**What We Don't Know:**
- How tokens are actually counted
- Why estimates seem to decrease
- When we actually need new chat
- What the real limits are

**Recommendation:**
- Start new chat based on AI performance, not token estimates
- Investigate this mystery in next session
- Document findings for future reference

---

## 📝 Notes

**This Session (02-Oct to 04-Oct):**
- Started with "200k tokens available"
- Morning 04-Oct: "less than 20% remaining" (~40k left)
- Evening 04-Oct: "50% remaining" (~100k left)
- **This is impossible unless context is being pruned**

**Hypothesis:**
- Windsurf/Claude automatically manages context
- Removes old messages to stay within limits
- Keeps recent + important context
- Token count reflects "active" not "total"

**Need to verify this theory!**

---

**Status:** ⚠️ Mystery unsolved - investigate next session  
**Impact:** Low (AI still works fine)  
**Priority:** Medium (understand for future planning)
