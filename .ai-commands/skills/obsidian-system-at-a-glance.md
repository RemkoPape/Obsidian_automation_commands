# Obsidian System At A Glance (Vault Adapted)

Use this as a quick operational reference when tasks involve Obsidian-specific features.

## 1) Obsidian Markdown (Notes)

Use this for normal `.md` note work.

### Core syntax
- Internal links: `[[Note]]`, `[[Note|Alias]]`, `[[Note#Heading]]`, `[[Note#^block-id]]`
- Same-note heading link: `[[#Heading]]`
- Embeds: `![[Note]]`, `![[Note#Heading]]`, `![[image.png|300]]`, `![[doc.pdf#page=3]]`
- Comments: `%% hidden %%`
- Highlight: `==text==`
- Footnotes: `[^1]` with definitions at bottom
- Math: inline `$...$`, block `$$...$$`

### Block IDs
- Paragraph block ID:

```markdown
This paragraph can be linked. ^my-block-id
```

- For list/quote blocks, place the block ID on a separate line after the block.

### Callouts

```markdown
> [!note]
> Basic callout.

> [!warning] Custom title
> With custom heading text.

> [!faq]- Collapsed by default
> Hidden until expanded.

> [!question] Outer
> > [!tip] Nested
> > Nested callout content.
```

Common callout types: `note`, `abstract`, `info`, `todo`, `tip`, `success`, `question`, `warning`, `failure`, `danger`, `bug`, `example`, `quote`.

### Embed examples

```markdown
![[Note Name]]
![[Note Name#Heading]]
![[Note Name#^block-id]]
![[image.png|640x480]]
![[audio.mp3]]
![[document.pdf#height=400]]
```

Search-result embed:

````markdown
```query
tag:#project status:done
```
````

### Vault frontmatter shape (concept notes)

```yaml
---
aliases:
Date: 2026-03-12T21:03
Link:
tags:
	- PermanentNotes📝
	- ZettleNotes🗄️
Status: 🟥
Uplink:
	- "[[Parent Note]]"
---
```

### Editing rules for this vault
- Preserve `Date`, `Link`, `aliases`, `tags`, `Status`, and `Uplink`.
- `tags` and `Uplink` stay as YAML arrays.
- `Status` stays emoji-only (`🟥`, `🟧`, `🟨`, `🟩`).
- Keep atomic note style: single concept, concise, link-first, source-backed.
- Use wikilinks for internal notes and Markdown links for external URLs.

### Source labels and filename patterns
- `Lec -` notes use `Lec -# - Lecture title - course code`.
- `Fieldwork -` notes belong in `4. Individual Source/Fieldwork/`.
- `Clip -` applies to `Web quick clips/`, `Wikipedia/`, `Youtube/`, and related web-capture subfolders.
- `RSS -` applies to `RSS feed/`.
- `Pho -` applies to `Quick capture phone/bookmarks/`.
- The lecture template / QuickAdd flow should prompt for lecture number, lecture title, and course code when creating a new lecture note.
- Keep the prefix in the filename and avoid repeating the source type in the rest of the title.

## 2) Obsidian Bases (`.base` files)

Use Bases when the user asks for database-like filtered views of notes.

### What a `.base` file is
- A YAML file that defines:
	- `filters` (global or per-view)
	- `formulas` (computed values)
	- `properties` (display names/config)
	- `summaries` (aggregations)
	- `views` (`table`, `cards`, `list`, `map`)

### Minimal scaffold

```yaml
filters:
	and:
		- 'file.ext == "md"'

formulas:
	days_old: '(now() - file.ctime).days'

views:
	- type: table
		name: "Notes"
		order:
			- file.name
			- formula.days_old
```

### Useful filter patterns

```yaml
filters:
  or:
    - file.hasTag("book")
    - and:
        - file.hasTag("article")
        - 'status != "archived"'
```

### Property categories
- Note/frontmatter properties: `author`, `status`, `due_date`
- File properties: `file.name`, `file.path`, `file.ctime`, `file.mtime`, `file.tags`, `file.links`
- Formula properties: `formula.days_old`

### Common formulas

```yaml
formulas:
	days_old: '(now() - file.ctime).days'
	days_until_due: 'if(due_date, (date(due_date) - today()).days, "")'
	status_icon: 'if(status == "done", "✅", "⏳")'
```

### Duration pitfall
- Date subtraction returns a **Duration**, not a number.
- Correct: `(date(due_date) - today()).days.round(0)`
- Wrong: `((date(due_date) - today()) / 86400000).round(0)`

### Common summaries
- Number: `Average`, `Min`, `Max`, `Sum`, `Median`
- Date: `Earliest`, `Latest`, `Range`
- Boolean/Any: `Checked`, `Unchecked`, `Empty`, `Filled`, `Unique`

### `this` behavior
- Main view: `this` is the base file.
- Embedded base: `this` is the embedding note.
- Sidebar: `this` is the active note in main content.

### Validation checklist
- YAML is valid.
- All referenced formulas exist.
- All referenced properties exist.
- Filters use valid expressions and quoting.
- View `order` only references real properties/formulas.

## 3) JSON Canvas (`.canvas` files)

Use Canvas for visual maps, flowcharts, and node-link diagrams.

### What a `.canvas` file is
- JSON with top-level `nodes` and `edges` arrays.

```json
{
	"nodes": [],
	"edges": []
}
```

### IDs and structure
- IDs should be unique 16-character lowercase hex strings.
- Required node fields: `id`, `type`, `x`, `y`, `width`, `height`
- Node types: `text`, `file`, `link`, `group`
- Required edge fields: `id`, `fromNode`, `toNode`

### Text node example

```json
{
	"id": "6f0ad84f44ce9c17",
	"type": "text",
	"x": 0,
	"y": 0,
	"width": 400,
	"height": 200,
	"text": "# Main idea\n\nSupporting details."
}
```

### Edge example

```json
{
	"id": "0123456789abcdef",
	"fromNode": "6f0ad84f44ce9c17",
	"fromSide": "right",
	"toNode": "a1b2c3d4e5f67890",
	"toSide": "left",
	"toEnd": "arrow",
	"label": "leads to"
}
```

### Node-specific required fields
- `text` node: requires `text`
- `file` node: requires `file`, optional `subpath`
- `link` node: requires `url`
- `group` node: optional `label`, optional background settings

### Common Canvas pitfalls
- Use `\n` for real line breaks in JSON strings, not literal `\\n`.
- Ensure every `fromNode` and `toNode` points to an existing node.
- Keep node/edge IDs unique across both arrays.

### Layout hints
- Coordinates can be negative.
- Use spacing around 50-100px between nodes.
- Use side anchors (`top`, `right`, `bottom`, `left`) to improve line routing.
- Use color presets `"1"` through `"6"` or a hex color.

### Validation checklist
- JSON parses.
- All node/edge IDs are unique.
- Every edge references existing nodes.
- Required fields exist for each node type.

## 4) Routing Guide (When to use what)

- Use Markdown notes for concepts, project notes, source notes, and citations.
- Use Bases for dashboards, filtered task/research tables, and computed overview fields.
- Use Canvas for spatial reasoning, flowcharts, mind maps, and visual project boards.

## 5) Rapid Decision Workflow

1. Identify target file type (`.md`, `.base`, `.canvas`).
2. Apply syntax rules for that format first.
3. Apply vault constraints (frontmatter preservation, privacy, citation discipline).
4. Validate structure before finalizing edits.

## 6) Vault Constraints To Always Apply

- Do not analyze `5. Calendar/` contents.
- Do not expose secrets/credentials from settings files.
- Prefer links to existing notes over duplicating content.
- Log real edits in `toolkit/automation-log.md` when command workflow requires it.
