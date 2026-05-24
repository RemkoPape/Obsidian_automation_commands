# /update-readmes Command

**Trigger:** `/update-readmes`  
**Purpose:** Update README-style overview files so they match the current vault structure and content  
**Tools:** `read`, `list_dir`, `file_search`, `grep_search`, `edit`  
**References:** `../vault-context.md`, `../README.md`

---

## Description

This command scans the vault for README-style documentation and updates it to reflect the current folder structure, key index notes, and relevant navigation details. It is meant for vault-maintenance notes such as the root `README.md`, `.ai-commands/README.md`, and other explicit README/overview files that summarize the vault.

---

## Instructions

### STEP 1: Read Vault Context and Existing README Files

```text
Read: .ai-commands/vault-context.md
Read: .ai-commands/README.md
Read any target README-style files in the vault
```

Understand the vault structure, privacy constraints, folder conventions, and the existing documentation voice before making any changes.

### STEP 2: Inventory README Targets and Vault Structure

```bash
# Find README-style files
file_search: "**/README.md"
file_search: "**/readme.md"
file_search: "**/*README*.md"

# Inspect the current vault structure
list_dir the relevant parent folders
```

Build a short inventory of:
- README-style files that should be updated
- top-level folders and important subfolders they document
- any index notes or folder notes that should be reflected in the text

### STEP 3: Compare Documentation to Current Vault Content

Check whether the README files are still accurate about:
- folder names and hierarchy
- major note collections and hubs
- navigation links and hub notes
- automation or workflow references
- file counts or broad content summaries, if the README uses them

Do not guess at content inside private or sensitive folders.

### STEP 4: Decide What Needs Updating

Update only factual documentation drift, such as:
- renamed folders
- new or removed top-level sections
- changed hub notes or index files
- outdated workflow descriptions
- obsolete counts, labels, or examples

Preserve the existing style, tone, and level of detail unless the user asked for a rewrite.

### STEP 5: Apply Minimal Edits

```text
Use apply_patch to make the smallest possible changes.
Preserve formatting, headings, and existing links where they are still valid.
```

Rules:
- Keep the README voice consistent with the surrounding file
- Do not expand into unrelated documentation cleanup
- Do not rewrite private calendar content or sensitive settings references
- If a README already matches the vault, leave it unchanged

### STEP 6: Log the Change

```markdown
Append to: toolkit/automation-log.md

## {YYYY-MM-DD HH:MM} - /update-readmes

**Files:** [[{README 1}]], [[{README 2}]]
**Action:** Updated README-style vault documentation to match current content
**Changes:**
- {Change 1}
- {Change 2}
**Scope:** {folders or docs verified}
```

### STEP 7: Report Back

```text
✅ Updated README-style files

Files changed:
- {README 1}
- {README 2}

What changed:
- {brief summary}
```

---

## Special Rules

### Rule 1: Documentation Must Match Reality
```
If the vault structure changed, update the README.
If the README is already accurate, do not rewrite it for style alone.
```

### Rule 2: Prefer Structural Facts Over Narration
```
Document folders, hub notes, and workflows.
Avoid long prose summaries unless the README already uses them.
```

### Rule 3: Respect Privacy Boundaries
```
Do not inspect or summarize sensitive content from private folders.
Only document the structure and safe metadata.
```

### Rule 4: Keep Scope Narrow
```
Only update README-style files that are meant to describe the vault.
Do not touch unrelated note content while doing documentation maintenance.
```

---

## Example Usage

**User types:** `/update-readmes`

**Assistant responds:**
```text
✅ Updated README-style files

Files changed:
- README.md
- .ai-commands/README.md

What changed:
- Refreshed folder descriptions to match current vault structure
- Added/removed references to match existing hub notes
- Kept formatting and voice consistent with each file
```

---

**Reference:** Follow `.ai-commands/vault-context.md` for vault conventions and privacy rules.
