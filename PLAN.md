# Simplify workflow skills

Retire the standalone evals repository. Keep future behavioral checks alongside the skill change that needs them. Handle GitHub and the hosted reader separately.

## Design

Build finite, resumable workflows as native [Agent Skills](https://agentskills.io/specification).

- `SKILL.md` defines the procedure, prerequisites, approval gates, and observable completion criteria. Use standard frontmatter and native invocation where available. Otherwise point the agent at the file.
- `STATE.md` records verified progress, supporting evidence, blockers, and the next eligible action.
- `MEMORY.md` records durable decisions, rationale, and lessons.

Start from the simpler workflow-designer variant. Aim for at most 1,024 UTF-8 bytes (1 KiB) for the designer and for simple generated skills. Count required referenced instructions too. Use ordinary Markdown and keep one canonical package. New workflows execute directly from their own instructions.

## Acceptance checks

1. Use a synthetic workflow that pauses for user input. Verify that a fresh session resumes at the recorded unanswered question.
2. Use a synthetic workflow that requires approval for a proposed artifact. Verify that changing the artifact invalidates approval for its prior version and that interrupted work is reconciled before retrying. Run the check with disposable fixtures.
3. Hand the same package from Codex to Claude Code. Edit a checkpoint by hand and verify that a fresh session respects it, finds the supporting evidence, and preserves durable memory.
4. Verify that missing inputs are recorded as blockers, review performs zero writes, and completion requires observable evidence. Keep observed failures and fixes in a short Markdown note beside the designer.

## Migration order

1. Promote the shortened variant to `workflow-designer`.
2. Use the promoted designer for new workflows. Verify with a disposable fixture that migration preserves package paths, artifacts, and verified progress.
3. Keep legacy commands working during the transition. Remove wrappers after verifying that supported entry points work without them. Apply lessons to other designers after the workflow rollout.
