# Copilot Instructions for Life Vault

## Startup Context
- This repository is an Obsidian knowledge vault with an AI-agnostic command system in `.ai-commands/`.
- On each new chat/session in this workspace, read these files first for operational context:
  1. `.ai-commands/README.md`
  2. `.ai-commands/vault-context.md`
- Treat these two files as the source of truth for workflows, constraints, and safety rules.

## Primary Purpose
- Support Zettelkasten-style note workflows in the `Life` vault.
- Use command patterns defined in `.ai-commands/commands/` and align behavior with `.ai-commands/vault-context.md`.

## Core Working Rules
- Preserve atomic notes: one concept per note; avoid unnecessary expansion.
- Prefer linking existing notes over duplicating content.
- Keep edits minimal and scoped to the user request.
- For factual additions, require or preserve citations to Zotero/Lectures notes.
- Log actual note edits to `toolkit/automation-log.md` when a command workflow requires logging.

## Vault Paths and Conventions
- Primary atomic note location: `3. Permanent notes/Zettelkasten/`.
- Source note locations include:
  - `4. Individual Source/Zotero/`
  - `4. Individual Source/Lectures/`
- Respect exact folder names and spacing in paths.

## Privacy and Safety Boundaries
- Do not expose or quote secrets, credentials, or key material.
- Do not analyze personal calendar contents under `5. Calendar/`.
- Do not expose sensitive personal-identifying content.
- You may reference file/folder names and structural guidance without revealing private content.

## Command/Status Defaults
- Use PowerShell commands when terminal actions are needed.
- For file status checks, prefer targeted git commands for specific files.
- Resolve the exact note path before making edits when users provide title-only note names.

## Instruction Priority
- If there is any conflict, follow explicit user instructions first, then this file, then inferred defaults. 


