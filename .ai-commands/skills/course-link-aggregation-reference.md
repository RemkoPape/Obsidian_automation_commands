# Course Link Aggregation Reference

Use this as a quick operational reference when building or executing course-wide link aggregation workflows.

## 1) Goal and Scope

The workflow scans a course and associated lectures, fieldwork notes, and assignments, then collects outgoing inline wikilinks into one ranked output note.

Recommended source roots:
- `4. Individual Source/Lectures/`
- `4. Individual Source/Fieldwork/`
- `3. Permanent notes/Class assignments/`
- `2.ProjectNotes/`

Recommended output root:
- `Random dump folder/Course Study/`

## 2) What Counts as an Outgoing Link

Count only inline Obsidian wikilinks:
- `[[Note]]`
- `[[Note|Alias]]`
- `[[Note#Heading]]`
- `[[Note#^block-id]]`

Do not count:
- embeds: `![[...]]`
- external markdown links: `[text](url)`

Notes about people and metadata:
- Do not record lecture/field/assignment *author* or *supervisor* metadata (for example an "Author:" or "Supervisor:" frontmatter or signature line) as a concept or provenance entry. These are administrative metadata and generally noisy for concept aggregation.
- If a person is referenced via an inline wikilink (for example `[[Robin B. Zweigel]]`) keep that link — people explicitly linked in the body are treated as potential conceptual nodes and should be preserved in counts and provenance.

## 3) Normalization Rules

Normalize each link target for counting consistency:
- remove alias part after `|`
- remove heading or block part after `#`
- trim surrounding whitespace

Examples:
- `[[Mass wasting|Slope failure]]` normalizes to `Mass wasting`
- `[[Mass wasting#Processes]]` normalizes to `Mass wasting`

Keep original link strings in provenance notes when needed for traceability.

Filtering and non-concept removal (recommended):
- After normalization, apply a non-concept filter to remove targets that are clearly administrative or file-type artifacts. This reduces noise in the frequency ranking.
- Suggested exclusion patterns (case-insensitive substring matches):
	- "master" (e.g. "Master in ...", "master thesis")
	- "thesis", "project proposal", "master thesis"
	- "presentation", "presentation day", "powerpoint", "ppt"
	- "report", "scientific report", "pdf", ".pdf"
	- "oral exam", "exam"
	- "application", "guest master", "peer assessment"
	- "fieldwork overview", "fieldwork overview note", "fieldwork summary"
	- generic file/asset markers: "slides", "data", "dataset", "notebook"

Examples to exclude:
- `[[Master in Geoscience for Environmental Geosciences, Geohazards, and Geomatics]]` → excluded
- `[[Master thesis project proposal]]` → excluded
- `[[Presentation day 1 - GEO4432]]` → excluded

Override option:
- If a target matches an exclusion pattern but you still want it included for a specific run, provide an explicit allow-list of targets at runtime.

## 4) Ranking Method

Create a frequency table over normalized targets.

Sort rule:
1. Higher frequency first
2. Alphabetical target name when frequencies are equal

This keeps output deterministic and easy to diff.

Implementation note:
- Apply exclusion rules after normalization and before counting.
- Preserve provenance for excluded targets separately (so you can inspect what was removed) but do not include them in the ranked list unless explicitly allow-listed.

## 5) Output Note Blueprint

Suggested title:
- `{Course} - Outgoing Links Index`

Suggested sections:
- `## Scan Metadata`
- `## Top Linked Concepts`
- `## Full Frequency Ranking`
- `## Link Provenance`
- `## Notes`

Suggested metadata lines:
- scan timestamp
- course identifier
- number of source notes scanned
- total link occurrences
- total unique normalized targets

## 6) Common Pitfalls

- Counting embeds as links, which inflates counts incorrectly.
- Counting alias variants separately instead of normalizing.
- Missing associated notes because scope was too narrow.
- Pulling unrelated notes because course filters were too broad.
- Non-deterministic ordering for equal counts.
- Including administrative or file-type links (presentations, reports, thesis) which are not conceptual and add noise.

## 7) Safety and Privacy Guardrails

Always apply vault constraints:
- Do not analyze content in `5. Calendar/`.
- Do not expose credentials or sensitive personal data.
- Keep scope limited to user-approved course materials.

Privacy note about people:
- Do not extract or publish private contact details that may appear in notes (email addresses, phone numbers). If a wikilink points to a person note that contains private contact info, only list the wikilink title in aggregation — do not include private content from the person note.

## 8) Validation Checklist

- Source note set is course-bounded and deduplicated.
- Only inline `[[...]]` links are counted.
- Normalization strips alias and heading segments correctly.
- Ranking is frequency descending with alphabetical tie-break.
- Output note is written in `Random dump folder/Course Study/`.
- Command execution logs edits in `toolkit/automation-log.md`.

Additional validation for filters:
- Confirm that common administrative targets are excluded (e.g., any `Master in ...`, `Presentation`, `Report`, `Thesis` titles found in the raw counts).
- Confirm that explicitly linked people remain present in the filtered ranking and provenance.
