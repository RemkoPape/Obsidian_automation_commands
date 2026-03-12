# /link-existing Command

**Trigger:** `/link-existing`  
**Purpose:** Add missing wikilinks for concepts that already exist elsewhere in the vault  
**Tools:** `read`, `grep_search`, `file_search`, `edit`  
**References:** `../vault-context.md`

---

## Description

This command scans the current note for plain-text concepts that already exist as notes elsewhere in the vault and proposes concise wikilink additions.

---

## Instructions

### STEP 1: Read context and current note
```text
Read: .ai-commands/vault-context.md
Read the current note
```

### STEP 2: Identify candidate concepts
Find repeated or meaningful terms that:
- appear important to the note
- likely exist as separate notes
- are not already wikilinked

### STEP 3: Search the vault
Search primarily in `3. Permanent notes/Zettelkasten/` for matching note titles or strongly related notes.

### STEP 4: Present suggestions
Use this format:

```text
🔗 Candidate links found:
1. carbon cycle → [[Carbon Cycle]]
2. boreal forest → [[Boreal forest]]
3. thermokarst → [[Thermokarst]]
```

### STEP 5: Apply after approval
- Add only the most useful links
- Avoid overlinking every occurrence
- Usually link the first meaningful mention only

### STEP 6: Log edits
Append a short entry to `toolkit/automation-log.md`.

---

## Rules
- Do not create duplicate links for terms already linked
- Prefer exact title matches when possible
- Avoid linking generic words unless they are core concepts
- Respect note length and readability

---

**Reference:** Follow `.ai-commands/vault-context.md` for note quality and safety rules.
