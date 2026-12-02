# Skills

Victor's personal AI agent skills.

Each top-level skill folder contains an installed skill. Its instructions live in `SKILL.md`.

## Setup

The top-level skill folders are the source. Each is symlinked into the skill directories of these agents:

- Codex: `~/.codex/skills`
- Copilot: `~/.copilot/skills`
- Gemini: `~/.gemini/skills`
- Claude Code: `~/.claude/skills`

## Variants

`variants/` holds alternate versions of existing skills for explicit selection during evaluation. Keep this directory outside the agents' skill symlinks.

## Skills

- `career-narrative-writer`: turns experience notes and systems work into interview answers, resumes, and promotion narratives.
- `coach-designer`: designs long-running AI coaches built on deliberate practice, feedback, and progress tracking.
- `conversation-designer`: creates and resumes ongoing inquiries with durable state, attributed hypotheses, and open threads.
- `diagram-creator`: builds deterministic SVG architecture, workflow, and systems diagrams.
- `downbeat`: starts Logic Pro projects, manages tracks, and edits MIDI notes with the `downbeat` command.
- `flashcards-designer`: creates and maintains Git-backed Markdown flashcard decks with stable IDs and source tracking. Syncs approved cards one way to Anki.
- `macos-icon-creator`: drafts macOS-style app icon SVGs from a brief.
- `opportunity-designer`: captures and evaluates possible improvements before delivery. Keeps evidence and decision rationale.
- `plain-english`: writes, edits, and summarizes text clearly and concisely.
- `recipe-formatter`: formats recipes in Victor's lowercase house style, with grouped ingredients and phased methods.
- `task-designer`: designs bounded AI tasks that run manually, on a schedule, or both.
- `task-logger-hooks`: installs and repairs task-start and task-end logging hooks for Gemini CLI, Copilot CLI, Codex, and Claude Code.
- `workflow-designer`: designs, selects, and runs finite workflows whose procedure, state, and memory survive a change of agent or context. Includes autocomplete façade skills for Codex and Claude Code.
