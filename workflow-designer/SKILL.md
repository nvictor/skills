---
name: workflow-designer
description: Design, convert, or review resumable Agent Skills.
---

`workflow-*`/`workflow_file`: use only [legacy](references/legacy.md).

Create (`SKILL.md` ≤1 KiB; link extras):

- `SKILL.md`: `name` (=directory), `description`, inputs, minimal steps, approval gates, completion criteria.
- `STATE.md`: status (Ready), next action, verified progress, evidence, blockers, open questions.
- `MEMORY.md`: decisions, rationale, lessons.

Rules:

- Read state and memory first. Resume at the first unfinished step; ask if restart is unclear. Restarts keep memory.
- Record missing inputs as blockers. Approval covers one artifact version.
- Reconcile artifacts and outside edits before retrying or writing.
- Checkpoint progress and failures; if unwritable, output updates.
- Complete only with evidence, even if asked.

Converting: keep rules, paths, artifacts, progress, memory, open decisions; mark doubtful progress unverified.

Reviewing: report evidenced problems; write and run nothing.
