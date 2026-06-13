# AI Workspace Context - Obsidian Vault Documentation

**Vault Name:** Life (Personal Knowledge Management)  
**Owner:** Remko  
**Last Updated:** March 12, 2026  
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
├── 2. ProjectNotes/
├── 3. Permanent notes/
│   └── Zettelkasten/                 # Primary atomic knowledge base
├── 4. Individual Source/
│   ├── Zotero/
│   └── Lectures/
├── 5. Calendar/                      # Private; structure may be referenced, content should not be analyzed
├── 6. Excali/
├── toolkit/
│   ├── automation-log.md
│   └── templates/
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
[^1]: [[Zot_Author Year Title|Author Year]]
[^2]: [[Lecture ## - Topic|Lecture ##]]
```

### Source locations
- `4. Individual Source/Zotero/`
- `4. Individual Source/Lectures/`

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
