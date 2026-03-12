# AI Commands System

This folder contains the AI-agnostic command system for your vault.

## Purpose
These markdown files act as reusable command recipes that can be followed by whichever AI assistant you are currently using.

## Structure
```text
.ai-commands/
├── vault-context.md      # Shared vault rules and conventions
├── commands/             # Slash-command recipes
├── skills/               # Reusable multi-step workflows
└── agents/               # Space for future specialist agents
```

## Primary Commands
- `/enrich-note`
- `/condense-note`
- `/find-related`
- `/update-status`
- `/cite-sources`
- `/link-existing`
- `/materialize-stale-links`

## Core Rules
- Prefer links over duplicated content
- Keep notes atomic
- Cite new factual content
- Respect privacy and secret-bearing file exclusions
- Log real edits to `toolkit/automation-log.md`

## Main Context File
See `vault-context.md` for the vault-wide rules.
