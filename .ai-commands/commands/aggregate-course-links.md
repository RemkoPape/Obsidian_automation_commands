# /aggregate-course-links Command

**Trigger:** `/aggregate-course-links`  
**Purpose:** Scan a course and associated lectures, fieldwork notes, and assignments to collect outgoing inline wikilinks into one ranked note  
**Tools:** `file_search`, `grep_search`, `read`, `edit`  
**References:** `../vault-context.md`

---

## Description

This command identifies all notes associated with a course, extracts outgoing inline Obsidian wikilinks from those notes, and creates or updates one aggregation note with deduplicated links ranked by frequency.

By default, this command writes to `Random dump folder/Course Study/` and only counts inline wikilinks in the form `[[...]]`.

---

## Instructions

### STEP 1: Confirm Course Scope and Output Target

```text
Ask user for:
- Course identifier (code or title), for example GEO4410
- Scope roots to scan (lectures, fieldwork, assignments)
- Optional course hub note that defines associated files
- Output note name (default: {Course} - Outgoing Links Index)
```
 
Optional runtime overrides:
- `allow-list`: comma-separated list of targets to force-include even if they match exclusion patterns.

Default scan roots:
- `4. Individual Source/Lectures/`
- `4. Individual Source/FIeldwork/`
- `3. Permanent notes/Class assignments/`
- `2.ProjectNotes/`

Default output folder:
- `Random dump folder/Course Study/`

### STEP 2: Discover Associated Notes

```bash
# Course name/code search
grep_search pattern: "{COURSE_CODE}|{COURSE_NAME}"
            in: "4. Individual Source/Lectures/**"

grep_search pattern: "{COURSE_CODE}|{COURSE_NAME}"
            in: "4. Individual Source/FIeldwork/**"

grep_search pattern: "{COURSE_CODE}|{COURSE_NAME}"
            in: "3. Permanent notes/Class assignments/**"

grep_search pattern: "{COURSE_CODE}|{COURSE_NAME}"
            in: "2.ProjectNotes/**"

# Optional by file name
file_search: "**/*{COURSE_CODE}*.md"
file_search: "**/*{COURSE_NAME}*.md"
```

Build the final source list by combining:
- explicit user-provided files
- files linked from a course hub note
- files found through code/title matches

Remove duplicates before extraction.

### STEP 3: Extract Inline Outgoing Wikilinks

For each source note, parse and collect only inline wikilinks:
- include: `[[Note]]`, `[[Note|Alias]]`, `[[Note#Heading]]`, `[[Note#^block-id]]`
- exclude: embeds `![[...]]`
- exclude: external markdown links `[text](url)`

For each match, record:
- original link text
- normalized target for counting
- source note path
 - best-effort person flag: whether the target looks like a personal name (keep person links in counts)

### STEP 4: Normalize and Count Links

Normalize each collected link before counting:
- strip alias segment after `|`
- strip heading/block segment after `#`
- trim whitespace

Example normalization:
- `[[Glacial till|Till]]` -> `Glacial till`
- `[[Glacial till#Properties]]` -> `Glacial till`

Create:
- unique target list
- frequency table (descending)
- provenance map (which notes referenced each target)

Tie-breaker rule for equal counts:
- sort alphabetically by normalized target

Filtering step (apply after normalization, before final counting):
- Exclude non-concept administrative/file targets by pattern (case-insensitive substrings). Suggested patterns: `master`, `thesis`, `presentation`, `report`, `pdf`, `oral exam`, `application`, `peer assessment`, `slides`, `dataset`, `fieldwork overview`.
- Exclude links that point to the course hub, source notes, or other self/course-admin pages (these are considered administrative/self-references and should not contribute to the ranking). Exception: preserve such links when the target appears to be a person (see person rule below) or when explicitly included via the `allow-list`.
- Do NOT exclude inline person wikilinks — people explicitly linked in body text are preserved as concept nodes.
- Preserve excluded targets and provenance in a separate section in the output note for review; include excluded counts in scan metadata and logs.
- Respect `allow-list` from STEP 1 to override exclusions for specific targets.

### STEP 5: Create or Update Aggregation Note

Write output note to:
- `Random dump folder/Course Study/{Course} - Outgoing Links Index.md`

Use this structure:

```markdown
---
Type: CourseReview
Course: "{Course}"
source_folder: "4. Individual Source/Lectures/"
Date: "{YYYY-MM-DD HH:MM}"
Status: 🟨
tags:
  - Overviews👁️
---
# {Course} - Outgoing Links Index

## Scan Metadata
- Date: {YYYY-MM-DD HH:MM}
- Course: {Course}
- Source notes scanned: {N}
- Total inline wikilink occurrences: {N}
- Unique normalized targets: {N}
 - Excluded administrative/file targets: {M}
 - Counted occurrences after exclusion: {K}
 - Unresolved targets after exclusion: {U}

## Top Linked Concepts
1. [[Concept A]] - {count}
2. [[Concept B]] - {count}
3. [[Concept C]] - {count}

## Full Frequency Ranking
- [[Concept A]] - {count}
- [[Concept B]] - {count}
- ...

## Unresolved Targets (after exclusion)
- [[Unlinked Target A]] - {count}
- [[Some/Path/To Target B]] - {count}

## Link Provenance
### [[Concept A]]
- [[Source Note 1]]
- [[Source Note 2]]

### [[Concept B]]
- [[Source Note 3]]

## Notes
- Counting uses normalized targets (alias and heading stripped).
- Only inline `[[...]]` links are counted.
```

If the note already exists, replace the generated sections while preserving any manually added content outside those sections.

### STEP 6: Log the Change

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /aggregate-course-links

**File:** [[{Course} - Outgoing Links Index]]
**Action:** Aggregated outgoing inline wikilinks for {Course}
**Changes:**
- Scanned {N} source notes
- Counted {N} inline wikilink occurrences
- Ranked {N} unique normalized link targets
- Wrote aggregation note to [[Random dump folder/Course Study/{Course} - Outgoing Links Index]]
 - Excluded {M} administrative/file targets (preserved provenance separately)
 - Unresolved targets after exclusion: {U}
**Scope:** Lectures + fieldwork + assignments (as selected)
```

### STEP 7: Report Back

```text
✅ Aggregated course links for {Course}

Output note:
- Random dump folder/Course Study/{Course} - Outgoing Links Index.md

Summary:
- Source notes scanned: {N}
- Total link occurrences: {N}
- Unique normalized targets: {N}
- Top link: [[{Most frequent target}]] ({count})
```

---

## Special Rules

### Rule 1: Course-Bounded Scope
```
Only scan notes associated with the target course.
Do not pull unrelated notes from other domains unless the user requests it.
```

### Rule 2: Link Type Strictness
```
Count only inline wikilinks [[...]].
Do not count embeds ![[...]] or external markdown links.
```

### Rule 3: Privacy and Safety
```
Do not analyze content inside 5. Calendar/ or sensitive credential files.
Follow vault-context privacy constraints at all times.
```

### Rule 4: Deterministic Output
```
Use stable normalization and deterministic sorting.
Frequency descending, then alphabetical for ties.
```

---

## Example Usage

**User types:** `/aggregate-course-links`

**Assistant responds:**
```text
I can run this for your course.
Please confirm:
1) Course identifier (for example GEO4410)
2) Include roots (lectures, fieldwork, assignments)
3) Output note name override (optional)
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for vault conventions and privacy rules.
