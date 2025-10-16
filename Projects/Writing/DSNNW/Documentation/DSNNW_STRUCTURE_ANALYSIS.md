# DSNNW - Structure Analysis & Recommendations

**Created:** 2025-10-04 10:40  
**Purpose:** Deep analysis of existing structure and recommendations for Apex Next  
**Status:** In Progress - Deep Analysis

---

## 🔍 Current State Analysis

### **Code Locations:**

**1. Latest Code (Non-Working):**
- `/Users/len/Apex/Projects/Video_Games/Deep_Sea_NN_Wars/000 TEMP/LATEST NOT GOOD/DeepSeaNNWars/`
- **Date:** March 19, 2025 (most recent)
- **Status:** Modular structure, does not run
- **Files:** 12 Python files in Assets/Engine/
- **Size:** ~60KB total Python code

**2. Last Working Version:**
- `/Users/len/Apex/Projects/Video_Games/Deep_Sea_NN_Wars/asteroids.txt`
- **Date:** February 25, 2025
- **Status:** Single file, last working version
- **Size:** 1,260 lines, 69KB
- **Note:** Split into modules because Grok couldn't handle large file

**3. Earlier Versions:**
- `000 TEMP/26th Feb Sort of working/` - February 26, 2025
- `000 TEMP/5th March/` - March 5, 2025
- `000 TEMP/9th of March/` - March 9, 2025
- `000 TEMP/NEXT OLDEST NOT GOOD/` - March 19, 2025

### **Chronology:**
1. **Feb 25:** asteroids.txt (last working, single file)
2. **Feb 26:** Split into modules (sort of working)
3. **Mar 5-19:** Various attempts at modular structure (not working)
4. **Mar 19:** LATEST NOT GOOD (most complete modular, but broken)

---

## 📊 Section_Masters Analysis

### **Current 16 Modules:**

**01) Framework & Anatomy** (39 lines)
- Purpose: Structural glue for engine and assets
- **Assessment:** Meta-level, could be merged with 05) Game Engine

**02) Narrative Hub** (Not in Section_Masters - separate file)
- Purpose: Core story arcs
- **Assessment:** Essential, keep separate

**03) Text Elements** (70 lines)
- Purpose: Scrolls, poems, SMS, tickers
- **Assessment:** Essential, well-defined

**04) Gameplay** (29 lines)
- Purpose: Primary player actions
- **Assessment:** Essential, but overlaps with 05)

**05) Game Engine** (30 lines)
- Purpose: Python files driving game
- **Assessment:** Essential, core technical

**06) Player Data** (23 lines)
- Purpose: State tracking (n.json)
- **Assessment:** Essential, could merge with 05)

**07) Folder Structure** (89 lines - longest!)
- Purpose: Sitemap of assets
- **Assessment:** Meta-level, should be README not module

**08) Runtime Systems** (28 lines)
- Purpose: Background ticker, audio
- **Assessment:** Could merge with 05) or 03)

**09) UFO Framework** (30 lines)
- Purpose: 46 UFO types and spawn logic
- **Assessment:** Essential, keep separate

**10) Safe Spaces** (16 lines)
- Purpose: Retreat zones with penalties
- **Assessment:** Minor feature, could merge with 04) Gameplay

**11) Drops** (18 lines)
- Purpose: Random rewards
- **Assessment:** Minor feature, could merge with 04) Gameplay

**12) Random Visitors** (16 lines)
- Purpose: Unpredictable entities
- **Assessment:** Minor feature, could merge with 09) UFO Framework

**13) Power-ups** (Missing from Section_Masters!)
- Purpose: Temporary boosts
- **Assessment:** Should exist, merge with 11) Drops

**14) Mining** (16 lines)
- Purpose: Resource gathering
- **Assessment:** Minor feature, could merge with 15) Trading

**15) Trading & Shopping** (17 lines)
- Purpose: Economic actions
- **Assessment:** Could merge with 14) Mining as "Economy"

**16) Project Teamwork** (17 lines)
- Purpose: Devs and beta testers
- **Assessment:** Meta-level, should be in project root

---

## 🎯 Recommended Structure for Apex Next

### **Option A: Industry Standard (Recommended)**

```
Projects/Games/DSNNW/
│
├── _Hub.md                          # Central navigation
├── README.md                        # Project overview
├── CONTRIBUTING.md                  # For teamwork (replaces 16)
├── _Modules_Map.canvas              # Visual connections
│
├── Design/                          # Game design documents
│   ├── _Design_Hub.md
│   ├── Game_Design_Document.md     # Comprehensive GDD
│   ├── Narrative_Design.md         # Story, arcs, themes
│   ├── Gameplay_Mechanics.md       # Core mechanics
│   ├── UFO_Design.md               # 46 UFOs (replaces 09)
│   ├── Economy_Design.md           # Mining, trading (merges 14, 15)
│   ├── Audio_Design.md             # Sound, music, tickers
│   └── UI_UX_Design.md             # Interface, menus
│
├── Narrative/                       # Story content (replaces 02, 03)
│   ├── _Narrative_Hub.md
│   ├── Arcs/
│   │   ├── Arc_1_Good/
│   │   ├── Arc_2_Evil/
│   │   ├── Arc_3_Zen/
│   │   └── Arc_4_Libertarian/
│   ├── Scrolls/
│   │   ├── Lore_Pirates_Voyage/    # 15 scrolls
│   │   ├── Echoes_AI_Ascendance/   # 15 scrolls
│   │   ├── Fate_Pilgrim_Journey/   # 15 scrolls
│   │   └── Resistance_Rising/      # 15 scrolls
│   ├── Poems/                       # 28-29 poems
│   ├── SMS/                         # 25+ messages
│   ├── Dialogue/                    # Mothership speeches
│   └── Tickers/                     # News headlines
│
├── Code/                            # Game engine (replaces 05, 06, 08)
│   ├── _Engine_Hub.md
│   ├── src/                         # Source code
│   │   ├── main.py
│   │   ├── game_logic.py
│   │   ├── ufo_logic.py
│   │   ├── game_state.py
│   │   ├── assets.py
│   │   ├── constants.py
│   │   ├── endings.py
│   │   ├── rendering.py
│   │   ├── title_rendering.py
│   │   ├── gameplay_rendering.py
│   │   ├── game_over_rendering.py
│   │   └── powerups.py
│   ├── tests/                       # Unit tests
│   ├── docs/                        # Code documentation
│   │   ├── API_Reference.md
│   │   └── Architecture.md
│   └── README.md                    # Code overview
│
├── Assets/                          # Game assets (reference only)
│   ├── Text/                        # Actual .txt files
│   ├── Sound/                       # Audio files
│   ├── Images/                      # Graphics
│   └── GameState/                   # Save files
│
├── Tasks/                           # Task management
│   ├── Tasks.md                     # Current tasks
│   ├── Completed_Tasks.md           # Archive
│   └── Ideas.md                     # Future features
│
├── Documentation/                   # Project docs
│   ├── Development_Log.md
│   ├── Chat_History/                # Imported chat logs
│   ├── References/                  # GameState, GameVision
│   └── Asset_Map.md                 # Replaces 07) Folder Structure
│
└── Archive/                         # Old versions
    ├── asteroids.txt                # Last working (Feb 25)
    ├── Modular_Attempts/            # 000 TEMP versions
    └── Section_Masters/             # Original structure
```

### **Option B: Hybrid (Keep Some Modules)**

```
Projects/Games/DSNNW/
│
├── _Hub.md
├── README.md
│
├── 01_Framework/                    # Keep as overview
├── 02_Narrative/                    # Essential
├── 03_Content/                      # Merge Text Elements + Assets
├── 04_Gameplay/                     # Merge Gameplay + minor features
├── 05_Engine/                       # Code
├── 06_UFO_Framework/                # Essential (was 09)
├── 07_Economy/                      # Merge Mining + Trading
├── 08_Documentation/                # Meta
└── 09_Tasks/                        # Task management
```

### **Option C: Minimal (Simplest)**

```
Projects/Games/DSNNW/
│
├── _Hub.md
├── README.md
├── Design/                          # All design docs
├── Narrative/                       # All story content
├── Code/                            # All Python
├── Assets/                          # All game files
├── Tasks/                           # Task tracking
└── Documentation/                   # Meta
```

---

## 💡 Recommendations

### **Structure:**
**Use Option A (Industry Standard)**

**Why:**
1. ✅ Follows game dev best practices
2. ✅ Clear separation: Design / Narrative / Code / Assets
3. ✅ Scalable (easy to add more)
4. ✅ AI-friendly (clear hierarchy)
5. ✅ Familiar to other developers
6. ✅ Obsidian-friendly (folders = organization)

### **Modules to Merge:**

**Merge These:**
- 01) Framework → Part of Code/docs/Architecture.md
- 04) Gameplay + 10) Safe Spaces + 11) Drops + 12) Random Visitors → Design/Gameplay_Mechanics.md
- 05) Game Engine + 06) Player Data + 08) Runtime Systems → Code/
- 07) Folder Structure → Documentation/Asset_Map.md
- 14) Mining + 15) Trading → Design/Economy_Design.md
- 16) Project Teamwork → CONTRIBUTING.md (root)

**Keep Separate:**
- 02) Narrative → Narrative/ folder
- 03) Text Elements → Narrative/ subfolders
- 09) UFO Framework → Design/UFO_Design.md

### **Code Strategy:**

**Start with:** `asteroids.txt` (Feb 25 - last working)
- Single file, 1,260 lines
- Known to work
- Can be split properly later

**Then:** Extract working parts from modular versions
- Compare asteroids.txt with LATEST NOT GOOD
- Identify what broke
- Fix modular version
- Test incrementally

**Don't:** Start with broken modular version
- Will waste time debugging
- Unknown what works
- Better to refactor working code

---

## 🎯 Implementation Plan

### **Phase 1: Set Up Structure (Next Session)**
1. Create folder structure (Option A)
2. Create hub files for each major section
3. Set up Bases for tasks/files
4. Create Canvas module map

### **Phase 2: Import Working Code**
1. Copy asteroids.txt to Code/Archive/
2. Create new main.py from asteroids.txt
3. Split into logical modules (one at a time)
4. Test after each split
5. Document what works

### **Phase 3: Import Content**
1. Section_Masters → Design/ docs
2. Narrative content → Narrative/
3. Asset references → Assets/
4. Tasks → Tasks/

### **Phase 4: Enhance**
1. Add missing content
2. Fix broken features
3. Implement new features
4. Test thoroughly

---

## 📋 Questions for Len

### **1. Code Strategy:**
- Start with asteroids.txt (working) and refactor?
- Or try to fix LATEST NOT GOOD modular version?
- **Recommendation:** Start with working code

### **2. Structure Preference:**
- Option A (Industry Standard) - Recommended
- Option B (Hybrid)
- Option C (Minimal)
- **Recommendation:** Option A

### **3. Module Organization:**
- Merge minor features (Safe Spaces, Drops, etc.)?
- Keep all 16 modules separate?
- **Recommendation:** Merge to ~8 major areas

### **4. Asset Location:**
- Keep Assets/ in DSNNW folder (reference)?
- Or symlink to actual game folder?
- **Recommendation:** Reference in Obsidian, actual files stay in game folder

---

## 🎮 Futures Present Past - Quick Assessment

**Location:** `/Users/len/Apex/Projects/Video_Games/Futures_Present_Past/`

**Status:** Early planning stages

**Recommendation:**
1. Use DSNNW structure as template (Option A)
2. Start clean from ground up
3. Apply lessons learned from DSNNW
4. Simpler initial structure (can expand later)

**Suggested Structure:**
```
Projects/Games/FuturesPresentPast/
├── _Hub.md
├── README.md
├── Design/
│   └── Game_Design_Document.md
├── Narrative/
│   └── Story_Outline.md
├── Code/
│   └── (when ready)
├── Tasks/
│   └── Tasks.md
└── Documentation/
    └── Planning/
```

---

## 🎯 Next Steps

**Immediate:**
1. Discuss structure preference (A, B, or C)
2. Discuss code strategy (asteroids.txt vs. modular)
3. Read remaining Section_Masters files
4. Analyze Futures Present Past Dropbox files

**Then:**
1. Create chosen structure in Apex_Next
2. Import asteroids.txt
3. Begin refactoring
4. Test and iterate

---

**Status:** Analysis complete, awaiting your input on structure and code strategy!
