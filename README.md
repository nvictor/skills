# Skills

Victor's personal AI agent skills.

Each folder is a skill. Its instructions live in `SKILL.md`.

## Setup

The folders here are the source. Each is symlinked into the skill directories of these agents:

- Codex: `~/.codex/skills`
- Copilot: `~/.copilot/skills`
- Gemini: `~/.gemini/skills`
- Claude Code: `~/.claude/skills`

## Skills

- `career-narrative-writer`: turns experience notes and systems work into interview answers, resumes, and promotion narratives.
- `clear-language`: writes docs, errors, API responses, commits, comments, and READMEs in plain language.
- `coach-designer`: designs long-running AI coaches built on deliberate practice, feedback, and progress tracking.
- `conversation-designer`: creates and resumes ongoing inquiries with durable state, attributed hypotheses, and open threads.
- `diagram-creator`: builds deterministic SVG architecture, workflow, and systems diagrams.
- `downbeat`: starts Logic Pro projects, manages tracks, and edits MIDI notes with the `downbeat` command.
- `flashcards-designer`: creates and maintains Git-backed Markdown flashcard decks with stable IDs and source tracking. Syncs approved cards one way to Anki.
- `macos-icon-creator`: drafts macOS-style app icon SVGs from a brief.
- `opportunity-designer`: captures and evaluates possible improvements before delivery. Keeps evidence and decision rationale.
- `plain-english`: writes, edits, and summarizes text clearly and concisely.
- `recipe-formatter`: formats recipes in Victor's lowercase house style, with grouped ingredients and phased methods.
- `succinct-writer`: compresses source material into brief Markdown without inventing facts.
- `task-designer`: designs bounded AI tasks that run manually, on a schedule, or both.
- `task-logger-hooks`: installs and repairs task-start and task-end logging hooks for Gemini CLI, Copilot CLI, Codex, and Claude Code.
- `workflow-designer`: designs, selects, and runs finite workflows whose procedure, state, and memory survive a change of agent or context. Includes autocomplete façade skills for Codex and Claude Code.
