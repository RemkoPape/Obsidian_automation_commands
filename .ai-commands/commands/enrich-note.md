# /enrich-note Command

**Trigger:** `/enrich-note`  
**Purpose:** Intelligently enrich a Zettelkasten note following atomic note principles  
**Tools:** `read`, `edit`, `grep_search`, `file_search`  
**References:** `../vault-context.md`, `3. Permanent notes/Zettelkasten/new concept template.md`

---

## Description

This command enriches the currently open note by:
1. Checking if note length is appropriate for inline enrichment
2. Searching vault for existing related notes to link
3. Either adding concise inline content OR proposing separate sub-notes
4. Always maintaining atomic note principle (50-60 lines target, 80 max)

---

## Instructions

### STEP 1: Read the AI Workspace Context File
```
Read: .ai-commands/vault-context.md
```
Understand vault conventions, folder structure, citation format, and enrichment rules.

### STEP 2: Analyze Current Note
```
Read the current note
Count substantial lines (exclude YAML frontmatter, headers, empty lines)
Check current Status emoji
Identify topic and domain
```

**Decision Point:**
- If < 50 lines → Proceed with inline enrichment (max 3 additions)
- If 50-80 lines → Search for existing notes to link instead
- If > 80 lines → Propose condensing or creating sub-notes only

### STEP 3: Search Vault for Existing Related Notes

**Priority: Link First, Add Content Second**

```bash
# Search Zettelkasten folder for related concepts
grep_search pattern: "{main_topic}|{related_keywords}" 
            in: "3. Permanent notes/Zettelkasten/*.md"

# Search for topic-specific notes
file_search pattern: "*{related_term}*.md"
            in: "3. Permanent notes/Zettelkasten/"
```

**If related notes found:**
- Propose adding wikilinks to existing notes
- Show where links should be added in current note
- Do NOT duplicate content that exists elsewhere

**If no related notes found:**
- Proceed to Step 4 for content enrichment

### STEP 4: Search Source Materials (Only if < 50 lines)

```bash
# Search Zotero papers
grep_search pattern: "{topic_keywords}"
            in: "4. Individual Source/Zotero/*.md"

# Search lecture notes  
grep_search pattern: "{topic_keywords}"
            in: "4. Individual Source/Lectures/*.md"
```

Identify 1-3 relevant excerpts that:
- Add new information not already in note
- Are directly relevant to note's concept
- Can be cited with proper footnotes

### STEP 5: Present Recommendations

**Format your response like this:**

```
📊 Current note analysis:
- Length: {X} lines (Target: 50-60, Max: 80)
- Current status: {emoji}
- Assessment: {Within limits | At threshold | Needs condensing}

🔗 Existing related notes found:
1. [[Related Note 1]] - {brief description}
2. [[Related Note 2]] - {brief description}

💡 Enrichment recommendations:

Option A: Add links to existing notes
- Add [[Note]] to line {X} after "{context}"
- Add [[Note]] in new "See also:" section at bottom

Option B: Add 1-3 inline suggestions (only if < 50 lines)
1. {Brief suggestion with [^n] citation}
2. {Brief suggestion with [^n] citation}
3. {Brief suggestion with [^n] citation}

Option C: Create separate sub-notes (if ≥ 50 lines)
- Proposed: "[[{Note} - {Theme}]]"
- Content: {preview}

Which option would you like me to apply?
```

### STEP 6: Wait for User Selection

User will choose:
- "Option A" → Add wikilinks only
- "Option B" → Add inline suggestions
- "Option C" → Create sub-note
- "1, 2" → Apply specific numbered suggestions
- Custom instruction

### STEP 7: Apply Changes

**Use multi_replace_string_in_file for all edits**

When adding content:
- Preserve all existing text
- Maintain markdown formatting
- Add proper footnotes [^n]: [[Source|Author Year]]
- Keep existing tags, uplinks, and Link field
- Update Status emoji if word count changes tier:
  - < 50 words → 🟥
  - 50-99 words → 🟧
  - 100-200 words → 🟨
  - > 200 words → 🟩

### STEP 8: Update Automation Log

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /enrich-note

**File:** [[{Note Name}]]
**Action:** {Added links | Added inline content | Proposed sub-note}
**Changes:**
- {Change 1}
- {Change 2}
**Status Update:** {Old emoji} → {New emoji} (if changed)
**Line count:** {X} → {Y}
```

### STEP 9: Report to User

```
✅ Enriched [[{Note}]]

Changes made:
- Added {N} wikilinks to existing notes
- Added {N} inline suggestions with citations
- Status: {emoji} ({X} lines)
- Logged to automation-log.md
```

---

## Special Rules

### Rule 1: Existing Notes Take Priority
```
If similar content exists in vault → Link to it
If content doesn't exist → Add concise summary
Never duplicate what's already documented elsewhere
```

### Rule 2: Respect Length Limits
```
< 50 lines: Safe to add 1-3 suggestions (150-200 words total)
50-80 lines: Add 1 suggestion MAX or just links
> 80 lines: Links only, propose condensing
```

### Rule 3: Citation Requirements
```
Every new fact requires a source:
[^n]: [[Zot_Author Year|Author Year]]
[^n]: [[LecNot Topic|Lecture ##]]

Never add unsourced claims
```

### Rule 4: Preserve Existing Structure
```
✅ Keep: All existing content, tags, uplinks, Link field, citations
❌ Don't: Rewrite, reorganize, remove, or "improve" existing text
```

### Rule 5: Word Count Tiers
```
Count words (excluding YAML, headers):
- < 50 words → 🟥
- 50-99 words → 🟧
- 100-200 words → 🟨
- > 200 words → 🟩
```

### Rule 6: User Override
```
If user explicitly says "add more" or "ignore length"
→ Acknowledge override
→ Warn about exceeding atomic note principle
→ Proceed with user's instruction
```

---

## Example Usage

**User types:** `/enrich-note` (while viewing Permafrost.md)

**Assistant responds:**
```
📊 Current note analysis:
- Length: 80 lines (At maximum threshold)
- Current status: 🟩
- Assessment: At max length - should not add inline content

🔗 Existing related notes found:
1. [[Carbon Cycle]] - Main carbon movement note
2. [[Greenhouse Gas Emissions]] - Mentions permafrost thaw
3. [[Boreal forest dieback]] - Ecosystem impacts
4. [[thaw slumps]] - Physical landforms

💡 Recommended action: Option A (Add Links)
- Add [[Carbon Cycle]] link in "Permafrost thaw" section
- Add [[Boreal forest dieback]] for ecosystem impacts
- No inline additions (note at max length)

Proceed with Option A?
```

**User replies:** "yes"

**Assistant applies changes, logs to automation-log.md, and confirms completion**

---

## Common Patterns

### Pattern 1: Short stub note (< 30 lines)
→ Search sources aggressively
→ Add 2-3 substantial suggestions
→ Upgrade Status from 🟥 to 🟧

### Pattern 2: Developing note (30-50 lines)
→ Add 1-2 targeted suggestions
→ Link to related notes
→ May upgrade to 🟨

### Pattern 3: Well-developed note (50-80 lines)
→ Links only, no new content
→ Suggest sub-notes for additional topics
→ Maintain current Status

### Pattern 4: Too long (> 80 lines)
→ Suggest running `/condense-note` first
→ Or propose splitting into atomic sub-notes
→ No enrichment until condensed

---

## Error Handling

**If no sources found:**
```
⚠️ No relevant sources found in Zotero or Lectures for this topic.
Options:
1. Add related vault notes as links instead
2. Mark as needing external research
3. Skip enrichment for now
```

**If note has YAML errors:**
```
⚠️ Note has invalid YAML frontmatter.
Fix required before enrichment:
- [List specific issues]
Shall I fix YAML first?
```

**If note exceeds 100 lines:**
```
⚠️ Note is {X} lines - far beyond atomic note target.
Recommend: Run /condense-note before enriching.
Or: Create [[{Note} - Subtopic]] notes to split content.
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for all vault conventions, citation formats, and safety rules.
