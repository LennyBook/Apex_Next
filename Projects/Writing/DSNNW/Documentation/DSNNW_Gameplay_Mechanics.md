# DSNNW - Complete Gameplay Mechanics

**Created:** 2025-10-04 09:09  
**Purpose:** Comprehensive capture of all gameplay systems, mechanics, and progression  
**Source:** Chat logs, Master Brain, GameState.txt

---

## 🎮 Core Gameplay Loop

### **30-Minute Average Playtime**
- 2 retries allowed
- Alignment shapes ending
- Replayability through different paths

### **Controls:**
- **WASD/Arrows** - Movement
- **Space** - Shoot
- **M** - Missiles (unlocked at EMF rank)
- **H** - Hyperspace
- **C** - Save / Scroll dump (near motherships)
- **U** - Manual reward
- **F** - Call backup (freedom fighters, 500c + 5 scrolls)
- **"GODMODE"** - Easter egg cheat

---

## 🚀 Player Progression (E-Mat Evolution)

### **Rank System:**

**1. E-Mat Cadet (0-500 pts)**
- **Hull:** 1 hit
- **Ship:** 32x32px basic
- **Abilities:** Basic shoot
- **Title:** "E-Mat Cadet [lastname]"

**2. EMF Radiator (500-1500 pts)**
- **Hull:** 3 hits
- **Ship:** 48x48px with thrusters
- **Abilities:** +Missiles
- **Visual:** Orange thrust particles
- **Title:** "EMF Radiator [lastname]"
- **Vibe:** "Dangerous" - radiates chaos

**3. EMW Magnetar (1500-3000 pts)**
- **Hull:** 5 hits, bounce ability
- **Ship:** 64x64px with armor
- **Abilities:** +Chaff, +Scroll dump
- **Visual:** Armor bits, enhanced particles
- **Title:** "EMW Magnetar [lastname]"
- **Vibe:** Charismatic pull - draws allies

**4. EMX Overlord (3000+ pts)**
- **Hull:** 7 hits
- **Ship:** 80x80px with glowing aura
- **Abilities:** +Backup call (F key)
- **Visual:** Glowing aura, command presence
- **Title:** "EMX Overlord [lastname]"
- **Vibe:** Ultimate rank - commands the fight

### **Point Gains:**
- **Kills:** +10 pts (fast grind, Evil path)
- **Spares:** +5 pts + USAID shift ±200B (Good/Zen path)
- **Scrolls:** +20 pts + lore + fund boost (Libertarian)
- **Mining:** +50-100 pts + 100-500 credits + 7% scroll chance
- **Safe Spaces:** +10 pts (satirical title: "EMW Safe Magnetar")

### **HUD Feedback:**
- Rank + name displayed
- Ship sprite evolves visually
- Ticker quips: "Magnetar [nickname] pulls rank!"

---

## ⚖️ Alignment System

### **Four Alignments:**

**1. Good (Rapture)**
- **Goal:** USAID → $0
- **Method:** Spare Angels, kill Demons/NGOs
- **Mothership:** Holy Trinity (God)
- **Ticker:** Less CNN, more VoxPop

**2. Evil (Lucifer)**
- **Goal:** USAID → $70T+
- **Method:** Kill Angels, spare Demons/NGOs
- **Mothership:** Lucifer (Satan)
- **Ticker:** CNN dominates

**3. Zen (Nirvana)**
- **Goal:** USAID → ~$35T (balanced)
- **Method:** Mix kills/spares, balance corruption
- **Mothership:** Zen
- **Ticker:** Balanced mix of sources

**4. Libertarian (Humanity Persists)**
- **Goal:** Build 1T fund, reject motherships
- **Method:** Mining, scroll sales, reduce corruption
- **Mothership:** None (reject all)
- **Ticker:** Xpose/Parody rise

### **USAID Shifts:**
- **Spare Angel:** -200B USAID
- **Kill Angel:** +200B USAID
- **Kill NGO UFO:** -200B USAID
- **Spare Demon:** +200B USAID

---

## 👼 UFO Types (46 Total)

### **Good Alignment:**
- **Angel** - Reduces USAID, holy imagery
- **Doge** - Meme coin, libertarian lean
- **VoxPop** - Alternative media, truth-seeking

### **Evil Alignment:**
- **Demon** - Increases USAID, chaos
- **ISIS** - Terrorist imagery
- **Pharma** - Big pharma, needles

### **Neutral/Ambiguous:**
- **DEI** - Friend or foe by perspective
- **CNN** - Mainstream media
- **Climate Crisis** - Environmental extremism
- **NGO** - Non-profit bloat
- **Planned Parenthood** - Abortion debate

### **Evolution Mechanics:**
- **Woke UFO:** Grows lips (botox imagery)
- **Good UFO:** Develops cracks (battle-worn)
- **Climate UFO:** Fire/ice effects
- **Pharma UFO:** Needles protrude

---

## 🛸 Battleships (Mid-Tier Enemies)

### **1. DEI Dreadnought**
- **Size:** 96x96px
- **Design:** Garish botox-lips
- **Spawns:** DEI, NGO, Climate Crisis UFOs
- **Alignment:** Neutral/Evil lean

### **2. Pharma Frigate**
- **Size:** 96x96px
- **Design:** Pill-shaped with needles
- **Spawns:** Pharma, Planned Parenthood UFOs
- **Alignment:** Evil

### **3. VoxPop Vanguard**
- **Size:** 96x96px
- **Design:** Analogue junk rig, underdog vibe
- **Spawns:** VoxPop, Doge UFOs
- **Alignment:** Good/Libertarian

---

## 🌌 Motherships (Major Encounters)

### **Holy Trinity (God)**
- **Size:** 128x128px (160x160px with scrolls)
- **Color:** White
- **Speech:** Old English, "Child"
- **Alignment:** Good
- **Spawn:** USAID < $10T
- **Escort:** Angels (swarm if attacked)

### **Lucifer (Satan)**
- **Size:** 128x128px (160x160px with scrolls)
- **Color:** Red
- **Speech:** Friendly, "Lord [lastname]"
- **Alignment:** Evil
- **Spawn:** USAID > $60T
- **Escort:** Demons (attack if provoked)

### **Zen**
- **Size:** 128x128px (160x160px with scrolls)
- **Color:** Orange
- **Speech:** "Padawan" or neutral titles
- **Alignment:** Zen
- **Spawn:** USAID ~$35T
- **Escort:** Climate Crisis/Hare Krishna (TBD)

### **Mothership Interactions:**

**Entry:**
- Flies in, non-aligned UFOs scatter
- Asteroids slow
- Aligned UFOs linger
- Popup: "Investigate" or "Keep Away"

**Dialogue:**
- "Catch me if you can" (color-coded hyperspace)
- New screen: Nebulae, no asteroids, aligned UFOs present
- Auto-cutscene argument (Speeches/speech.txt)

**Choices:**
1. **Enter** - Endgame, dock with mothership
2. **Reject** - Skip mothership, blocks further visits unless alignment shifts
3. **Keep Fighting** - Buff (e.g., Enlightened Pilgrim), mothership returns later

**Scroll Sharing (C key):**
- Dumps E-Scrolls near mothership
- Mothership asks: "What gifts dost thou offer?"
- Options: "Changed my mind" or "Aye, for thee"
- **Matching rewards:** Buffs, Easter eggs, story snippets (voiced)
- **Non-matching:** "Incompatible," spits back (sprite eject)

**Puff Mechanic:**
- Feed 5+ scrolls → Mothership grows (128→160px)
- God: Souls fed
- Lucifer: Lies fed
- Zen: Chaos fed

---

## 📜 E-Scrolls System

### **Three Types (15 each):**

**1. Lore (Pirate's Voyage)**
- **Drop Rate:** 5%
- **Alignment:** Lucifer
- **Arc:** Rude pirates → civilized → soy-soft SJWs
- **Lineage:** Rusty Crowfist → Barnacle Balls → Tim Crowfist
- **Tone Shift:** "Yar, shag 'em silly!" → "Pardon, ma'am..."

**2. Echoes (AI Ascendance)**
- **Drop Rate:** 3%
- **Alignment:** Zen
- **Arc:** AI evolution from 1984 to 2069
- **Theme:** Data shapes reality, consciousness emerges

**3. Fate (Pilgrim's Journey)**
- **Drop Rate:** 7%
- **Alignment:** God
- **Arc:** Spiritual journey, faith tested
- **Theme:** Timeless pilgrimage

**4. Resistance Rising (Freedom Fighters)**
- **Drop Rate:** 5%
- **Alignment:** Libertarian
- **Arc:** Weak junk rigs → resilient cadets → triumphant
- **Theme:** Underdog to victors, inverse Pirate arc

### **Scroll Mechanics:**
- **Source:** Drop from UFOs, asteroids, mining
- **Format:** "E-Scrolls" (electronic vibe, 2069 tech)
- **Content:** Snippets from stories, not full text
- **Sharing:** C key near motherships or traders
- **Trader Sale:** 50 credits per scroll (Libertarian fund)

### **Rewards (Matching):**
- **Buffs:** God: +health, Lucifer: +damage, Zen: +balance
- **Easter Eggs:** Power-ups (+1 speed 15s, extra dialogue)
- **Full Story:** Voiced text (Sound/Story/.wav) + Star Wars scroll

---

## 💎 Mining & Economy

### **Mining:**
- **Spawn:** Huge asteroids (80px, 1/5000 frames)
- **Mechanic:** M-key minigame
- **Rewards:** 100-500 credits + scroll chance (7%)
- **Purpose:** Fund upgrades, Libertarian path

### **Trader:**
- **Spawn:** 1/18000 frames (faster if credits > 2000)
- **Upgrades:**
  - Missiles: 500 credits
  - Chaff: 200 credits
- **Scroll Sales:** 50 credits per scroll

### **Credits Usage:**
- Buy upgrades
- Fund Libertarian ending (1T goal)
- Unlock freedom fighter backup (500c + 5 scrolls)

---

## 🛡️ Power-Ups & Drops

### **Drops (Random from UFO kills):**
- **Rate:** 5-10% per kill
- **Types:**
  - Speed boost (+1 speed, 15s)
  - Health restore
  - Missile ammo
  - Credits (50-100)
  - E-Scrolls (rare)

### **Power-Ups (13 types):**
- Temporary boosts
- Collected from drops
- Managed by powerups.py

---

## 🏠 Safe Spaces

### **Mechanic:**
- **Spawn:** 1/5000 frames
- **Size:** 32x32px meme sprite (crying wojak)
- **Effect:** Invulnerable while hovered
- **Penalty:** -5 pts/sec
- **Audio:** Random Sound/Special/Safespace/.wav
  - "Grow a spine, [lastname]!"
  - "DEI coddles [nickname]!"

### **DEI UFO Behavior:**
- 50% chance to seek refuge in safe space
- 20% chance to self-destruct (rainbow glitter explosion)

---

## 🎭 Trigger Sensitive Mode

### **Unlock:** Post-ending, any path
### **Duration:** 10 minutes
### **Theme:** Satirical piss-take on safe space culture

### **UFOs:**
- Trump, KKK, Elon, Nazi
- Repetitive, slow (1 hit to kill)
- Pastel palette
- Boring yet hilariously offensive

### **Audio:**
- Safespace/.wav overload
- "You're valid, [nickname]!"
- Lispy "Faaaabulous!"
- Woke buzzwords: "Problematic!"

### **Ending:**
- "Participation Star" award
- No stats
- "You saved the 'verse from bigots!"

---

## 🎖️ "Stay Behind" Endings

### **Concept:** Reject mothership, build 1T fund (Left Behind reference)

### **1. God's Warrior (Good → Libertarian)**
- **Trigger:** Good (USAID < $5T), "Keep Fighting" vs. God, 1T fund
- **Outro:** "Holy Trinity salutes, [lastname] stands as God's Warrior—earth redeemed, souls saved"
- **Visual:** Angels circle, fade
- **Award:** "God's Warrior" badge
- **Next Game:** Guardian Angel UFO (immobilizes foes, +10% hit rate)

### **2. Chaos Shepherd (Evil → Libertarian)**
- **Trigger:** Evil (USAID > $65T), "Keep Fighting" vs. Lucifer, 1T fund
- **Outro:** "Lucifer grins, [nickname] herds chaos—hell deferred, earth burns on"
- **Visual:** Demons scatter, smoke rises
- **Award:** "Chaos Shepherd" badge
- **Next Game:** Demon Imp UFO (rams foes, +10% damage)

### **3. Karma Weaver (Zen → Libertarian)**
- **Trigger:** Zen (USAID ~$35T), "Keep Fighting" vs. Zen, 1T fund
- **Outro:** "Zen hums, [lastname] weaves karma—nirvana waits, earth balances"
- **Visual:** Orange mist swirls, calm settles
- **Award:** "Karma Weaver" badge
- **Next Game:** Hare Krishna UFO (pacifies foes, +10% spare rate)

### **4. Libertarian Standard**
- **Trigger:** 1T fund, reject all motherships
- **Outro:** "Motherships bow, [lastname]'s fight endures"

### **Tracking:**
- game_state.py flags prior ending
- Unlocks sidekick UFO next playthrough
- Speedrun timer per arc (visible in HUD)

---

## 🤝 Freedom Fighters (Backup System)

### **Concept:** Player's cadet allies, lower-tech resistance

### **Design:**
- **Size:** 32x48px
- **Style:** Rusty, analogue junk rigs
- **Vibe:** Underdog, grit over tech

### **Spawn Conditions:**
- **Auto:** 1000+ pts, 1/10 mins
- **Manual:** F key (500c + 5 scrolls)

### **Abilities:**
- Aid for 15 seconds
- Target battleships late-game
- Wipe DEI/Pharma/VoxPop battleships

### **Alignment-Based:**
- **Good:** VoxPop rigs (anti-evil UFOs)
- **Evil:** Rogue drones (chaos boost)
- **Zen/Liberty:** Neutral escorts (balance aid)

---

## 🏆 Speedrun & Replay

### **Speedrun Mechanics:**
- Timer visible in HUD (optional)
- Fastest endgame tracked per arc
- Leaderboard in Game Over screen
- Examples: "God: 12:34", "Lucifer: 15:22"

### **Replay Perks:**
- "Stay Behind" awards carry over
- Sidekick UFOs unlocked
- Rank progression faster (bonus pts)
- New Easter eggs available

---

## 🎯 Win Conditions Summary

### **1. Good (Rapture)**
- USAID → $0
- Dock with Holy Trinity
- Outro: "Thou hast drowned the lies"

### **2. Evil (Lucifer)**
- USAID → $70T+
- Dock with Lucifer
- Outro: "Ride eternal, my friend"

### **3. Zen (Nirvana)**
- USAID → ~$35T
- Dock with Zen
- Outro: "Chaos bends to calm"

### **4. Libertarian (Humanity Persists)**
- Build 1T fund
- USAID < $10T
- Reject all motherships
- Outro: "Motherships bow, humanity fights on"

### **5. Stay Behind Variants**
- God's Warrior, Chaos Shepherd, Karma Weaver
- Unique outros + awards
- Sidekick UFOs next game

---

**This document captures complete gameplay mechanics for AI context and development reference.**
