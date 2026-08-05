# AI Workspace Context - Obsidian Vault Documentation

**Vault Name:** Life (Personal Knowledge Management)  
**Owner:**   
**Last Updated:** August 5, 2026  
**Purpose:** Shared AI context for Obsidian note workflows, regardless of model or provider

---

## Repository Overview

This vault is a **Zettelkasten-based knowledge system** organized through MOCs, atomic notes, and progressive linking.

**Core philosophy:**
- **Atomic notes**: one concept per note, ideally 50-60 lines, maximum 80
- **Link-first writing**: prefer linking to existing notes over duplicating content
- **Source-backed claims**: new factual additions must cite [[Zotero]] or [[Lectures]]
- **Scannability**: notes should remain readable in one screen-sized chunk where possible

---

## Folder Structure

```text
Life/
├── 0. Map of Content/
├── 1. Areas Interest MOC/
├── 2.ProjectNotes/
│   └── Tasks/                        # QuickAdd + TaskForge (see TaskForge section)
│       └── Archive/                  # Completed TaskForge TaskNotes
├── 3. Permanent notes/
│   └── Zettelkasten/                 # Primary atomic knowledge base
├── 4. Individual Source/
│   ├── Zotero/                       # Zot - Title.md
│   ├── Lectures/                     # Lec -# - Lecture title - course code.md
│   ├── Fieldwork/                    # Fieldwork - Title.md
│   ├── Books read/                   # Bok - Title.md
│   ├── Movie reviews/                # Mov - Title.md
│   ├── Podcasts/                     # Pod - Title.md
│   ├── RandomSource/                 # Ran - Title.md
│   ├── Web quick clips/              # Clip - Title.md
│   │   ├── Everything/
│   │   ├── Wikipedia/
│   │   ├── Youtube/
│   │   └── USGS Earthquakes/
│   ├── Quick capture phone/bookmarks/  # Pho - Title.md
│   ├── RSS feed/                     # RSS - Title.md
│   ├── Source Events/                # Eqk - Title.md
│   └── AI chats/                     # Cht - Title.md
├── 5. Calendar/                      # Private; structure may be referenced, content should not be analyzed
├── 6. Excali/
├── General Overview of Vault/
├── OneNote/
├── Random dump folder/
├── Settings/                         # [PRIVATE] see Safety and Privacy Rules
├── Storage/
├── Unsorted/
├── copilot/                          # GitHub Copilot chat data & memory
├── AI toolkit/                       # Legacy quick-reference & template scratch space
├── toolkit/
│   └── automation-log.md             # Canonical automation log
└── .ai-commands/                     # AI-agnostic command system
    ├── vault-context.md
    ├── commands/
    ├── skills/
    └── agents/
```

---

## Atomic Note Rules

### Length Guidelines

| Note Length | Action |
|-------------|--------|
| < 50 lines  | Add 1-3 inline suggestions if sourced |
| 50-80 lines | Prefer links to existing notes; at most 1 concise inline addition |
| > 80 lines  | Do not enrich inline; condense or split into sub-notes |

### Enrichment Workflow
1. Check note length first
2. Search vault for existing related notes
3. Prefer wikilinks over duplicated content
4. If content is added, cite it
5. Update Status if needed
6. Log changes to `toolkit/automation-log.md`

### Condensing Workflow
- Remove redundancy, not substance
- Preserve all citations and core definitions
- Convert long bullet lists into concise paragraphs
- Suggest sub-notes when content exceeds atomic scope

---

## Status System

For Zettelkasten notes, use:
- 🟥 stub / very early note
- 🟧 seedling / still sparse
- 🟨 fern / well-developed but still growing
- 🟩 completed / sufficiently comprehensive

### Shared Word Count Thresholds
- < 50 words → 🟥
- 50-99 words → 🟧
- 100-200 words → 🟨
- > 200 words → 🟩

Use line count for enrichment decisions and word count for `Status` updates.
Keep `Settings/Tags Taxonomy.md` in sync with these labels and statuses.

**Formatting rule:**
```yaml
Status: 🟨
```
Never use text labels or malformed YAML block values for `Status`.

---

## Frontmatter Rules

### Preserve These Fields
Do not casually rewrite or regenerate:
- `Date`
- `Link`
- `aliases`
- `Uplink`
- `tags`
- calendar-specific fields such as `week`, `Day`, `Month`, `Week`

### Required Formatting

**Uplink** must remain an array:
```yaml
Uplink:
  - "[[Parent Note]]"
```

**tags** must remain an array:
```yaml
tags:
  - PermanentNotes📝
  - ZettleNotes🗄️
```

Frontmatter property values in the notes themselves must use a single-item YAML array with a wikilink string when they need to be filterable in Bases. A plain scalar wikilink is not enough for reliable Base behavior. For example:
```yaml
GrowthForm:
  - "[[Trees]]"
PlantType:
  - "[[Deciduous tree]]"
```
Keep the property key on its own line and keep the linked value quoted inside the array item.

---

## Obsidian File Conventions

### Markdown Notes
- Use `[[wikilinks]]` for internal vault connections and standard Markdown links for external URLs.
- Use `![[embeds]]` for notes, images, and PDFs when you want inline content.
- Keep Obsidian-specific syntax like callouts, comments, highlights, footnotes, and math when it already exists in the note.

### Vault Frontmatter Pattern
- Primary concept notes in this vault commonly use `Date`, `Link`, `aliases`, `tags`, `Status`, and `Uplink`.
- Preserve the existing casing and data shape of those fields.
- `Status` is an emoji field only.
- `Uplink` and `tags` must stay YAML arrays.
- `Link` is part of the vault's template pattern and should not be dropped unless the user asks.
- For Base-filtered properties such as species metadata, use a single-item YAML array containing a quoted wikilink string in the note frontmatter.

### Bases and Canvas
- `.base` files are YAML-driven note databases with filters, formulas, properties, summaries, and views.
- `.canvas` files are JSON Canvas documents with `nodes` and `edges`.
- Only use these formats when the user explicitly asks for Bases or Canvas work.

---

## Safety and Privacy Rules

### Never analyze or expose content from:
1. `Settings/Handy settings text or Keys for obsidian`
2. `.obsidian/plugins/quickadd/data.json`
3. `Settings/scripts/obsidian-web-clipper-settings(1).json`
4. Any file containing API keys, tokens, client secrets, passwords, or OAuth credentials
5. `3. Permanent notes/Zettelkasten/Personal information` or files containing ID / driver license / similar sensitive personal data
6. `5. Calendar/` contents

### Allowed behavior
- You may reference these file names or their purpose
- You may explain where a user should manually add credentials
- You may reference Calendar structure, but not analyze its personal contents

### Forbidden behavior
- Never reveal or quote secrets
- Never summarize private Calendar entries
- Never include sensitive content in automation logs

---

## Templates and Citation Rules

### Template location
- `3. Permanent notes/Zettelkasten/`
- Primary concept template: `3. Permanent notes/Zettelkasten/new concept template.md`

### Tail block placement rule
For generated concept notes, keep this block as the final part of the note:

- `**Similar**:`
- `**Opposite**:`
- `**Future**:`
- `**Reference**:`

### Obsidian quick reference
- See `skills/obsidian-system-at-a-glance.md` for one-glance operational guidance on Markdown, Bases, and Canvas behavior.

### Citation format
```markdown
[^1]: [[Zot - Title|Author Year]]
[^2]: [[Lec - Topic|Lecture ##]]
```

### Source locations
- `4. Individual Source/Zotero/`
- `4. Individual Source/Lectures/`

### Source note labels and filename patterns
Every source note carries a pre-title label identifying how it was captured. When creating or renaming a source note, always apply the matching label — do not leave a source note unlabeled.

| Label | Category | Folder |
|---|---|---|
| `Zot -` | Zotero literature note | `4. Individual Source/Zotero/` |
| `Lec -` | Lecture / seminar / course note | `4. Individual Source/Lectures/` |
| `Fieldwork -` | Field campaign note | `4. Individual Source/Fieldwork/` |
| `Clip -` | Web Clipper capture | `4. Individual Source/Web quick clips/`, `4. Individual Source/Web quick clips/Everything/`, `4. Individual Source/Web quick clips/Wikipedia/`, `4. Individual Source/Web quick clips/Youtube/`, `4. Individual Source/Web quick clips/USGS Earthquakes/`, plus Data infrastructure clipper templates |
| `RSS -` | RSS feed capture | `4. Individual Source/RSS feed/` |
| `Bok -` | Book | `4. Individual Source/Books read/` |
| `Mov -` | Movie | `4. Individual Source/Movie reviews/` |
| `Pod -` | Podcast | `4. Individual Source/Podcasts/` |
| `Ran -` | Uncategorized source | `4. Individual Source/RandomSource/` |
| `Pho -` | Phone-saved bookmark | `4. Individual Source/Quick capture phone/bookmarks/` |
| `Eqk -` | Earthquake event capture | `4. Individual Source/Source Events/` holds a legacy entry; live captures can also be filed under the earthquake clip subfolder |
| `Cht -` | AI chat capture | `4. Individual Source/AI chats/` |

Lecture notes should use the filename pattern `Lec -# - Lecture title - course code`. The lecture template / QuickAdd flow should prompt for lecture number, lecture title, and course code when creating a new note.

When a note is renamed to apply a label, preserve the old title/citekey by adding it to the note's `aliases:` array rather than rewriting other notes' wikilinks — Obsidian resolves links by alias as well as filename.

---

## TaskForge

TaskForge is a 3rd-party Android/tablet companion app — **not an Obsidian plugin** — used for capturing and managing tasks and calendar items on the go. It writes into the vault in two ways:

1. **Inline quick tasks** — appended directly as `- [ ]` lines inside `2.ProjectNotes/Tasks/Quick tasks lists.md`.
2. **TaskNotes** — standalone task note files created in `2.ProjectNotes/Tasks/`, moved to `2.ProjectNotes/Tasks/Archive/` once completed.

### Special-case handling
- Treat TaskForge-originated content as preserve-as-is, the same as the fields listed under "Preserve These Fields" — do not restructure, condense, or re-template it during automated passes.
- Do not apply Zettelkasten atomic-note rules (length/status thresholds) to TaskForge TaskNotes; they follow their own task lifecycle instead.
- Quick tasks inside `Quick tasks lists.md` may be interleaved with non-TaskForge tasks — do not reorder or deduplicate that file without being asked.

---

## Command Principles

Use slash commands from `.ai-commands/commands/`.

Primary commands:
- `/enrich-note`
- `/condense-note`
- `/find-related`
- `/aggregate-course-links`
- `/update-status`
- `/cite-sources`
- `/link-existing`
- `/materialize-stale-links`

Each command should:
1. Read this file first when needed
2. Follow the atomic note and safety rules above
3. Avoid unnecessary rewrites
4. Be transparent about proposed changes
5. Log actual edits

---

## Automation Log

**Location:** `toolkit/automation-log.md`

Use it to record:
- command name
- timestamp
- file changed
- brief list of edits
- status update
- line count or word count change when relevant

---

## Migration Note

The older `.AI/` Python-based workflow has been retired in favor of this AI-agnostic markdown command system. Any surviving references to `.AI/` should be treated as legacy unless explicitly preserved by the user.
