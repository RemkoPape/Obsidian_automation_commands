# /materialize-stale-links Command

**Trigger:** `/materialize-stale-links`  
**Purpose:** Create missing notes for unresolved wikilinks that appear stale, using backlink context only  
**Tools:** `read`, `grep_search`, `file_search`, `edit`  
**References:** `../vault-context.md`, `3. Permanent notes/Zettelkasten/new concept template.md`

---

## Description

This command scans a chosen scope for unresolved wikilinks, identifies those that appear old enough to have been intentionally left unresolved, and proposes creating new atomic notes from **backlink context only**.

It is designed for cases where a link was added months ago, the note was never created, and the surrounding notes now contain enough context to bootstrap a useful stub.

---

## Default Heuristic

Treat a missing link as **stale** when:
- the backlinking note has a frontmatter `Date` at least **90 days old**, or
- if no usable `Date` exists, the backlinking file appears older than roughly 90 days by available metadata/context.

If the user specifies a different threshold, use that instead.

---

## Instructions

### STEP 1: Read shared context
```text
Read: .ai-commands/vault-context.md
Read: 3. Permanent notes/Zettelkasten/new concept template.md
```

### STEP 2: Define scan scope
Default scope:
- `3. Permanent notes/Zettelkasten/`

Optional broader scopes only if user asks:
- MOC folders
- Project notes

### STEP 3: Find unresolved wikilinks
Search markdown files in scope for `[[wikilinks]]` and build a candidate list.

A candidate is unresolved when:
- there is no existing markdown note matching that title
- it is not clearly just an alias/display form of an existing note
- it is not a private/protected topic blocked by `vault-context.md`

Ignore:
- links to headings only
- embeds/images
- obvious typos unless user wants typo cleanup
- calendar/private targets

### STEP 4: Estimate staleness
For each unresolved candidate:
- collect all backlinking notes
- inspect backlink note `Date` if present
- use the oldest solid evidence available
- mark candidate as stale if backlink evidence is at least 90 days old

### STEP 5: Gather backlink context only
For each stale unresolved link:
- extract 1-5 short surrounding snippets from backlink notes
- identify repeated phrases, definitions, mechanisms, or roles
- extract the likely core meaning of the term ("what this topic is")
- summarize only what is actually implied by those linked-note snippets

Do **not**:
- web, or outside knowledge for this command
- invent missing facts
- overstate certainty beyond the backlink evidence

### STEP 6: Present preview before creating notes
Use this format:

```text
🧭 Stale unresolved links found: {N}

1. [[Missing Note]]
   - Backlinks: {N}
   - Oldest evidence: {date or estimate}
   - Likely topic: {one-line summary from backlink context}

2. [[Missing Note 2]]
   - Backlinks: {N}
   - Oldest evidence: {date or estimate}
   - Likely topic: {summary}
```

Then ask which ones to create.

### STEP 7: Create selected notes
For each approved note:
- use `3. Permanent notes/Zettelkasten/new concept template.md`
- place the file in `3. Permanent notes/Zettelkasten/`
- keep it short and atomic
- set `Status` based on created word count
- add `Uplink` only if clearly supported by backlink context

### STEP 8: Fill content from linked-note evidence only
Allowed content sections:
- opening definition paragraph describing what the topic is
- one short mechanism/behavior paragraph when evidence supports it
- `### Related notes` section listing key linked notes
- brief `### Context` section if needed
- final template tail block at the end of the note in this order:

   - `**Similar**:`
   - `**Opposite**:`
   - `**Future**:`
   - `**Reference**:`

Good wording style:
- "[[X]] is ..."
- "[[X]] functions as ..."
- "[[X]] is associated with ..."

### STEP 9: Add reciprocal links only when appropriate
If a backlink note mentions the concept in plain text but not as a wikilink, optionally convert the first meaningful mention after approval.
Do not aggressively rewrite many files in one pass unless the user asks.

### STEP 10: Log changes
Append to `toolkit/automation-log.md` with:
- created note names
- backlink count used
- stale threshold used
- note that content came from backlinks only

---

## Rules

### Rule 1: Backlinks only means backlinks only
Do not enrich these auto-created notes from external sources during creation.
If the user later wants fuller notes, they can run `/enrich-note` or `/cite-sources` afterward.

### Rule 2: Prefer preview-first behavior
Never auto-create many notes without previewing candidates first.

### Rule 3: Keep generated notes modest
These should usually be starter notes, not polished reference notes.
Target: 80-160 words when backlink evidence supports a meaningful definition.

### Rule 4: Avoid false positives
Do not create notes for:
- likely typos
- temporary project placeholders
- highly private topics
- heading-only links

### Rule 5: Explain uncertainty
If backlink evidence is thin, say so explicitly in the note.

### Rule 6: Keep reference tail last
 `**Similar**`, `**Opposite**`, `**Future**` and `**Reference**`, must always be the last part of the note.

---

## Example Usage

**User types:** `/materialize-stale-links`

**Assistant responds:**
```text
🧭 Stale unresolved links found: 3

1. [[Permafrost carbon hotspot]]
   - Backlinks: 4
   - Oldest evidence: 2025-09-10
   - Likely topic: localized areas of rapid carbon release during thaw

2. [[Cryoturbation front]]
   - Backlinks: 2
   - Oldest evidence: 2025-08-22
   - Likely topic: boundary zone affected by freeze-thaw soil mixing

3. [[Palsa collapse sequence]]
   - Backlinks: 3
   - Oldest evidence: 2025-07-03
   - Likely topic: progression from palsa degradation to ponding/thermokarst

Which should I create?
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for safety, privacy, note length, and status rules.
