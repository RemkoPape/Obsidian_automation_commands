# Life Vault — Knowledge Management System

**Owner:** [redacted]  
**Last Updated:** March 12, 2026  
**Primary Tools:** Obsidian, Zotero, Excalidraw, OneNote, Google Calendar  
**Methodology:** Zettelkasten + MOC (Map of Content) + Atomic Notes  
**Devices:** Windows PC (primary) · Samsung Galaxy Tab S9 (visual notes) · Android Phone (mobile capture)  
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
├── 2. ProjectNotes/                      # Active project documentation
│   ├── 2. ProjectNotes.md                # Overview note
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
│   ├── Tasks/                            # Project-level task lists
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
│   │   ├── GIS & remote sensing
│   │   ├── Ecology & biogeochemistry
│   │   ├── Investing & finance
│   │   ├── Dutch politics & geopolitics
│   │   ├── Personal productivity & PKM
│   │   └── Personal & miscellaneous
│   ├── Application or Tools/
│   ├── Art/
│   ├── Class assignments/
│   ├── Companies/
│   ├── Courses/
│   ├── Events/
│   ├── Games/
│   ├── Hikes/
│   ├── Important locations/
│   ├── Important people/
│   ├── Quotes/
│   ├── Species of Interest/
│   ├── Vacation planning/
│   └── Work/
│
├── 4. Individual Source/                 # Source material & references
│   ├── 4. Individual Source.md           # Overview note
│   ├── Zotero/                           # Scientific literature notes
│   │   ├── Zot_author_Title_year.md      # Naming convention: one note per paper
│   │   ├── Zot_author_Title_year/        # Subfolder for detailed annotations
│   │   └── PDFs/                         # Stored PDF copies
│   ├── Lectures/                         # Course & lecture notes
│   ├── Books read/                       # Book summaries & highlights
│   ├── Fieldwork/                        # Field campaign notes
│   ├── Omnivore Drop/                    # Web article clippings (via Omnivore)
│   ├── Podcasts/                         # Podcast notes
│   ├── Web quick clips/                  # Fast web captures
│   ├── Quick capture phone/              # Mobile quick-capture inbox
│   ├── Movie reviews/
│   ├── Recipes/
│   ├── RandomSource/
│   └── Tasks/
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
├── Obsidian_automation/                  # Automation scripts & workflows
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
- Active project work: `2. ProjectNotes/`
- Meeting notes, deliverables, task lists, thematic explorations
- Integrated with work and research MOCs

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
- **Obsidian Automation:** Custom scripts in `Obsidian_automation/`
- **AI Command System:** Reusable recipes in `.ai-commands/`
- **Automation Log:** Track all edits in `toolkit/automation-log.md`

### 8. **Supplementary Tools**
- **OneNote (Samsung Galaxy Tab S9):** Hand-drawn visual notes and sketches using the S Pen; synced into vault via the `OneNote/` folder
- **Excalidraw:** Embedded vector drawing and diagramming within Obsidian
- **Google Calendar:** Time management & scheduling

### 9. **Device Ecosystem & Sync**
- **Windows PC** — Primary vault editing environment (VS Code + Obsidian)
- **Samsung Galaxy Tab S9** — Visual/handwritten notes via OneNote and S Pen; Obsidian mobile for quick review
- **Android Phone** — Mobile quick-capture via Obsidian mobile (`Quick capture phone/`)
- **Syncthing** — Peer-to-peer file sync across all devices; keeps the vault in sync without a cloud intermediary

---

## Obsidian Plugins

### Community Plugins (42 total)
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

| Tag 1 | Tag 2 | Tag 3 |
| --- | --- | --- |
| `{{tags}} (1)` | `â²ï¸HistoricalTimeline (1)` | `Application-toolsðŸ› ï¸ (1)` |
| `ArtðŸŽ¨ (1)` | `AssignmentðŸ““ (1)` | `CompaniesðŸ­ (2)` |
| `ConstructionMaterialðŸ—ï¸ (1)` | `CountryðŸï¸ (1)` | `CourseðŸ« (1)` |
| `ElementsðŸ§ª (1)` | `EventsðŸŽŸï¸ (1)` | `excalidraw (1)` |
| `FieldworkðŸ”¨ (1)` | `FoldernoteðŸ“‚ (2)` | `GamesðŸŽ® (1)` |
| `GoogleEventðŸŽŸï¸ (1)` | `GoogleMeetingðŸ’¼ (1)` | `HikesðŸ¥¾ (1)` |
| `LecturesðŸ›ï¸ (1)` | `LocationðŸ“ (1)` | `MeetingsðŸ’¼ (1)` |
| `MOCSðŸŒŽ (1)` | `Mountainâ›°ï¸ (2)` | `OneNoteðŸ“ (1)` |
| `OverviewsðŸ‘ï¸ (1)` | `PeopleðŸ™ (1)` | `PermanentNotesðŸ“ (2)` |
| `ProjectPlanning (1)` | `RandomNotesðŸŽ² (1)` | `RecipesðŸ— (1)` |
| `Settingâš™ï¸ (1)` | `SourcesðŸ“¥/BooksðŸ“š (1)` | `SourcesðŸ“¥/InternetClippingsðŸŒ (4)` |
| `SourcesðŸ“¥/moviesðŸ¿ (1)` | `SourcesðŸ“¥/PodcastsðŸŽ§ (1)` | `SourcesðŸ“¥/RandomðŸŽ² (1)` |
| `SourcesðŸ“¥/ResearchArticlesðŸ“œ (1)` | `SpeciesðŸ‚ (1)` | `SpeciesGroupðŸ‚ (1)` |
| `VacationsðŸ›« (1)` | `ZettleNotesðŸ—„ï¸ (2)` |  |

### Template Files
Total: 59

| Template 1 | Template 2 | Template 3 |
| --- | --- | --- |
| `3. Permanent notes/Zettelkasten/new concept template.md` | `4. Individual Source/Omnivore Drop/Archieved/Null & Alternative Hypotheses - Definitions, Templates & Examples.md` | `4. Individual Source/Omnivore Drop/Archieved/OM-Null & Alternative Hypotheses - Definitions, Templates & Examples.md` |
| `4. Individual Source/Omnivore Drop/Working on/Synced/Null & Alternative Hypotheses - Definitions, Templates & Examples.md` | `4. Individual Source/Omnivore Drop/Working on/Synced/OM-Null & Alternative Hypotheses - Definitions, Templates & Examples.md` | `6. Excali/Random Source Template 2024-09-17 17.19.58.excalidraw.md` |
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
