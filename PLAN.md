# Simplify workflow skills

Use native Agent Skills for resumable workflows. Keep `SKILL.md` within 1 KiB (1,024 UTF-8 bytes) and link supporting files as needed. Record progress in `STATE.md` and durable decisions in `MEMORY.md`.

## Completed

- [x] Remove the standalone workflow eval project.
- [x] Verify that a fresh session resumes at an unanswered question.
- [x] Verify that edits invalidate artifact approval and interrupted work is reconciled before retrying.
- [x] Verify Codex-to-Claude Code handoff after a manual checkpoint edit.
- [x] Verify blockers, read-only review, and evidence-based completion.
- [x] Verify legacy conversion and fresh-session resume. Preserve paths, artifacts, progress, memory, and operating rules.

See [pilot results and coverage](variants/workflow-designer/PILOTS.md). Keep new checks with the skill changes they cover and private workflow details out of this repository.

## Rollout

- [ ] Promote the shortened variant to `workflow-designer` while keeping legacy commands working.
- [ ] Create a new workflow with the promoted designer and run it directly from its `SKILL.md`.
- [ ] Migrate the legacy workflows still in use and verify that each resumes directly from its `SKILL.md`.
- [ ] Remove the legacy wrappers and their symlinks after migration. Verify direct invocation in fresh sessions.
- [ ] Apply lessons to other designers after the workflow rollout.
