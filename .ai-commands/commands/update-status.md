# /update-status Command

**Trigger:** `/update-status`  
**Purpose:** Recalculate Status emoji based on current word count, or on highlight progress for Zotero paper notes  
**Tools:** `read`, `edit`  
**References:** `../vault-context.md`

---

## Description

This command updates the Status emoji in frontmatter.

- **Regular notes:** counts words in the current note (excluding YAML and headers) and applies the shared vault tier rules.
- **Zotero paper notes** (in `4. Individual Source/Zotero/`): counts ticked vs. unticked highlight checkboxes and sets Status from the percentage processed.

---

## Usage

| You type | What happens |
|---|---|
| `/update-status` | Updates the note you have open (MODE A or MODE B, chosen automatically) |
| `/update-status Zotero` | Updates **all** paper notes in `4. Individual Source/Zotero/` at once (see BULK MODE below) |

---

## Instructions

### STEP 0: Check for Bulk Mode

```
If the command is "/update-status Zotero":
  → Skip to BULK MODE at the end of this file
Otherwise:
  → Continue with STEP 1 for the current note
```

### STEP 1: Read Current Note

```
Read the entire note
Extract current Status emoji from YAML
Check the note's path:
  If it is inside 4. Individual Source/Zotero/ → use MODE B (highlight progress)
  Otherwise → use MODE A (word count)
```

### STEP 2A: Count Words (MODE A, regular notes)

```python
# Count only substantial content
exclude:
- YAML frontmatter (between --- markers)
- ## and ### headers
- Empty lines
- [^n]: citation definitions

count:
- All paragraph text
- Bullet list items
- Content in callouts
```

### STEP 2B: Count Highlight Checkboxes (MODE B, Zotero notes)

```python
# Count checkboxes in the annotation sections only
sections:
- ## Annotations
- # Notes/Comments🖤
- # References/Quotes🔗
- # Definitions🟠

count:
- Unticked: lines matching "- [ ]" (also inside callouts, i.e. "> - [ ]")
- Ticked:   lines matching "- [x]" or "- [X]" (also inside callouts)

exclude:
- Any checkbox line containing #task (these are to-dos, not highlights)
- Checkboxes under #### Todo

percentage = ticked / (ticked + unticked) * 100
If there are 0 checkboxes in total → Status 🟥 and report "No highlights found"
```

### STEP 3: Calculate Appropriate Status

**MODE A: Word Count Tiers**
```
< 50 words     → 🟥 Stub
50-99 words    → 🟧 Seedling
100-200 words  → 🟨 Fern
> 200 words    → 🟩 Tree
```

**MODE B: Highlight Progress Tiers**
```
0% ticked      → 🟥 Read, highlights imported
1-49% ticked   → 🟧 Started processing
50-99% ticked  → 🟨 Mostly processed
100% ticked    → 🟩 Fully processed
```

### STEP 4: Check if Update Needed

```
If current Status matches the calculated tier:
  → Report "Status is correct"
  → Exit

If Status doesn't match:
  → Proceed to update
```

### STEP 5: Update YAML Frontmatter

```yaml
---
Status: {new emoji}
---
```

Use multi_replace_string_in_file to change only the Status line.

### STEP 6: Log Change (if updated)

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /update-status

**File:** [[{Note}]]
**Action:** Updated Status emoji based on {word count | highlight progress}
**Measure:** {X} words | {done}/{total} highlights ({percent}%)
**Status Update:** {Old emoji} → {New emoji}
```

### STEP 7: Report to User

```
✅ [[{Note}]] Status updated

Measure: {X} words | {done}/{total} highlights ({percent}%)
Status: {Old emoji} → {New emoji}
Tier: {Seedling | Fern | Tree} or {Started | Mostly processed | Fully processed}
```

---

## Special Rules

### Rule 1: Count Words, Not Lines (MODE A)
```
Lines can be deceptive (short vs long)
Word count is more accurate measure
```

### Rule 2: Preserve Other YAML
```
Only change Status: field
Don't modify Date, Link, aliases, tags, Uplink, citekey, Authors, Summary, etc.
```

### Rule 3: Round Thresholds (MODE A)
```
49 words → 🟥
50 words → 🟧
99 words → 🟧
100 words → 🟨
200 words → 🟨
201 words → 🟩
```

### Rule 4: Zotero Notes Never Use Word Count (MODE B)
```
Paper notes are long from import (highlights + summary),
so word count would always give 🟩.
Always use highlight progress for notes in 4. Individual Source/Zotero/.
Round thresholds:
0/12 → 🟥
1/12 (8%) → 🟧
5/12 (42%) → 🟧
6/12 (50%) → 🟨
11/12 (92%) → 🟨
12/12 → 🟩
```

---

## BULK MODE: `/update-status Zotero`

Updates every paper note in one go.

### B1: Collect Notes
```
List all .md files in 4. Individual Source/Zotero/
Skip files with Source: other than Zotero (if present)
```

### B2: Calculate Each Note
```
For each note, run STEP 2B and STEP 3 (MODE B)
Record: note name, done/total, percent, old Status, new Status
```

### B3: Show Preview and Wait for Approval
```
Show only notes whose Status would change:

| Note | Highlights | Old | New |
|------|-----------|-----|-----|
| [[Zot - ...]] | 7/12 (58%) | 🟧 | 🟨 |
| [[Zot - ...]] | 12/12 (100%) | 🟨 | 🟩 |

Also report: "{N} notes already correct, no change"
Do NOT write anything until the user approves.
```

### B4: Apply and Log
```
After approval:
  → Update only the Status line in each changed note (STEP 5)
  → Write ONE combined entry to toolkit/automation-log.md:

## {YYYY-MM-DD HH:MM} - /update-status Zotero
**Action:** Bulk Status update from highlight progress
**Changed:** {N} notes
- [[Zot - ...]]: 🟧 → 🟨 (7/12)
- [[Zot - ...]]: 🟨 → 🟩 (12/12)
```

---

## Example Usage

**User types:** `/update-status` (while viewing a regular note with 340 words)

```
✅ [[Permafrost]] Status updated

Measure: 340 words
Status: 🟨 → 🟩
Tier: Tree
```

**User types:** `/update-status` (while viewing a Zotero paper note with 7 of 12 highlights ticked)

```
✅ [[Zot - Liljedahl Anna - Pan-Arctic ice-wedge degradation]] Status updated

Measure: 7/12 highlights (58%)
Status: 🟧 → 🟨
Tier: Mostly processed
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for vault conventions.
