# Life Vault — Knowledge Management System

This vault is a long-running personal knowledge base built in Obsidian. It is organized as a connected system of atomic notes, maps of content, source material, project notes, and automation helpers so information can be captured once, linked across topics, and reused over time.

The vault is mainly used for study, research, planning, and creative work, with an emphasis on keeping notes small, well-linked, and easy to navigate. It also includes lightweight workflows for source management, task capture, and vault maintenance.

**Owner:** [redacted]  
**Last Updated:** November 22, 2026  
**Primary Tools:** Obsidian, Zotero, Excalidraw, OneNote, Google Calendar, TaskForge (Android app), Obsidian webclipper, Automate (LlamaLab, Android automation), Zettel Notes (Android app), Garmin Connect, Claude (vault skill + `.ai-commands/`)  
**Methodology:** Zettelkasten + MOC (Map of Content) + Atomic Notes  
**Devices:** [[Current laptop specs|Lenovo IdeaPad Slim 5 16IRL8]] (primary) · [[Samsung Galaxy Tab S9]] (visual notes, fieldwork) · [[Google Pixel 11]] (mobile capture, since Nov 2026, replaced [[Google Pixel 7]]) · [[Garmin Enduro 3]] (health & activity data, since Oct 2026) · [[MX Keys S]]  
**Sync:** [[Syncthing]] (cross-device vault synchronization; [[Syncthing-Fork]] on Android)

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
│   ├── Tasks/                            # Project-level task lists, captured via QuickAdd
│   │   │                                   or the TaskForge Android/tablet app
│   │   ├── Quick tasks lists.md          # Inline quick tasks land here (TaskForge)
│   │   ├── Archive/                      # Completed TaskForge TaskNotes
│   │   ├── Views/
│   │   └── Workflows/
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
│   ├── Parameter & Variables/            # Physical/scientific parameter reference notes
│   ├── Quotes/                           # quotes that are nice
│   ├── Species of Interest/              # Animals and plants that are intersting
│   ├── Vacation planning/                # Vacations
│   ├── Work/                             # work notes and assignments
│   └── Workout exercises/                # Standardized recurring workout notes
│
├── 4. Individual Source/                 # Source material & references
│   ├── 4. Individual Source.md           # Overview note
│   ├── Zotero/                           # Scientific literature notes
│   │   ├── Zot - Title.md                # Naming convention: one note per paper
│   │   └── PDFs/                         # Stored PDF copies
│   ├── Lectures/                         # Course & lecture notes → `Lec -# - Lecture title - course code.md`
│   ├── Fieldwork/                        # Field campaign notes → `Fieldwork - Title.md`
│   ├── Books read/                       # Book summaries & highlights → `Bok - Title.md`
│   ├── Podcasts/                         # Podcast notes → `Pod - Title.md`
│   ├── Web quick clips/                  # Fast web captures → `Clip - Title.md`
│   │   ├── Everything/                   # General web clips → `Clip - Title.md`
│   │   ├── Wikipedia/                    # Wikipedia captures → `Clip - Title.md`
│   │   ├── Youtube/                      # YouTube captures → `Clip - Title.md`
│   │   └── USGS Earthquakes/             # Live earthquake capture target → `Clip - Title.md`
│   ├── Quick capture phone/              # Mobile quick-capture inbox
│   │   └── bookmarks/                    # Phone-saved bookmarks → `Pho - Title.md`
│   ├── RSS feed/                         # Feed of articles, videos, and podcasts → `RSS - Title.md`
│   ├── Movie reviews/                    # → `Mov - Title.md`
│   ├── Recipes/                          #
│   ├── RandomSource/                     # Source that does not fit in categories → `Ran - Title.md`
│   ├── AI chats/                         # Captured AI conversations → `Cht - Title.md` (via /capture-chat)
│   ├── Data infrastructure/              # Data sources, datasets, tools & APIs, portals (web-clipped, see §10)
│   ├── Handwritten-notes/                # Scanned/imported handwritten source notes
│   └── Source Events/                    # Legacy event-based captures → `Eqk - Title.md`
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
├── Inbox/                                # Default location for new notes; process & file regularly
├── Private/                              # Sensitive personal documents [PRIVATE — never analyze]
├── Settings/                             # Obsidian config & scripts [PRIVATE]
├── Storage/                              # Archive & long-term storage
│   └── Documents/                        # Binary files: Avans, WUR, UiO courses, Thesis, School, Books & reports, Admin
├── copilot/                              # GitHub Copilot chat data & memory
├── AI toolkit/                           # Legacy quick-reference & template scratch space
│   ├── AI COMMANDS - Quick Reference.md
│   ├── tag-template-inventory.md
│   └── templates/
│
├── toolkit/                              # Automation tools & scripts
│   ├── automation-log.md                 # Log of all AI/automated changes (canonical)
│   └── *.ps1 / encoding-*.md             # One-off migration & repair scripts + reports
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
- Tasks are tracked with Status and managed through QuickAdd (desktop) and the TaskForge Android/tablet app (see TaskForge under Supplementary Tools)

### 4. **Source Management**

- **Zotero:** Primary bibliography manager (`4. Individual Source/Zotero/`)
- **Lectures:** Course materials and lecture notes (`4. Individual Source/Lectures/`)
- **Source labeling:** every source note gets a pre-title label identifying its origin — `Zot -` (Zotero), `Lec -` (lectures), `Fieldwork -` (field campaigns), `Clip -` (web clipper, Wikipedia, YouTube, and other web captures), `RSS -` (RSS feed captures), `Pho -` (phone bookmarks), `Bok -` (books), `Mov -` (movies), `Pod -` (pods), `Ran -` (uncategorized/random), `Eqk -` (earthquake captures), `Cht -` (AI chat captures). Lecture notes use the filename pattern `Lec -# - Lecture title - course code`, and the template/QuickAdd flow should prompt for lecture number, lecture title, and course code during creation.
- **Zotero highlight tracking:** the Zotero note template imports every highlight as a checkbox inside its callout, wrapped in `persist` blocks so ticks survive re-imports (only new highlights are added). A progress line shows "X / Y highlights processed", and a reading Base tracks papers per week (`Date.format("YYYY-[W]WW")`). Trade-off: edits to a highlight in Zotero after import must be fixed by hand in the note.
- **AI chats:** `/capture-chat` turns a Claude chat into a source note in `4. Individual Source/AI chats/` with tag `Sources📥/AICapture🤖`, key facts and sources, and confirmed to-dos.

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
- **Claude vault skill:** the same rules and commands are packaged as an `obsidian-vault` skill for Claude, so Claude chats follow the vault conventions (frontmatter, Status, privacy, tail block) without re-explaining them
- **QuickAdd user scripts** (desktop + mobile Obsidian):
    - `morning-checkin.js`, `daily-capture.js`, evening reflection: all start with a date picker (Today / Yesterday evening / Type a date / Pick from existing daily notes), so late-night entries land in the right daily note. The evening reflection writes a separate `highlights` field and copies each highlight into the note's `aliases` for search
    - `daily-digest.js`: "what happened + what's due" block under `## Capture`, built from the note's own `captures[]`, `learned_log[]`, `task_log[]`; never scans `5. Calendar/` contents
    - `capture-ai-chat.js`: files the `/capture-chat` output from the clipboard into `4. Individual Source/AI chats/` and logs it
    - `log-measurement-point.js`: fieldwork GPS logger; grabs coordinates via Map View and appends site ID, thaw depth and notes to a `## GPS Measurement Log` table in the open fieldwork note (built for Svalbard, Janssonhaugen)
    - News video note script: creates a structured video note (DD-MM-YYYY title, ISO `Date` with time) and opens the newest episode in the external browser
    - Reschedule overdue tasks: moves overdue Tasks-plugin lines (📅/⏳) and TaskNotes (`Due_date`, `Scheduled`) to today; recurring tasks use `Complete_instances`
- **Automate flows (Android phone/tablet, run without opening Obsidian):**
    - Quick capture: widget → text or voice (speech recognition) → written straight into today's daily note under `## Capture`; creates the daily note from a static template if it doesn't exist yet
    - Syncthing-Fork control: start sync after a capture, wait until complete, stop again to save battery (partly working, see flow notes)
    - Morning briefing: widget → newest episode of each news podcast → M3U playlist for VLC with per-show time caps, spoken Yr weather, then optionally saves an Obsidian note with audio players and a voice memo or reflection
    - RSS share capture: share an article from Feeder → link note with frontmatter in the vault inbox (full text still via Web Clipper)
- **Garmin Health Sync** (community plugin, desktop only): pulls Garmin Connect data (sleep, steps, stress, Body Battery, activities) into daily note frontmatter. "Machine-readable trainings" is on, so `trainings` can be queried with `FLATTEN`. Running my own fork that adds strength-set syncing. Session token lives in plugin data, treat it like a password
- **Hike notes:** Komoot-to-Obsidian Python script (Playwright) for photos and tour links; considering Garmin as the main hike log source (Physical Activity Importer) with Komoot only adding photos

### 8. **Supplementary Tools**

- **OneNote (Samsung Galaxy Tab S9):** Hand-drawn visual notes and sketches using the S Pen; synced into vault via the `OneNote/` folder
- **Excalidraw:** Embedded vector drawing and diagramming within Obsidian
- **Google Calendar:** Time management & scheduling
- **TaskForge**: A 3rd-party Android/tablet companion app (not an Obsidian plugin) coupled to the vault via sync. It writes inline quick tasks straight into `2.ProjectNotes/Tasks/Quick tasks lists.md`, and creates standalone TaskNote files in `2.ProjectNotes/Tasks/` which move to `2.ProjectNotes/Tasks/Archive/` once completed. Automation commands treat TaskForge-originated tasks and TaskNotes as preserve-as-is content (same as other frontmatter fields under "Preserve These Fields").
- **Obsidian web clipper**: while browsing google chrome and finding a relevant article, video, or anything else. Web clipper allows for quick clipping of the information either highlighted or full page along with all information. This is within certain templates, see `Storage/Templates/Webclipper templates` for Default, Youtube, Tool & application, Data source, Data portal, Wikipedia, and Google maps templates.

### 9. **Device Ecosystem & Sync**

- **Windows PC** — Primary vault editing environment (VS Code + Obsidian)
- **Samsung Galaxy Tab S9** — Visual/handwritten notes via OneNote and S Pen; Obsidian mobile for quick review. Also uses TaskForge to manage and create task notes.
- **Android Phone** ([[Google Pixel 11]]) — Mobile quick-capture via Obsidian mobile (`Quick capture phone/`) and especially Zettel Notes for quick notes and webpage bookmarks on the go. Also uses TaskForge to manage and create task notes, and Automate for headless capture and the morning briefing.
- **[[Garmin Enduro 3]]** — Health and activity data, synced to Garmin Connect and into daily notes through Garmin Health Sync on the laptop.
- **Syncthing** — Peer-to-peer file sync across all devices; keeps the vault in sync without a cloud intermediary

### 10. **Data Infrastructure (web clipping workflow)**

- Located in: `4. Individual Source/Data infrastructure/` (full workflow in its own README)
- **Core principle:** clipping is not storing content, it creates an entry point into the knowledge system. Avoids random link dumping, duplicate notes and unstructured clips
- **Pipeline:** `Source (website) → Dataset / Tool → Project → Knowledge (Zettelkasten)`
- **Tools:** Obsidian Web Clipper (`{{title}}`, `{{url}}`, `{{content}}`, `{{highlights}}`), Templater / Clipper templates, then manual refinement in Obsidian
- **Clipping types:**
    1. **Data Source** (most common): data portals, map viewers, APIs, download platforms. Template: `Data Source`
    2. **Dataset**: a specific dataset that is identified or used. Always linked `Dataset → Data Source`
    3. **Tool / Script**: GitHub repos, APIs, processing scripts. Always linked `Tool → Dataset → Project`

---

## Obsidian Plugins

_Last verified against `.obsidian/community-plugins.json` and `.obsidian/core-plugins.json` on August 5, 2026. Garmin Health Sync was added later and has not been re-verified against the config; run `/update-readmes` in VS Code to recount._

_In development: **Link Target Switch**, my own plugin to choose Web viewer vs external browser per link click, planned for the community plugin directory via GitHub._

### Community Plugins — Enabled (42)

1. **Dataview** — Query and display vault data programmatically; don't use it that much anymore, as it is replaced with the Bases core plugin
2. **Templater** — Advanced template automation with JavaScript
3. **Tasks** — Task tracking and management within notes
4. **Style Settings** — Customizable theme and plugin styling
5. **QuickAdd** — Rapid note capture and templated creation
6. **Periodic Notes** — Enhanced daily/weekly/monthly note handling
7. **Paste URL into selection** — Convert selected URLs into proper links
8. **Natural Language Dates** — Parse text dates like "tomorrow" or "next week"
9. **Meta Bind** — Create interactive inputs and buttons in notes
10. **Commander** — Customizable command palette and hotkeys
11. **Folder notes** — Folder-level note functionality
12. **Journals** — Dedicated journal management
13. **Latex Suite** — Math and equation rendering/editing
14. **Map View** — Geographic location visualization, ideal for visualization of fieldwork notes
15. **Pretty Properties** — Enhanced frontmatter/property display
16. **Advanced Tables** — WYSIWYG table editing
17. **Advanced URI** — External links with vault control
18. **Emoji Toolbar** — Quick emoji insertion
19. **Excalidraw** — Native vector drawing integration
20. **Mononote** — Single-note focus mode
21. **Multi Properties** — Enhanced property management
22. **Media Notes** — Embed and annotate media files
23. **Pixel Perfect Image** — Fine-grained image placement
24. **Quick Tagger** — Rapid tag management
25. **Recent Files** — Quick access to recently modified notes
26. **Spaced Repetition** — Flashcard review system
27. **Tag Wrangler** — Tag hierarchy and bulk management
28. **TaskNotes** — Task-focused note templates
29. **Book Search** — Search and import book metadata
30. **Checklist Reset** — Auto-reset daily checklists
31. **Iconize** — Custom folder icons
32. **Importer** — Import from external sources
33. **RSS Dashboard** — Feed of articles, YouTube channels, and podcasts with tagging and playback
34. **Omnisearch** — Full-vault fuzzy/fulltext search engine
35. **Hearth** — Customizable vault home screen (search, dashboard, launcher)
36. **Custom Note Width** — Per-note line-width adjustment
37. **Various Complements** — IDE-style word auto-completion
38. **Kindle Highlights** — Sync Kindle book highlights via Amazon login or a My Clippings file
39. **Todoist Sync** — Two-way sync of tasks with Todoist 39b. **Garmin Health Sync** — Garmin Connect data into daily note frontmatter (added Oct 2026, own fork with strength sets; desktop only)
40. **Dynamic Outline** — Live outline with search
41. **Zotero Integration** (Zotero Desktop Connector) — Integrated bibliography management
42. **Ink** — listed as enabled in `community-plugins.json`, but there is no matching folder under `.obsidian/plugins/`, so Obsidian silently skips it. Likely a leftover config entry from a removed/renamed plugin — worth checking Community Plugins settings and removing the stale entry if confirmed unused.

### Community Plugins — Installed but currently disabled (21)

These have plugin folders in `.obsidian/plugins/` but are **not** in the enabled list, so they're off right now: Copilot, Homepage, Global Hotkeys, Recipe view, Obsidian LiveSync, Plugin Update Tracker, Projects, Timeline, Pane Relief, Peerdraft, Pexels Banner, Remotely Save, Sheet Plus, TaskNotes Workflows, Text Extractor, Timelines Revamped, Timelive, Obsidian Banners, Metadata Hider, Calendar, Excel

_(Several of these have no `manifest.json` and may be partial/broken installs rather than intentional disables — worth a manual check in Obsidian's Community Plugins list if you want them cleaned up.)_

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
- Editor Status
- Starred Notes
- Markdown Importer
- Outline
- Word Count
- Slides
- Audio Recorder
- Workspaces
- File Recovery
- Publish
- Canvas
- Bookmarks
- Properties
- Web Viewer
- Bases

### Core Plugins (Disabled)

- Note Composer
- ZK Prefixer
- Random Note
- Sync
- Footnotes

---

## Tags and Templates

Scope: every `.md` file in the Templater folder `Storage/__Templates/` (including `Sources/`) plus `3. Permanent notes/Zettelkasten/new concept template.md`. Tags are frontmatter tags defined in those templates. Last regenerated 2026-12-03.

### Template-Defined Tags (frontmatter only)

Total unique tags: 49

|Tag 1|Tag 2|Tag 3|
|---|---|---|
|`{{tags}} (1)`|`⏲️HistoricalTimeline (1)`|`Application-tools🛠️ (1)`|
|`Art🎨 (1)`|`Assignment📓 (2)`|`Cabin/Refugio (1)`|
|`Camping (1)`|`Companies🏭 (2)`|`ConstructionMaterial🏗️ (1)`|
|`Country🏝️ (1)`|`Course🏫 (1)`|`draft (1)`|
|`Elements🧪 (1)`|`Events🎟️ (1)`|`Foldernote📂 (2)`|
|`Games🎮 (1)`|`GoogleMeeting💼 (1)`|`hike-option (1)`|
|`Hikes🥾 (1)`|`Hotel/Hostel (1)`|`landform🏜️ (1)`|
|`Lectures🏛️ (1)`|`Location📍 (1)`|`Meetings💼 (2)`|
|`MOCS🌎 (1)`|`Mountain⛰️ (2)`|`OneNote📝 (1)`|
|`Overviews👁️ (1)`|`OwnPublications📢 (1)`|`Parameter-Variable (1)`|
|`People🙍 (1)`|`PermanentNotes📝 (2)`|`ProjectNote🧮 (1)`|
|`ProjectPlanning (1)`|`RandomNotes🎲 (1)`|`Recipes🍗 (1)`|
|`review (1)`|`Setting⚙️ (1)`|`SmallerMOCS🗺️ (1)`|
|`Sources📥/Books📚 (1)`|`Sources📥/movies🍿 (1)`|`Sources📥/Podcasts🎧 (1)`|
|`Sources📥/Random🎲 (1)`|`Species🐂 (1)`|`SpeciesGroup🐂 (1)`|
|`Task (2)`|`Vacations🛫 (1)`|`WorkAssignments🏢 (1)`|
|`ZettleNotes🗄️ (3)`|||

### Template Files

Total: 64

|Template 1|Template 2|Template 3|
|---|---|---|
|`3. Permanent notes/Zettelkasten/new concept template.md`|`Storage/__Templates/__Templates.md`|`Storage/__Templates/Application or tools Template.md`|
|`Storage/__Templates/Art Template.md`|`Storage/__Templates/Article Template.md`|`Storage/__Templates/Building material Template.md`|
|`Storage/__Templates/Cabin, Refugio, Camping etc stays Template.md`|`Storage/__Templates/Chemical element template.md`|`Storage/__Templates/Class Assignment.md`|
|`Storage/__Templates/Companies Template.md`|`Storage/__Templates/Country template.md`|`Storage/__Templates/Course Template.md`|
|`Storage/__Templates/Daily.md`|`Storage/__Templates/Fieldworks template.md`|`Storage/__Templates/Games Template.md`|
|`Storage/__Templates/Geomorphologic Landform.md`|`Storage/__Templates/Hikes not done Template.md`|`Storage/__Templates/Hiking template.md`|
|`Storage/__Templates/Historical Event Template.md`|`Storage/__Templates/IcsMeetingNote Template.md`|`Storage/__Templates/Lecture note Template.md`|
|`Storage/__Templates/Location Template.md`|`Storage/__Templates/Main Task Template.md`|`Storage/__Templates/Meeting general note template.md`|
|`Storage/__Templates/MOC Simple.md`|`Storage/__Templates/MOC Template.md`|`Storage/__Templates/Monthly Template.md`|
|`Storage/__Templates/Mountain Grouping template.md`|`Storage/__Templates/Mountain Template.md`|`Storage/__Templates/Move all overdue inline task to today.md`|
|`Storage/__Templates/Movie Template.md`|`Storage/__Templates/New Template.md`|`Storage/__Templates/No Template.md`|
|`Storage/__Templates/Obsidian Folder Template.md`|`Storage/__Templates/Overview note Template.md`|`Storage/__Templates/Overview zettle template.md`|
|`Storage/__Templates/Parameter & Variable Template.md`|`Storage/__Templates/Periods of History template.md`|`Storage/__Templates/Person template.md`|
|`Storage/__Templates/Podcasts Template.md`|`Storage/__Templates/Political party template.md`|`Storage/__Templates/Project Plan Note Template.md`|
|`Storage/__Templates/Project Template.md`|`Storage/__Templates/Quote Template.md`|`Storage/__Templates/Random note template.md`|
|`Storage/__Templates/Random Source Template.md`|`Storage/__Templates/Recipe Template.md`|`Storage/__Templates/Settings Template.md`|
|`Storage/__Templates/Simple Assignment template.md`|`Storage/__Templates/Sources/Book review Template.md`|`Storage/__Templates/Sources/OneNote Template.md`|
|`Storage/__Templates/Sources/ZoteroNote Template.md`|`Storage/__Templates/Species group template.md`|`Storage/__Templates/Species Template.md`|
|`Storage/__Templates/Task Template.md`|`Storage/__Templates/TasksNotes template.md`|`Storage/__Templates/Template - My Own Collected Data Source.md`|
|`Storage/__Templates/Template simple company.md`|`Storage/__Templates/Thematic Notes Project Template.md`|`Storage/__Templates/Vacation Template.md`|
|`Storage/__Templates/Weekly.md`|`Storage/__Templates/Work Assignments.md`|`Storage/__Templates/Yearly template.md`|
|`Storage/__Templates/Zettle Template.md`|||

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

Status is an **emoji field only** — never use text labels (e.g. `done`/`Done`). Always use the bare emoji scalar:

```yaml
Status: 🟩
```

**Main statuses:**

|Emoji|Meaning|
|---|---|
|🟥|not processed|
|🟨|Almost Finished|
|🟩|Done|
|🟧|In Progress|

**TaskForge also uses:**

|Emoji|Meaning|
|---|---|
|❌|Cancelled|
|⬛|Not processed|
|🟪|Ready|
|🟦|To Do|
|⏰|planned|
|🟫|deferred / postponed|
|⬜|someday / maybe|

**Zotero paper notes** (`4. Individual Source/Zotero/`) are the exception: Status follows highlight-processing progress, not word count. 0% ticked → 🟥, 1–49% → 🟧, 50–99% → 🟨, 100% → 🟩 (`#task` lines and `#### Todo` are not counted).

See `Settings/Tags Taxonomy.md` for the full status and tag taxonomy.

### To-dos inside notes

To-dos go under a `#### Todo` heading in Tasks format: `- [ ] #task description`, with a priority emoji only when warranted (blank = normal, 🔼 high, ⏫ very high) and a due date `📅 YYYY-MM-DD`. TaskNotes use the vault's own property names: `Due_date`, `Scheduled`, `Complete` (single tasks) and `Complete_instances` (recurring tasks).

### Privacy & Safety

- Do not expose: Calendar contents, Settings, API keys, passwords, or personal ID data
- Keep sensitive note contents out of public documentation
- File names and structure may be referenced, but private content is off-limits
- **Fail-safe for coding agents** (VS Code Copilot, Claude Code): if sensitive content turns up mid-task, the agent cancels the command, adds the path to the ignore file (`.aiignore`, `.copilotignore` or `.claudeignore`) and reports it by path only
- Plugin tokens (e.g. Garmin Health Sync session token) count as credentials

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
- Output: Knowledge is applied in thesis work, scientific reviews, reports, presentations, fieldwork preparation, and long-term research projects. The system emphasizes semantic linking, concept reuse, and gradual knowledge accumulation across disciplines rather than isolated note storage.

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
- **`/aggregate-course-links`** — Aggregate and output course-related links for a given course
- **`/update-readmes`** — Keep README-style vault documentation in sync with the current structure
- **`/update-status Zotero`** — Bulk mode: recalculates Status for every paper note in `4. Individual Source/Zotero/` from ticked highlights, with a preview before writing
- **`/complete-video-note`** — Clean up raw shorthand notes taken while watching a video (template header untouched), resize image embeds to `|500` on their own line, and append a summary paragraph under a `---` divider
- **`/capture-chat`** — Turn an AI chat into a source note for `4. Individual Source/AI chats/` (see Source Management)

### Getting Started with AI Commands

1. See [`vault-context.md`](https://claude.ai/chat/.ai-commands/vault-context.md) for detailed rules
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