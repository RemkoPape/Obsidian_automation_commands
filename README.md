# Life Vault — Knowledge Management System

**Owner:** [redacted]  
**Last Updated:** May 24, 2026  
**Primary Tools:** Obsidian, Zotero, Excalidraw, OneNote, Google Calendar, Taskforge (android app), Obsidian webclipper,  
**Methodology:** Zettelkasten + MOC (Map of Content) + Atomic Notes  
**Devices:** [[Current laptop specs|Lenovo IdeaPad Slim 5 16IRL8]] (primary) · [[Samsung Galaxy Tab S9]] (visual notes) · [[Google Pixel 7]] (mobile capture) · [[MX Keys S]]
**Sync:** Syncthing (cross-device vault synchronization)

---

## Vault Structure

```
Life/
│
├── 0. Map of Content/                    # Central navigation hub
│   └── Home.md                           # Main dashboard & entry point
│
├── 1. Areas Interest MOC/                # Subject & research interest hubs
│   ├── 1. Areas Interest MOC.md          # Overview note
│   ├── Global Landform Catalogue.md
│   ├── Maps around the world.md
│   ├── Master in Geoscience for Environmental Geosciences...md
│   ├── MOC - Personal Research.md
│   ├── MOC - Work.md
│   ├── Study life.md
│   └── Smaller MOC/                      # 200+ topical sub-MOCs, including:
│       ├── Glacial landforms / processes  # Glaciology & cryosphere
│       ├── Climate change / AR6 / ESMs   # Climate science
│       ├── Soil, Erosion, Geohazards     # Earth surface processes
│       ├── Statistics / Mathematics      # Quantitative methods
│       ├── GIS / Remote sensing          # Spatial data & tools
│       ├── Investment / Indices          # Personal finance
│       ├── Dutch politics / Geopolitics  # Political science
│       ├── Master options & admissions   # Study planning
│       └── [And many more thematic hubs]
│
├── 2.ProjectNotes/                       # Active project documentation
│   ├── 2.ProjectNotes.md                 # Overview note
│   ├── Main Project Notes/               # Long-running projects:
│   │   ├── GEO5960 - Master thesis.md    # Active MSc thesis project
│   │   ├── Drone start-up.md             # Drone geoscience venture
│   │   ├── Dream Home.md
│   │   ├── insulating Mom's garden shed.md
│   │   ├── woodshed Mechtild.md
│   │   └── Navigating Geopolitical Landscapes.md
│   ├── MeetingNotes/                     # Calendar event-linked meeting notes
│   │   ├── Calender event - *.md         # Named by event/meeting topic
│   │   └── ProjectMeetings.md
│   ├── Deliverables notes/               # Deadline-linked output tracking
│   ├── Peerdraft/                        # Collaborative drafts
│   ├── Tasks/                            # Project-level task lists captured with 
|   |                                       quickadd or on phone/tablet Taskforge.
│   └── Thematic notes/                   # Topic deep-dives per project
│
├── 3. Permanent notes/                   # Long-term atomic knowledge base
│   ├── 3. Permanent notes.md             # Overview note
│   ├── Zettelkasten/                     # 800+ atomic notes, including:
│   │   ├── Glaciology & cryosphere       # (Glaciers, permafrost, sea ice, ice sheets)
│   │   ├── Climate science               # (CO2, radiative forcing, CMIP6, tipping points)
│   │   ├── Soil science & land degradation
│   │   ├── Geohazards                    # (Landslides, earthquakes, floods)
│   │   ├── Statistics & mathematics      # (Distributions, tests, functions, calculus)
│   │   ├── GIS & remote sensing          #
│   │   ├── Ecology & biogeochemistry     #
│   │   ├── Investing & finance           #
│   │   ├── Dutch politics & geopolitics  #
│   │   ├── Personal productivity & PKM   #
│   │   └── Personal & miscellaneous      #
│   ├── Application or Tools/             # Handy tools & important info about them 
│   ├── Art/                              # Art
│   ├── Class assignments/                # Class assignment like reports, GIS work etc
│   ├── Companies/                        # Companies and Organizations
│   ├── Courses/                          # Courses during my master and bachelor
│   ├── Events/                           # historical events in history
│   ├── Games/                            # games
│   ├── Hikes/                            # Hikes that ive done or planning
│   ├── Important locations/              # Locations around the world Georeferenced
│   ├── Important people/                 # Family, friends, authors, etc
│   ├── Quotes/                           # quotes that are nice
│   ├── Species of Interest/              # Animals and plants that are intersting
│   ├── Vacation planning/                # Vacations
│   └── Work/                             # work notes and assignments
│
├── 4. Individual Source/                 # Source material & references
│   ├── 4. Individual Source.md           # Overview note
│   ├── Zotero/                           # Scientific literature notes
│   │   ├── Zot_author_Title_year.md      # Naming convention: one note per paper
│   │   ├── Zot_author_Title_year/        # Subfolder for detailed annotations
│   │   └── PDFs/                         # Stored PDF copies
│   ├── Lectures/                         # Course & lecture notes
│   ├── Books read/                       # Book summaries & highlights
│   ├── FIeldwork/                        # Field campaign notes
│   ├── Podcasts/                         # Podcast notes
│   ├── Web quick clips/                  # Fast web captures with Obsidian webclipper
│   ├── Quick capture phone/              # Mobile quick-capture inbox, using zettelnotes
│   ├── Movie reviews/                    #
│   ├── Recipes/                          #
|   ├── RSS feed/                         # Feed of articles, videos, and podcasts  
|   |                                       that I follow (e.g. Eon, Nature, BBC) 
│   ├── RandomSource/                     # Source that does not fit in categories     
│
├── 5. Calendar/                          # Time-based organization [PRIVATE]
│   ├── Google weekly overview.md
│   ├── Daily/                            # Daily notes (Periodic Notes plugin)
│   ├── Weekly/                           # Weekly reviews
│   ├── Monthly/                          # Monthly summaries
│   ├── Yearly/                           # Year-in-review notes
│   └── Google Calendar Notes/            # Synced calendar event notes
│
├── 6. Excali/                            # Excalidraw visual documents
│   ├── Field trip notes (visual)         # GEO4140, GEO4410 field trips
│   ├── Conference presentations          # Geohazards day 2025 etc.
│   ├── Lab exercises                     # Sea ice, cruise reports
│   ├── Mind maps                         # Human body, conceptual maps
│   └── ExcaliBrain Snapshot - Home       # Vault graph / brain snapshot
│
├── General Overview of Vault/            # Meta-documentation of the vault system
├── OneNote/                              # Imported or mirrored OneNote content
├── Random dump folder/                   # Unsorted quick-capture area
├── Settings/                             # Obsidian config & scripts [PRIVATE]
├── Storage/                              # Archive & long-term storage
├── Unsorted/                             # Notes pending processing/filing
│
├── toolkit/                              # Automation tools & templates
│   ├── AI COMMANDS - Quick Reference.md  # Fast reference for AI commands
│   ├── automation-log.md                 # Log of all AI/automated changes
│   └── templates/                        # Note templates (Templater)
│
└── .ai-commands/                         # AI command system
    ├── README.md                         # This file
    ├── vault-context.md                  # Full vault rules & conventions
    ├── commands/                         # Slash-command recipes
    ├── skills/                           # Multi-step workflows (future)
    └── agents/                           # Specialist agents (future)
```

---

## Key Systems & Workflows

### 1. **Zettelkasten (Atomic Knowledge Base)**
- Located in: `3. Permanent notes/Zettelkasten/`
- One concept per note (ideally 50–80 lines)
- Status indicators: 🟥 stub | 🟧 seedling | 🟨 fern | 🟩 completed
- Extensively cross-linked with wikilinks
- Tags for organization (e.g., `#ZettleNotes🗄️`, `#PermanentNotes📝`)

### 2. **MOC System (Maps of Content)**
- Located in: `1. Areas Interest MOC/` and scattered throughout
- High-level navigation hubs for related topics
- Links to atomic notes and other MOCs
- Used for research areas, work projects, study tracks

### 3. **Project Tracking**
- Active project work: `2.ProjectNotes/`
- Meeting notes, deliverables, task lists, thematic explorations
- Integrated with work and research MOCs
- Tasks are tracked with Status and managed through TaskForge and 

### 4. **Source Management**
- **Zotero:** Primary bibliography manager (`4. Individual Source/Zotero/`)
- **Lectures:** Course materials and lecture notes (`4. Individual Source/Lectures/`)


### 5. **Visual Documentation**
- Excalidraw (.`excalidraw.md` files): Field notes, mind maps, diagrams
- Located in: `6. Excali/`
- Used for conference presentations, lab exercises, field trips

### 6. **Time Organization**
- Located in: `5. Calendar/` [Privacy Protected]
- Daily, weekly, monthly, yearly views
- Google Calendar integration
- Structure may be referenced, but content is private

### 7. **Automation & AI Integration**
- **AI Command System:** Reusable recipes in `.ai-commands/`
- **Automation Log:** Track all edits in `toolkit/automation-log.md`

### 8. **Supplementary Tools**
- **OneNote (Samsung Galaxy Tab S9):** Hand-drawn visual notes and sketches using the S Pen; synced into vault via the `OneNote/` folder
- **Excalidraw:** Embedded vector drawing and diagramming within Obsidian
- **Google Calendar:** Time management & scheduling
- **Taskforge**: An android app, that is coupled to obsidian being able to capture and manage tasks and calendar items.
- **Obsidian web clipper**: while browsing google chrome and finding a relevant article, video, or anything else. Web clipper allows for quick clipping of the information either highlighted or full page along with all information. This is within certain templates, see `Storage/Templates/Webclipper templates` for Default, Youtube, Tool & application, Data source, Data portal, Wikipedia, and Google maps templates. 

### 9. **Device Ecosystem & Sync**
- **Windows PC** — Primary vault editing environment (VS Code + Obsidian)
- **Samsung Galaxy Tab S9** — Visual/handwritten notes via OneNote and S Pen; Obsidian mobile for quick review. In addition using taskforge, an easy way to manage and make task notes.
- **Android Phone** — Mobile quick-capture via Obsidian mobile (`Quick capture phone/`) and especially zettelnotes for quick notes on the go. In addition using taskforge, an easy way to manage and make task notes.
- **Syncthing** — Peer-to-peer file sync across all devices; keeps the vault in sync without a cloud intermediary

---

## Obsidian Plugins

### Community Plugins (41 total)
1. **Dataview** — Query and display vault data programmatically don't use it that much anymore, as it is replaced with base core plugin
2. **Templater** — Advanced template automation with JavaScript
4. **Obsidian Tasks** — Task tracking and management within notes
5. **Style Settings** — Customizable theme and plugin styling
6. **QuickAdd** — Rapid note capture and templated creation
7. **Periodic Notes** — Enhanced daily/weekly/monthly note handling
8. **URL into Selection** — Convert selected URLs into proper links
9. **Natural Language Dates** — Parse text dates like "tomorrow" or "next week"
10. **Meta Bind Plugin** — Create interactive inputs and buttons in notes
11. **Commander** — Customizable command palette and hotkeys
12. **Folder Notes** — Folder-level note functionality
13. **Global Hotkeys** — System-wide keyboard shortcuts
14. **Homepage** — Custom dashboard on vault startup
15. **Journals** — Dedicated journal management
16. **LaTeX Suite** — Math and equation rendering/editing
17. **Map View** — Geographic location visualization, ideal for visualization of fieldwork notes
18. **Pretty Properties** — Enhanced frontmatter/property display
19. **Always Color Text** — Syntax highlighting for colored text
20. **Table Editor** — WYSIWYG table editing
21. **Advanced URI** — External links with vault control
22. **Dynamic Outline** — Live outline with search
23. **Emoji Toolbar** — Quick emoji insertion
24. **Excalidraw Plugin** — Native vector drawing integration
25. **MonoNote** — Single-note focus mode
26. **Multi-Properties** — Enhanced property management
27. **Media Notes** — Embed and annotate media files
28. **Pixel Perfect Image** — Fine-grained image placement
29. **Quick Tagger** — Rapid tag management
30. **Recent Files** — Quick access to recently modified notes
31. **Recipe View** — Recipe card formatting and viewing
32. **Spaced Repetition** — Flashcard review system
33. **Tag Wrangler** — Tag hierarchy and bulk management
34. **Task Notes** — Task-focused note templates
35. **Book Search Plugin** — Search and import book metadata
36. **Checklist Reset** — Auto-reset daily checklists
37. **Icon Folder** — Custom folder icons
38. **Zotero Desktop Connector** — Integrated bibliography management
39. **Maps** — OSM and map integration
40. **@ Symbol Linking** — Alternative linking syntax
41. **Obsidian Importer** — Import from external sources
  
### Core Plugins (Enabled)
- File Explorer
- Global Search
- Quick Switcher
- Graph View
- Backlinks
- Outgoing Links
- Tag Pane
- Page Preview
- Daily Notes
- Templates
- Command Palette
- Slash Commands
- Starred Notes
- Markdown Importer
- Outline
- Word Count
- Slides
- Audio Recorder
- File Recovery
- Canvas
- Bookmarks
- Properties
- Web Viewer
- Bases

### Core Plugins (Disabled)
- Note Composer
- ZK Prefixer
- Random Note
- Editor Status
- Workspaces
- Publish
- Sync
- Footnotes

---

## Tags and Templates

Scope: template files only (`*template*.md`), and tags listed below are only frontmatter tags defined in those template files.

### Template-Defined Tags (frontmatter only)
Total unique tags: 41

| Tag 1                              | Tag 2                      | Tag 3                               |
| ---------------------------------- | -------------------------- | ----------------------------------- |
| `{{tags}} (1)`                     | `⏲️HistoricalTimeline (1)` | `Application-tools🛠️ (1)`          |
| `Art🎨 (1)`                        | `Assignment📓 (1)`         | `Companies🏭 (2)`                   |
| `ConstructionMaterial🏗️ (1)`      | `Country🏝️ (1)`           | `Course🏫 (1)`                      |
| `Elements🧪 (1)`                   | `Events🎟️ (1)`            | `excalidraw (1)`                    |
| `Fieldwork🔨 (1)`                  | `Foldernote📂 (2)`         | `Games🎮 (1)`                       |
| `GoogleEvent🎟️ (1)`               | `GoogleMeeting💼 (1)`      | `Hikes🥾 (1)`                       |
| `Lectures🏛️ (1)`                  | `Location📍 (1)`           | `Meetings💼 (1)`                    |
| `MOCS🌎 (1)`                       | `Mountain⛰️ (2)`           | `OneNote📝 (1)`                     |
| `Overviews👁️ (1)`                 | `People🙍 (1)`             | `PermanentNotes📝 (2)`              |
| `ProjectPlanning (1)`              | `RandomNotes🎲 (1)`        | `Recipes🍗 (1)`                     |
| `Setting⚙️ (1)`                    | `Sources📥/Books📚 (1)`    | `Sources📥/InternetClippings🌐 (4)` |
| `Sources📥/movies🍿 (1)`           | `Sources📥/Podcasts🎧 (1)` | `Sources📥/Random🎲 (1)`            |
| `Sources📥/ResearchArticles📜 (1)` | `Species🐂 (1)`            | `SpeciesGroup🐂 (1)`                |
| `Vacations🛫 (1)`                  | `ZettleNotes🗄️ (2)`       |                                     |

### Template Files
Total: 65

| Template 1 | Template 2 | Template 3 |
| --- | --- | --- |
| `3. Permanent notes/Zettelkasten/new concept template.md` | `Storage/__Templates/Article Template.md` | `Storage/__Templates/Cabin, Refugio, Camping etc stays Template.md` |
| `Storage/__Templates/Geomorphologic Landform.md` | `Storage/__Templates/Parameter & Variable Template.md` | `6. Excali/Random Source Template 2024-09-17 17.19.58.excalidraw.md` |
| `Random dump folder/Directory Template.md` | `Storage/__Templates/__Templates.md` | `Storage/__Templates/Application or tools Template.md` |
| `Storage/__Templates/Art Template.md` | `Storage/__Templates/Building material Template.md` | `Storage/__Templates/Chemical element template.md` |
| `Storage/__Templates/Companies Template.md` | `Storage/__Templates/Country template.md` | `Storage/__Templates/Course Template.md` |
| `Storage/__Templates/Fieldworks template.md` | `Storage/__Templates/Games Template.md` | `Storage/__Templates/Hiking template.md` |
| `Storage/__Templates/Historical Event Template.md` | `Storage/__Templates/IcsMeetingNote Template.md` | `Storage/__Templates/Lecture note Template.md` |
| `Storage/__Templates/Location Template.md` | `Storage/__Templates/Meeting general note template.md` | `Storage/__Templates/Meeting note Template.md` |
| `Storage/__Templates/MOC Template.md` | `Storage/__Templates/Monthly Template.md` | `Storage/__Templates/Mountain Grouping template.md` |
| `Storage/__Templates/Mountain Template.md` | `Storage/__Templates/New Template.md` | `Storage/__Templates/No Template.md` |
| `Storage/__Templates/Obsidian Folder Template.md` | `Storage/__Templates/Overview note Template.md` | `Storage/__Templates/Periods of History template.md` |
| `Storage/__Templates/Person Template.md` | `Storage/__Templates/Political party template.md` | `Storage/__Templates/Project Note Template.md` |
| `Storage/__Templates/Project Template.md` | `Storage/__Templates/Quote Template.md` | `Storage/__Templates/Random note template.md` |
| `Storage/__Templates/Recipe Template.md` | `Storage/__Templates/Settings Template.md` | `Storage/__Templates/Simple Assignment template.md` |
| `Storage/__Templates/Sources/Book review Template.md` | `Storage/__Templates/Sources/Movie Template.md` | `Storage/__Templates/Sources/OneNote Template.md` |
| `Storage/__Templates/Sources/Podcasts Template.md` | `Storage/__Templates/Sources/Random Source Template.md` | `Storage/__Templates/Sources/ZoteroNote Template.md` |
| `Storage/__Templates/Species group template.md` | `Storage/__Templates/Species Template.md` | `Storage/__Templates/Task Template.md` |
| `Storage/__Templates/TasksNotes template.md` | `Storage/__Templates/Template simple company.md` | `Storage/__Templates/Thematic Notes Project Template.md` |
| `Storage/__Templates/Vacation Template.md` | `Storage/__Templates/Yearly Template.md` | `Storage/__Templates/Zettle Template.md` |
| `Unsorted/Bug Template.md` | `Unsorted/Story template.md` |  |

---

## Core Principles & Rules

### Atomic Note Standards
- **Scope:** One idea per note
- **Length:** 50–80 lines (ideal); max 100 lines
- **Scannability:** Readable in one viewport
- **Linking:** Wikilinks preferred over duplication

### Citing & Sourcing
- New factual claims → cite [[Zotero]], [[Lectures]], or specific sources
- Use `vault-context.md` for enrichment & condensing workflows
- Update note status after significant additions

### Status Tagging
Use only colored circle indicators (never text labels):
```yaml
Status: 🟨  # current status
```

### Privacy & Safety
- Do not expose: Calendar contents, Settings, API keys, passwords
- Never analyze personal ID info or sensitive data
- File names/structure may be referenced, but content is off-limits

### Logging
- All meaningful changes → `toolkit/automation-log.md`
- Include: date, note title, type of change, reason
- Essential for tracking automation and maintaining audit trail


### Research Knowledge Workflow

Scientific literature is treated as a dynamic knowledge source rather than a static archive. Papers move through a structured workflow designed to transform information into reusable, interconnected understanding.

Paper → Zotero → Annotation → Literature Note → Permanent Notes → MOCs → Synthesis → Writing

#### Workflow Stages
- Capture: Papers, lectures, web articles, and field notes are collected through Zotero, web clipper, and quick-capture systems.
	- Annotation: Literature is annotated by category such as background, methods, results, discussion, and key concepts. Annotation comments frequently contain direct wikilinks to related permanent notes.
- Processing: [[Literature note]] summarize and structure the source material while extracting important concepts, mechanisms, and relationships.
- Knowledge Extraction: Reusable ideas are transformed into [[Permanent notes|Evergreen atomic note]] notes within the [[Zettelkasten]] system.
- Synthesis: Multiple papers are connected through thematic [[MOCK|moc]], synthesis notes, and project notes to identify broader patterns, contradictions, and research directions.
- Output: Knowledge is applied in thesis work, scientific reviews, reports, presentations, fieldwork preparation, and long-term research projects.
The system emphasizes semantic linking, concept reuse, and gradual knowledge accumulation across disciplines rather than isolated note storage.

---

## AI Command System

Located in `.ai-commands/` for AI-agnostic automation.

### Available Commands
- **`/enrich-note`** — Add context and wikilinks to Zettelkasten notes
- **`/condense-note`** — Restructure and remove redundancy
- **`/find-related`** — Locate connected notes via semantic search
- **`/link-existing`** — Create wikilinks instead of duplicating
- **`/cite-sources`** — Ensure proper source attribution
- **`/update-status`** — Maintain note status indicators
- **`/materialize-stale-links`** — Fix or identify broken links

### Getting Started with AI Commands
1. See [`vault-context.md`](.ai-commands/vault-context.md) for detailed rules
2. Open a command file from `.ai-commands/commands/`
3. Provide your note title and specific challenge
4. Commands will follow vault conventions and log results


---

## Copilot Instructions

This repository uses:

- `.github/copilot-instructions.md`

This file defines startup instructions for Copilot in this workspace, including reading:

- `.ai-commands/README.md`
- `.ai-commands/vault-context.md`

to apply vault rules consistently at the start of each session.


---

## Key Contact & Reference Points
- **Personal MOCs:** `1. Areas Interest MOC/`
- **Zettelkasten:** `3. Permanent notes/Zettelkasten/`
- **Zotero Library:** `4. Individual Source/Zotero/`
- **Automation Log:** `toolkit/automation-log.md`
- **Vault Rules:** `.ai-commands/vault-context.md`

