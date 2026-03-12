# /cite-sources Command

**Trigger:** `/cite-sources`  
**Purpose:** Add or repair citations for unsupported claims in the current note  
**Tools:** `read`, `grep_search`, `file_search`, `edit`  
**References:** `../vault-context.md`

---

## Description

This command identifies factual claims in the current note that lack citations, searches Zotero and Lecture notes for supporting evidence, and proposes properly formatted footnotes.

---

## Instructions

### STEP 1: Read context and note
```text
Read: .ai-commands/vault-context.md
Read the current note
```

### STEP 2: Check note readiness
- If the note is nearly empty, do not force citations
- If there are no factual claims, report that no citations are needed
- Preserve all existing citations and numbering where possible

### STEP 3: Identify uncited claims
Look for:
- statistics
- definitions
- causal statements
- claims about distribution, function, extent, timing, or impact

Do not cite:
- headings
- reflection prompts
- obvious internal navigation text

### STEP 4: Search sources
Search in:
- `4. Individual Source/Zotero/*.md`
- `4. Individual Source/Lectures/*.md`

Use topic keywords from the note and gather the best 1-3 source matches.

### STEP 5: Present proposed citations
Use this format:

```text
📚 Uncited claims found: {N}

1. "{claim excerpt}"
   → Suggested source: [[Source|Label]]

2. "{claim excerpt}"
   → Suggested source: [[Source|Label]]
```

### STEP 6: Apply citations after approval
- Add footnote markers at the end of the relevant sentence
- Add footnote definitions at the bottom
- Keep formatting compact and valid markdown

### STEP 7: Log the change
Append a concise entry to `toolkit/automation-log.md`.

---

## Rules
- Never invent a source
- Never cite a claim if the source does not support it
- Prefer Zotero source notes first, then lecture notes
- If a note is empty, recommend `/enrich-note` instead

---

**Reference:** Follow `.ai-commands/vault-context.md` for safety, note length, and citation rules.
