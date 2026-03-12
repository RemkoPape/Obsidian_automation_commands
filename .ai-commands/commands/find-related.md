# /find-related Command

**Trigger:** `/find-related`  
**Purpose:** Discover connections in knowledge graph by finding related notes  
**Tools:** `grep_search`, `file_search`, `semantic_search`  
**References:** `../vault-context.md`

---

## Description

This command analyzes the current note and searches the entire Zettelkasten to find semantically related notes that could be linked for better knowledge graph connectivity.

---

## Instructions

### STEP 1: Analyze Current Note

```
Read the current note
Extract:
- Main topic/concept
- Domain (geoscience, ecology, climate, etc.)
- Key terms mentioned
- Existing wikilinks (to avoid duplicates)
```

### STEP 2: Search for Related Notes

**Use multiple search strategies:**

```bash
# Semantic search for conceptually related notes
semantic_search: "{main topic} {related concepts} {domain}"

# Grep search for keyword matches
grep_search pattern: "{topic}|{synonym1}|{synonym2}"
            in: "3. Permanent notes/Zettelkasten/*.md"

# File search for similar note names
file_search: "*{keyword}*.md" in Zettelkasten
```

### STEP 3: Categorize Connections

**Group found notes by relationship type:**

```
🔗 Direct relationships:
- [[Note]] - Same topic, different aspect
- [[Note]] - Process related to this concept

🌐 Upstream connections (broader concepts):
- [[Note]] - Parent category
- [[Note]] - Field this concept belongs to

🔬 Downstream connections (narrower concepts):
- [[Note]] - Specific example
- [[Note]] - Sub-process or component

🔄 Cross-domain connections:
- [[Note]] - Related concept in different field
- [[Note]] - Analogous process
```

### STEP 4: Present Findings

```
🔍 Related notes for [[{Current Note}]]:

Found {N} related notes:

Direct (same domain):
1. [[Note 1]] - {brief context}
2. [[Note 2]] - {brief context}

Broader concepts (uplinks):
3. [[Note 3]] - {context}

Narrower concepts:
4. [[Note 4]] - {context}

Cross-domain:
5. [[Note 5]] - {context}

💡 Recommended additions:
Option A: Add "See also:" section with top 3-5 links
Option B: Add specific links inline where relevant
Option C: Update Uplink field in YAML with [[Note 3]]

Which would you like?
```

### STEP 5: Apply Selected Additions

**Based on user choice:**

**Option A: See Also section**
```markdown
Add at bottom before Reflections:

### See Also
- [[Related Note 1]] - Description
- [[Related Note 2]] - Description
- [[Related Note 3]] - Description
```

**Option B: Inline links**
```markdown
Find appropriate context in note and add [[wikilinks]]
Example: "This process relates to [[Related Concept]]"
```

**Option C: Update Uplink**
```yaml
Uplink:
  - "[[Parent Concept]]"
  - "[[Broader Category]]"
```

### STEP 6: Log Changes

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /find-related

**File:** [[{Note}]]
**Action:** Added related note connections
**Changes:**
- Added {N} wikilinks to related notes
- {Updated Uplink field | Added See Also section}
- Connections: {list note names}
**Line count:** {X} → {Y}
```

### STEP 7: Report to User

```
✅ Connected [[{Note}]] to knowledge graph

Added connections:
- {N} direct relationships
- {N} upstream (broader) concepts
- {N} downstream (narrower) concepts

Review in graph view to see connections.
```

---

## Special Rules

### Rule 1: No Duplicate Links
```
Check existing [[wikilinks]] in note
Don't suggest links that already exist
```

### Rule 2: Relevance Threshold
```
Only suggest notes with clear connection
Explain WHY each note is related
```

### Rule 3: Respect Length Limits
```
Adding "See Also" section adds ~5-10 lines
Check current note length first
If note > 75 lines, suggest inline links only
```

### Rule 4: Bidirectional Thinking
```
When connecting [[Note A]] → [[Note B]]
Consider: Should [[Note B]] also link back to [[Note A]]?
Suggest reciprocal link if appropriate
```

---

## Example Usage

**User viewing:** [[Ectomycorrhiza fungi]]  
**User types:** `/find-related`

**Assistant responds:**
```
🔍 Related notes for [[Ectomycorrhiza fungi]]:

Found 8 related notes:

Direct (mycorrhizal relationships):
1. [[Arbuscular mycorrhiza fungi]] - Different mycorrhizal type
2. [[Ericoid mycorrhizal fungi]] - Another mycorrhizal variant
3. [[Mycorrhizal networks]] - Interconnected fungal systems

Broader concepts:
4. [[Soil biodiversity]] - Fungal role in soil health
5. [[Nutrient cycling]] - N and P mobilization context

Narrower concepts:
6. [[Hartig net]] - EcM structural component
7. [[Fungal enzymes]] - Oxidative capabilities

Cross-domain:
8. [[Boreal forest]] - Dominant EcM ecosystem

💡 Recommended: Add "See also:" section with notes 1-5

Proceed?
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for vault conventions.
