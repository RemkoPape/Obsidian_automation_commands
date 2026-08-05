# AI Commands System

This folder contains the AI-agnostic command system for your **Life** vault (Personal Knowledge Management using Zettelkasten methodology).

## Purpose
These markdown files act as reusable command recipes that can be followed by any AI assistant (regardless of provider or model). Each command includes:
- Clear preconditions and constraints
- Step-by-step procedures
- Vault-specific rules and safety guidelines
- Logging requirements

## Structure
```text
.ai-commands/
├── README.md             # This file
├── vault-context.md      # Complete vault rules, philosophy, and conventions
├── commands/             # Individual slash-command recipes
├── skills/               # Reusable AI reference workflows
└── agents/               # Specialist agent definitions (future expansion)
```

## Skills
- `skills/obsidian-system-at-a-glance.md` — One-glance operational reference for Obsidian Markdown, Bases, Canvas, source labels, lecture title conventions, and vault-specific constraints
- `skills/course-link-aggregation-reference.md` — Reference for extracting and ranking course outgoing inline wikilinks

## Available Commands

### Atomic Note Enrichment
- **`/enrich-note`** — Add relevant linked content or missing context to Zettelkasten notes while respecting atomicity constraints
- **`/condense-note`** — Remove redundancy and restructure lengthy notes into more scannable formats

### Note Discovery & Linking
- **`/find-related`** — Locate related notes in the vault using semantic or tag-based search
- **`/link-existing`** — Create wikilinks to existing notes instead of duplicating content
- **`/materialize-stale-links`** — Convert broken wikilinks to working ones or identify orphaned references
- **`/aggregate-course-links`** — Aggregate outgoing inline wikilinks from a course and associated notes into one ranked note

### Maintenance & Status
- **`/cite-sources`** — Ensure new factual content is properly cited to Zotero or Lectures
- **`/update-readmes`** — Update README-style vault documentation so it matches current structure and content
- **`/update-status`** — Update Zettelkasten note status (🟥 stub, 🟧 seedling, 🟨 fern, 🟩 completed)

## Core Principles
1. **Atomic notes**: Keep notes focused on single concepts (ideal: 50–80 lines)
2. **Link-first**: Prefer wikilinks to existing notes over duplicating content
3. **Source-backed**: New factual claims must cite [[Zotero]] or [[Lectures]]
4. **Scannability**: Notes should remain readable in one viewport
5. **Logging**: All real edits must be logged to `toolkit/automation-log.md`
6. **Vault frontmatter**: Preserve `Date`, `Link`, `aliases`, `tags`, `Status`, and `Uplink` exactly as they appear in concept notes
7. **Privacy**: Never expose content from Settings, Calendar, or sensitive personal data

## Getting Started
1. Refer to [`vault-context.md`](vault-context.md) for complete vault rules and philosophy
2. Open a command file from `commands/` to understand its workflow
3. Provide context (note title, section, or challenge) when invoking a command
4. Check `toolkit/automation-log.md` to review automated changes

## Quick Links
- **Status system:** See `vault-context.md` § Status System
- **Enrichment rules:** See `vault-context.md` § Atomic Note Rules
- **Source labels and filename patterns:** See `vault-context.md` § Source note labels and filename patterns
- **Lecture capture flow:** See `vault-context.md` § Source note labels and filename patterns
- **Privacy/safety rules:** See `vault-context.md` § Safety and Privacy Rules
- **Obsidian system reference:** `skills/obsidian-system-at-a-glance.md`
- **Change log:** `toolkit/automation-log.md`
