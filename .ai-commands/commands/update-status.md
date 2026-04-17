# /update-status Command

**Trigger:** `/update-status`  
**Purpose:** Recalculate Status emoji based on current word count  
**Tools:** `read`, `edit`  
**References:** `../vault-context.md`

---

## Description

This command counts words in the current note (excluding YAML and headers) and updates the Status emoji in frontmatter to match the shared vault tier rules.

---

## Instructions

### STEP 1: Read Current Note

```
Read the entire note
Extract current Status emoji from YAML
```

### STEP 2: Count Words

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

### STEP 3: Calculate Appropriate Status

**Word Count Tiers:**
```
< 50 words     → 🟥 Stub
50-99 words    → 🟧 Seedling
100-200 words  → 🟨 Fern
> 200 words    → 🟩 Tree
```

### STEP 4: Check if Update Needed

```
If current Status matches word count tier:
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
**Action:** Updated Status emoji based on word count
**Word count:** {X} words
**Status Update:** {Old emoji} → {New emoji}
```

### STEP 7: Report to User

```
✅ [[{Note}]] Status updated

Word count: {X} words
Status: {Old emoji} → {New emoji}
Tier: {Seedling | Fern | Tree}
```

---

## Special Rules

### Rule 1: Count Words, Not Lines
```
Lines can be deceptive (short vs long)
Word count is more accurate measure
```

### Rule 2: Preserve Other YAML
```
Only change Status: field
Don't modify Date, Link, aliases, tags, Uplink, etc.
```

### Rule 3: Round Thresholds
```
49 words → 🟥
50 words → 🟧
99 words → 🟧
100 words → 🟨
200 words → 🟨
201 words → 🟩
```

---

## Example Usage

**User types:** `/update-status` (while viewing note with 156 words)

**Assistant responds:**
```
✅ [[Permafrost]] Status updated

Word count: 340 words
Status: 🟨 → 🟩
Tier: Tree
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for vault conventions.
