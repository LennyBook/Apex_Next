# DSNNW - Technical Structure & Implementation

**Created:** 2025-10-04 09:09  
**Purpose:** Complete technical architecture, file structure, and implementation details  
**Source:** Hub files, Section_Masters, chat logs

---

## 🗂️ Project Module Structure (16 Modules)

### **00) Project Hub**
Central hub merging Project Overview, Project TOC, and Project Tasks

### **01) Framework & Anatomy**
Structural glue linking engine, player data, runtime systems

### **02) Narrative Hub**
Core story arcs and sub-stories (4 major arcs)

### **03) Text Elements**
Scrolls, poems, flavor text, narrative content

### **04) Gameplay**
Primary player actions and core mechanics

### **05) Game Engine**
Python files driving the game (12 core files)

### **06) Player Data**
State tracking for alignment and progress (JSON saves)

### **07) Folder Structure**
Sitemap of assets and tools

### **08) Runtime Systems**
Background ticker and audio systems

### **09) UFO Framework**
UFO types and spawn logic (46 UFOs)

### **10) Safe Spaces**
Retreat zones with penalties

### **11) Drops**
Random rewards from UFO kills

### **12) Random Visitors**
Unpredictable flavor entities

### **13) Power-ups**
Temporary boosts from drops

### **14) Mining**
Resource gathering for funds

### **15) Trading & Shopping**
Economic actions with mined resources

### **16) Project Teamwork**
Devs and beta testers

---

## 💻 Python Engine Files (12 Core)

### **1. main.py**
- **Purpose:** Game entry point, execution
- **Path:** Assets/Engine/
- **Key Functions:**
  - Initialize game
  - Handle player name input
  - Fake login (password always "incorrect")
  - Launch game loop
  - nameGen.sh via Popen

### **2. game_logic.py**
- **Purpose:** Core gameplay loop, main mechanics
- **Path:** Assets/Engine/
- **Key Functions:**
  - Game loop
  - UFO spawning
  - Collision detection
  - SMS system (4 initial files)
  - Easter eggs (5/10 hooked: #1, #2, #5, #8, #9)
  - Poems (6/28 implemented)
  - Dev/God Mode (WIP - preferred location)
  - Mothership encounters
  - Safe spaces (half-done)

### **3. ufo_logic.py**
- **Purpose:** UFO behavior and AI
- **Path:** Assets/Engine/
- **Key Functions:**
  - 15 UFO types (partial logic)
  - Spawn patterns
  - Movement AI
  - Attack patterns
  - Alignment tracking

### **4. game_state.py**
- **Purpose:** Player state, alignment tracking
- **Path:** Assets/Engine/
- **Key Functions:**
  - Player name parsing (first/last)
  - Name variants (formal, nickname)
  - Gibberish → "Bob" with taunt
  - Alignment tracking (Rapture, Evil, Zen, Libertarian)
  - USAID shifts (±200B per spare/kill)
  - Rank progression (E-Mat, EMF, EMW)
  - Save state to n.json
  - Prior ending flags (for Stay Behind awards)
  - Speedrun timer

### **5. assets.py**
- **Purpose:** Asset loading and management
- **Path:** Assets/Engine/
- **Key Functions:**
  - Load text files (UFOs, scrolls, poems)
  - Load audio files
  - nameGen.sh integration
  - Poems (6/28 in Assets/Text/Poems)
  - Asset validation

### **6. constants.py**
- **Purpose:** Game constants and configuration
- **Path:** Assets/Engine/
- **Key Functions:**
  - Screen dimensions
  - Colors
  - Spawn rates
  - Point values
  - USAID thresholds

### **7. endings.py**
- **Purpose:** Win state logic, game over
- **Path:** Assets/Engine/
- **Key Functions:**
  - 4 main endings (God, Lucifer, Zen, Libertarian)
  - Stay Behind variants (God's Warrior, Chaos Shepherd, Karma Weaver)
  - Mothership choices (Enter, Reject, Keep Fighting)
  - Retry taunts (retry1, retry2 escalate)
  - Outro scrolls (10s auto-scroll)
  - Award tracking

### **8. rendering.py**
- **Purpose:** General rendering utilities
- **Path:** Assets/Engine/
- **Key Functions:**
  - Sprite rendering
  - Text rendering
  - UI elements

### **9. title_rendering.py**
- **Purpose:** Title screen
- **Path:** Assets/Engine/
- **Key Functions:**
  - Intro scroll (45s, 108 words)
  - Intro.txt rendering
  - 2069 VR pivot message
  - "Strap in" tweak

### **10. gameplay_rendering.py**
- **Purpose:** Gameplay visuals, ticker
- **Path:** Assets/Engine/
- **Key Functions:**
  - Thrust animation (orange particles)
  - Spawn animation (star collapse/explosion) - half-done
  - Player name variants display
  - SMS rendering (4 initial files)
  - News ticker (CNN, VoxPop, etc.)
  - HUD (rank, score, USAID)
  - Rude name swaps (delayed, slow taunt + hitch)

### **11. game_over_rendering.py**
- **Purpose:** Game over screens
- **Path:** Assets/Engine/
- **Key Functions:**
  - Stats display
  - High scores
  - Retry/new game options
  - Outro scroll overlay
  - Speedrun leaderboard

### **12. powerups.py**
- **Purpose:** Power-up effects
- **Path:** Assets/Engine/
- **Key Functions:**
  - 13 power-up types
  - Temporary boosts
  - Drop management
  - Effect timers

---

## 📁 Asset Structure

```
Assets/
├── Engine/                      # Python game files (12 core)
│   ├── main.py
│   ├── game_logic.py
│   ├── ufo_logic.py
│   ├── game_state.py
│   ├── assets.py
│   ├── constants.py
│   ├── endings.py
│   ├── rendering.py
│   ├── title_rendering.py
│   ├── gameplay_rendering.py
│   ├── game_over_rendering.py
│   └── powerups.py
│
├── Sound/                       # Audio files
│   ├── Player/
│   │   ├── destroyed.wav
│   │   ├── hit.wav
│   │   ├── shoot.wav
│   │   └── missile.wav
│   ├── Special/
│   │   ├── PlayerName/         # nameGen.sh output
│   │   ├── Safespace/          # Safe space taunts
│   │   └── Phone_is_Linging.wav
│   ├── Story/                   # Full story audio
│   │   ├── Pirate_Voyage.wav
│   │   ├── AI_Ascendance.wav
│   │   └── Pilgrim_Journey.wav
│   ├── Taunts/
│   │   └── Negative.wav        # Rare, once/playthrough
│   └── Motherships/
│       ├── God_spawn.wav
│       ├── Lucifer_spawn.wav
│       └── Zen_spawn.wav
│
├── Text/                        # Text content
│   ├── UFOs/                   # UFO data files (.txt, 46 total)
│   │   ├── angel.txt
│   │   ├── demon.txt
│   │   ├── dei.txt
│   │   ├── ngo.txt
│   │   └── [42 more]
│   ├── Scrolls/                # E-Scrolls (60 total)
│   │   ├── Lore/              # Pirate's Voyage (15)
│   │   ├── Echoes/            # AI Ascendance (15)
│   │   ├── Fate/              # Pilgrim's Journey (15)
│   │   └── Resistance/        # Freedom Fighters (15)
│   ├── Poems/                  # Dev insights (28-29)
│   ├── SMS/                    # SMS messages (25+)
│   │   ├── sms1.txt           # Friend
│   │   ├── sms2.txt           # Family
│   │   ├── sms3.txt           # Work
│   │   ├── sms4.txt           # Spam
│   │   └── [21+ more]
│   ├── Story/
│   │   ├── Intro.txt          # Opening scroll
│   │   ├── Len's_Narrative_Rants.txt
│   │   ├── Narrative_Summary.txt
│   │   └── Grok's_Gameplay_Flow.txt
│   ├── Speeches/               # Mothership dialogue
│   │   ├── speech.txt
│   │   ├── Reply1.txt
│   │   ├── Reply2.txt
│   │   └── Reply3.txt
│   ├── Choices/                # Mothership choices
│   │   ├── enter.txt
│   │   ├── keepfighting.txt
│   │   └── reject.txt
│   ├── Outro/                  # Ending scrolls
│   │   ├── God_Outro.txt
│   │   ├── Lucifer_Outro.txt
│   │   ├── Zen_Outro.txt
│   │   └── Liberty_Outro.txt
│   └── Insights/
│       └── Dev_Insights_Prose.txt
│
├── GameState/                   # Save files
│   ├── n.json                  # Player state (alignment, rank, credits)
│   ├── high_scores.txt
│   └── last_player.txt
│
└── Developer/
    └── Tools/                   # Dev utilities
        ├── Chats/              # Chat logs, tasks
        ├── patcher.py
        ├── chunker.py
        └── scan_assets.py
```

---

## 🛠️ Tools & Scripts

### **nameGen.sh**
- **Path:** Assets/Tools/PlayerNameGen/
- **Purpose:** Generates audio from player names
- **Usage:** Called via Popen in main.py, assets.py
- **Output:** Sound/Special/PlayerName/[name].wav

### **patcher.py**
- **Path:** Assets/Developer/Tools/
- **Purpose:** Applies patches to files
- **Usage:** Runtime patching, bug fixes

### **chunker.py**
- **Path:** Assets/Developer/Tools/
- **Purpose:** Splits files for processing
- **Usage:** Chat log management

### **scan_assets.py**
- **Path:** Assets/Developer/Tools/
- **Purpose:** Scans and validates assets
- **Usage:** Generates Deep_Sea_NN_Wars_Assets.txt

### **Multi_Tool.py**
- **Path:** Apex/Tools/Scripts/
- **Purpose:** Automation utility (OLD APEX)
- **Functions:**
  - Tag syncing
  - Task sorting
  - Header patching
  - File merging
- **Note:** NOT needed in Apex Next (Obsidian handles this)

---

## 📊 Data Files

### **n.json (Player State)**
```json
{
  "player_name": "Leonard Gillespie",
  "first_name": "Leonard",
  "last_name": "Gillespie",
  "nickname": "Len",
  "rank": "EMF Radiator",
  "points": 1250,
  "hull": 3,
  "alignment": {
    "good": 45,
    "evil": 20,
    "zen": 25,
    "libertarian": 10
  },
  "usaid": 28000000000000,
  "credits": 750,
  "scrolls_collected": {
    "lore": 3,
    "echoes": 1,
    "fate": 2,
    "resistance": 1
  },
  "prior_endings": ["God's Warrior"],
  "speedrun_times": {
    "good": "14:32",
    "evil": null,
    "zen": null,
    "libertarian": null
  }
}
```

### **high_scores.txt**
- Top 10 scores
- Player names
- Alignment achieved

### **last_player.txt**
- Last player name
- Quick resume

---

## 🔧 Implementation Status

### **✅ Implemented:**
- Core mechanics (30-min playtime, 2 retries)
- WASD/Arrows, Space, M, H, C, U controls
- 15 UFO types (partial logic)
- Motherships: Holy Trinity with choices
- Audio: 2-3 channels, player sounds, nameGen.sh
- Animations: Thrust (orange particles), Spawn (half-done)
- Player names: First/last parsed, variants, gibberish → "Bob"
- SMS: 4 initial files
- Easter eggs: 5/10 hooked
- Poems: 6/28 implemented
- Intro: 2069 VR pivot, "strap in" tweak

### **🔨 Half-Done:**
- Alignment tracking (Rapture, Evil, Zen, Libertarian)
- USAID shifts (±200B)
- Mothership choices (God implemented, Lucifer/Zen pending)
- Retry taunts (escalate)
- Player name variants (rude swaps delayed, slow taunt)
- Spawn animations
- Safe spaces (invulnerability)

### **📋 Pending:**
- Timeline pivot (2069 VR headset context)
- Dev/God Mode (runtime testing spawn list)
- Player name UI ("Fullname First Lastname—choose wisely")
- Online scraping for nicknames
- Rude name handling (D.H., slow taunt)
- Fake login (email, password, SSN joke)
- HUD variants (Sir Leonard, Major Gillespie)
- SMS expansion (25+ messages, time-based)
- E-Scrolls (60 total: 15 each type)
- Scroll sharing mechanics (C key)
- Mothership puff (5+ scrolls → grow)
- Mining minigame
- Trader system
- NORA (cloud entity)
- Game over outros (10s auto-scroll)
- Trigger Sensitive Mode
- Battleships (DEI, Pharma, VoxPop)
- Freedom fighters
- Hare Krishna UFO
- Stay Behind endings
- Speedrun tracking
- EMX Overlord rank

---

## 🎯 Proposed Apex Next Structure

```
Projects/Games/DSNNW/
│
├── _Hub.md                      # Central navigation (converted from hub files)
├── README.md                    # Project overview (for newcomers)
├── _Modules_Map.canvas          # Visual module connections
│
├── 01_Framework/
│   ├── _Framework_Hub.md
│   ├── Architecture.md
│   └── Technical_Spec.md
│
├── 02_Narrative/
│   ├── _Narrative_Hub.md
│   ├── Arc_1_Good/
│   │   ├── _Arc_Hub.md
│   │   ├── Story_1.md
│   │   └── [more stories]
│   ├── Arc_2_Evil/
│   ├── Arc_3_Zen/
│   └── Arc_4_Libertarian/
│
├── 03_Text_Elements/
│   ├── Scrolls/
│   │   ├── Lore_Pirate_Voyage/     # 15 scrolls
│   │   ├── Echoes_AI_Ascendance/   # 15 scrolls
│   │   ├── Fate_Pilgrim_Journey/   # 15 scrolls
│   │   └── Resistance_Rising/      # 15 scrolls
│   ├── Poems/                       # 28-29 poems
│   ├── SMS/                         # 25+ messages
│   ├── Ticker/                      # News headlines
│   └── Dialogue/                    # Mothership speeches
│
├── 04_Gameplay/
│   ├── Core_Mechanics.md
│   ├── Controls.md
│   ├── Player_Progression.md
│   └── Combat_System.md
│
├── 05_Game_Engine/
│   ├── _Engine_Hub.md
│   ├── Code/                        # Python files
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
│   └── Documentation/
│       ├── Code_Overview.md
│       └── API_Reference.md
│
├── 06_Player_Data/
│   ├── State_System.md
│   ├── Save_Format.md
│   └── Alignment_Tracking.md
│
├── 07_Folder_Structure/
│   └── Asset_Map.md
│
├── 08_Runtime_Systems/
│   ├── Ticker_System.md
│   ├── Audio_System.md
│   └── SMS_System.md
│
├── 09_UFO_Framework/
│   ├── _UFO_Hub.md
│   ├── UFO_Types.md             # All 46 UFOs
│   ├── Battleships.md           # DEI, Pharma, VoxPop
│   └── Spawn_Logic.md
│
├── 10_Safe_Spaces/
│   └── Safe_Space_Mechanics.md
│
├── 11_Drops/
│   └── Drop_System.md
│
├── 12_Random_Visitors/
│   └── Visitor_Types.md
│
├── 13_Power_Ups/
│   └── Power_Up_List.md
│
├── 14_Mining/
│   └── Mining_Mechanics.md
│
├── 15_Trading_Shopping/
│   └── Economy_System.md
│
├── 16_Project_Teamwork/
│   ├── Contributors.md
│   └── Beta_Testers.md
│
├── Assets/                      # Actual game assets (reference)
│   ├── Engine/                 # Symlink to code files
│   ├── Sound/
│   ├── Text/
│   └── GameState/
│
├── Design/
│   ├── Game_Design_Document.md
│   ├── Visual_Style.md
│   ├── Audio_Design.md
│   └── UI_UX.md
│
├── Tasks/
│   ├── _Tasks.md               # Current tasks
│   ├── Completed_Tasks.md      # Archive
│   └── Ideas.md                # Future features
│
└── Documentation/
    ├── Development_Log.md
    ├── Chat_History/           # Imported chat logs
    └── References/
        ├── GameState_v2.3.md
        └── GameVision.md
```

---

## 🔗 File References (Old Apex → Apex Next)

### **Old Apex Paths:**
```
/Users/len/Apex/Projects/Video_Games/Deep_Sea_NN_Wars/
├── Assets/
├── Hub Components/
│   ├── Apex_Assets.txt
│   └── Deep_Sea_NN_Wars_Assets New Test.txt
└── Section_Masters/
```

### **Apex Next Paths:**
```
/Users/len/Apex_Next/Projects/Games/DSNNW/
├── Assets/                     # Game assets
├── 01_Framework/ through 16_Project_Teamwork/
├── _Hub.md                     # Central navigation
└── _Modules_Map.canvas         # Visual connections
```

### **Migration Strategy:**
1. Convert hub files (.txt → .md)
2. Import Section_Masters as module folders
3. Reference actual Assets/ folder (don't duplicate)
4. Create Obsidian links between files
5. Set up Bases for dynamic views

---

## 🎨 Visual Assets (Sizes & Sprites)

### **Player Ships:**
- E-Mat Cadet: 32x32px
- EMF Radiator: 48x48px (thrusters)
- EMW Magnetar: 64x64px (armor)
- EMX Overlord: 80x80px (glowing aura)

### **UFOs:**
- Standard: 24x24px to 32x32px
- Mini-Boss: 48x48px
- Oddball: Varies

### **Battleships:**
- DEI Dreadnought: 96x96px (botox-lips)
- Pharma Frigate: 96x96px (pill-shaped, needles)
- VoxPop Vanguard: 96x96px (junk rig)

### **Motherships:**
- Base: 128x128px
- Puffed (5+ scrolls): 160x160px

### **Freedom Fighters:**
- 32x48px (rusty, analogue)

### **Safe Spaces:**
- 32x32px (meme sprite, crying wojak)

### **Asteroids (Mining):**
- Huge: 80px

---

## 🎵 Audio Channels

### **2-3 Channels:**
1. **Music/Ambience** - Background
2. **SFX** - Player, UFOs, explosions
3. **Voice** - Player name, motherships, taunts

### **Frequency Guidelines:**
- **Common:** Player sounds, UFO destruction
- **Occasional:** SMS (1-2 mins), mothership spawn
- **Rare (once/playthrough):** UFO taunts, special events
- **Balance:** Variety vs. frequency

---

## 📋 Task Management (Old Apex System)

### **Old System:**
- Deep_Sea_NN_Wars_Project_Tasks.txt (~100 tasks)
- Bucketed by status: #Did, #In-Progress, #Next
- Chat-specific: Chat_Tasks_ddmmyy.txt
- Completed archive: Completed_Tasks_ddmmyy.txt
- Multi_Tool.py for sorting

### **Apex Next System:**
- Tasks.md with checkboxes
- Obsidian Tasks plugin
- Bases for filtering
- No Multi_Tool.py needed
- Git for version control

---

## 🔍 Questions & Clarifications Needed

### **From Chat Analysis:**

1. **SMS Count:** 4 implemented, 25 proposed - finalize total
2. **Scrolls:**
   - Count: 15 each type confirmed?
   - Drop rate: 5-7% standardized?
   - Sharing rewards: Specific per mothership?
3. **Pirate Arc:** Confirm lineage shift (Crowfist dynasty), tone clear?
4. **Poems:** Total 28 or 29? Where's #28 content?
5. **Intro Timing:** Lock at 45s?
6. **Libertarian End:** Credits threshold (1T) OK?
7. **Helper Ships:** Frequency (1/10 mins)? Specific targets?
8. **Stay Behind:** Satisfying? Award balanced?
9. **Ranks:** EMX Overlord compelling? More ranks needed?
10. **Battleships:** 3 enough? Freedom fighter trigger (F key vs. auto)?
11. **Hare Krishna:** Ambient chanting vibe OK?
12. **Safe Spaces:** Jibes OK? DEI crash rate (20%) fun?
13. **Trigger Sensitive:** Gay enough? Add more woke buzzwords?

---

## 🎯 Development Priorities

### **Phase 1: Core Systems**
1. Complete alignment tracking
2. Finish mothership encounters (Lucifer, Zen)
3. Implement E-Scrolls (60 total)
4. Complete SMS system (25+)

### **Phase 2: Economy & Progression**
1. Mining minigame
2. Trader system
3. Rank progression (EMX Overlord)
4. Scroll sharing mechanics

### **Phase 3: Advanced Features**
1. Battleships (3 types)
2. Freedom fighters
3. Stay Behind endings
4. Speedrun tracking

### **Phase 4: Polish**
1. Trigger Sensitive Mode
2. Easter eggs (remaining 5/10)
3. Poems (remaining 22/28)
4. Audio polish

---

**This document captures complete technical structure for development and AI context.**
