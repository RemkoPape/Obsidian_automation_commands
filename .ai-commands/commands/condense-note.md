# /condense-note Command

**Trigger:** `/condense-note`  
**Purpose:** Reduce verbose notes to atomic size (50-60 lines target, 80 max)  
**Tools:** `read`, `edit`  
**References:** `../vault-context.md`, `3. Permanent notes/Zettelkasten/new concept template.md`

---

## Description

This command condenses notes that have grown too long by:
1. Removing redundant explanations and verbose subsections
2. Converting bullet lists to concise paragraphs
3. Extracting tangential content for potential sub-notes
4. Maintaining all essential facts and citations
5. Preserving atomic note structure

**Target:** 50-60 lines (optimal), 80 lines (maximum)

---

## Instructions

### STEP 1: Read AI Workspace Context and Template
```
Read: .ai-commands/vault-context.md
Read: 3. Permanent notes/Zettelkasten/new concept template.md
```
Understand what an atomic note should look like.

### STEP 2: Analyze Current Note

```
Read the current note completely
Count substantial lines (excluding YAML, empty lines)
Identify:
- Core concept (what is this note fundamentally about?)
- Essential facts (must-keep information)
- Redundant sections (verbose explanations, examples)
- Tangential topics (could become separate notes)
- Citation count and quality
```

### STEP 3: Plan Condensation Strategy

**Present analysis to user:**

```
📊 Current note: [[{Note Name}]]
- Current length: {X} lines
- Target length: 50-60 lines
- Reduction needed: ~{Y} lines

🔍 Analysis:
Essential content:
- {Main concept definition}
- {Key fact 1}
- {Key fact 2}
- {N} citations to preserve

Verbose sections to condense:
1. {Section name} - {current lines} → {target lines}
2. {Section name} - {current lines} → {target lines}

Potential sub-note topics:
- "{Tangential Topic 1}" → [[{Note} - {Topic}]]
- "{Tangential Topic 2}" → [[{Note} - {Topic}]]

💡 Condensation strategy:
1. Merge {section} into single paragraph
2. Remove redundant explanation in {section}
3. Convert {X}-item bullet list to 2-3 sentence summary
4. Extract {topic} content for separate sub-note (optional)

Estimated final length: {Z} lines

Proceed with condensation?
```

### STEP 4: Wait for User Approval

User can:
- "yes" → Proceed with full condensation
- "but keep [section]" → Adjust strategy
- "extract [topic] to sub-note" → Create new note for tangential content
- "show me [section] before/after" → Preview specific change

### STEP 5: Condense the Note

**Apply changes using multi_replace_string_in_file:**

#### Condensation Techniques:

**A. Merge verbose bullet lists**
```markdown
Before:
- Point 1 with detailed explanation here
- Point 2 with even more explanation  
- Point 3 continuing the explanation
- Point 4 with redundancy

After:
Brief paragraph covering points 1-4 concisely while preserving key facts.
```

**B. Remove redundant subsections**
```markdown
Before:
### Definition
Long explanation...

### What is X?
Redundant explanation of same concept...

### X explained
Yet another explanation...

After:
### Definition
Concise 2-3 sentence explanation with essential facts.
```

**C. Consolidate related paragraphs**
```markdown
Before:
Multiple paragraphs saying similar things with different wording.

After:
Single paragraph with combined essential information.
```

**D. Preserve core structure**
```markdown
Always keep:
- YAML frontmatter (all properties)
- Main ## [[Concept]] heading
- Essential ### subsection headers
- All [^n] citations
- Reflections section (condense if needed)
```

### STEP 6: Update Status Emoji

**Recalculate based on final word count:**
```
Count words (excluding YAML, headers):
- < 50 words → 🟥
- 50-99 words → 🟧
- 100-200 words → 🟨
- > 200 words → 🟩
```

### STEP 7: Extract Sub-Notes (Optional)

**If user requested or tangential content > 200 words:**

```markdown
Create: 3. Permanent notes/Zettelkasten/{Parent Note} - {Topic}.md

---
aliases:
Date: {current date}
Link:
tags:
  - PermanentNotes📝
  - ZettleNotes🗄️
Status: 🟧
Uplink:
  - "[[{Parent Note}]]"
---

## [[{Parent Note} - {Topic}]].
{Extracted content with proper structure}

{Citations from parent note}
---

Then add to parent note:
For more on {topic}, see [[{Parent Note} - {Topic}]].
```

### STEP 8: Update Automation Log

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /condense-note

**File:** [[{Note Name}]]
**Action:** Condensed verbose note to atomic size
**Changes:**
- Reduced from {X} lines to {Y} lines
- Merged "{section}" bullet list into paragraph
- Removed redundant "{section}" subsection
- Preserved all {N} citations
- {Created sub-note [[{Sub-note}]]} (if applicable)
**Status Update:** {Old emoji} → {New emoji}
**Line count:** {X} → {Y} lines
```

### STEP 9: Report to User

```
✅ Condensed [[{Note}]]

Summary:
- Before: {X} lines
- After: {Y} lines  
- Reduction: {Z} lines ({%})
- Status: {new emoji}
- Citations preserved: {N}
- Sub-notes created: {N} (if any)

The note now follows atomic note principle while retaining all essential information.
```

---

## Condensation Rules

### Rule 1: Never Remove Essential Content
```
✅ Keep: Core definitions, key facts, unique insights, citations
❌ Remove: Redundancy, verbose examples, tangential topics
```

### Rule 2: Preserve Information Density
```
Don't just delete content - compress it
- Bullet lists → Concise paragraphs
- Multiple similar sentences → Single precise sentence
- Long examples → Brief mention with citation
```

### Rule 3: Maintain Readability
```
After condensation, note should be:
- Scannable in one screen view
- Clear concept definition
- Essential facts only
- Proper structure maintained
```

### Rule 4: Citation Integrity
```
Every citation must remain:
- Update footnote numbers if reordering
- Keep all [^n]: [[Source]] references
- Don't orphan citations (text referencing them stays)
```

### Rule 5: YAML Completeness
```
Keep all YAML properties:
- aliases
- Date (don't update)
- Link
- tags (all of them)
- Status (update based on final word count)
- Uplink (preserve)
```

### Rule 6: Section Headers
```
Keep essential headers:
✅ ## [[Main Concept]]
✅ ### Key Subsection
❌ #### Over-specific sub-sub-sections
```

---

## Example Condensation

**Before: 99 lines**
```markdown
## [[Ectomycorrhiza fungi]].
Ectomycorrhizal (EcM) fungi form mutualistic associations with plant roots...

### Characteristics
EcM fungi have numerous species. In fact, there are about 20,000 species...

The nutrition aspect is also important. These fungi can acquire nutrients...

Another key characteristic is their relationship with trees...

### Distribution  
In terms of distribution, EcM fungi are widespread...

They make up only 2% of fungal species...

However, they are associated with 60% of tree stems...

This is quite remarkable when you consider...

[... continues with verbose subsections ...]
```

**After: 62 lines**
```markdown
## [[Ectomycorrhiza fungi]].
Ectomycorrhizal (EcM) fungi form mutualistic associations outside plant roots, comprising ~20,000 species that facilitate 80% of tree nitrogen uptake despite representing only 2% of fungal diversity[^1]. They associate with 60% of global tree stems through mantle and Hartig net structures[^2].

### Distribution
EcM fungi dominate boreal and temperate forests, with highest density in coniferous ecosystems. Despite low species diversity (2%), they form 60% of tree associations globally[^1].

### Function
Moderate saprotrophic capabilities allow degradation of organic matter using oxidative enzymes targeting lignin and cellulose. They mobilize nitrogen from organic compounds and facilitate plant phosphorus uptake[^5].

[... concise remaining sections ...]
```

**Result:**
- 99 → 62 lines (37% reduction)
- All facts preserved
- 10 citations maintained
- More scannable structure

---

## Common Patterns

### Pattern 1: Verbose bullet lists
**Trigger:** Lists with >6 items or detailed explanations per item  
**Solution:** Convert to 1-2 concise paragraphs with [^n] citations

### Pattern 2: Redundant subsections
**Trigger:** Multiple headers saying similar things  
**Solution:** Merge into single comprehensive section

### Pattern 3: Encyclopedic detail
**Trigger:** >10 lines explaining single concept  
**Solution:** Compress to 2-4 lines, suggest creating detailed sub-note

### Pattern 4: Tangential topics
**Trigger:** Content not directly related to main concept  
**Solution:** Extract to separate note, add wikilink in parent

### Pattern 5: Example overload
**Trigger:** Multiple detailed examples (>5 lines each)  
**Solution:** Mention briefly or move to sub-note "[[{Note} - Examples]]"

---

## When NOT to Condense

**Don't condense if:**
```
1. Note is < 80 lines and already atomic
2. All content is essential and non-redundant
3. Note is index/MOC (different purpose)
4. Note is source material (Zotero, Lectures)  
5. User explicitly wants comprehensive reference note
```

**Instead suggest:**
- Note is already optimal length
- Consider splitting into multiple atomic notes
- Use as reference hub with links to detailed sub-notes

---

## Error Handling

**If note is already concise:**
```
✅ [[{Note}]] is already optimal length ({X} lines).
No condensation needed. The note follows atomic principles.
```

**If condensation would remove too much:**
```
⚠️ This note has {X} distinct concepts.
Instead of condensing, recommend splitting into:
- [[{Note} - {Topic 1}]]
- [[{Note} - {Topic 2}]]  
- [[{Note} - {Topic 3}]]

Each can be 50-60 lines covering one concept in depth.
Proceed with split instead?
```

**If note lacks structure:**
```
⚠️ Note needs restructuring before condensation.
Issues found:
- {Missing sections}
- {Disorganized content}

Recommend: Run /fix-structure first, then condense.
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for atomic note principles and safety rules.
