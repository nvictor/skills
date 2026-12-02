---
name: workflow-designer
description: Design, convert, review, or improve portable Agent Skills for finite work that must resume across sessions or agents.
---

# Workflow Designer

A workflow is an Agent Skill with three required Markdown files. Create all three before the first run.

- `SKILL.md` defines when the skill applies, what to do, and how to verify completion. Use Agent Skills frontmatter with `name` matching the directory and a description that explains when to use it.
- `STATE.md` records the current or most recent execution. Initialize it to **Ready** with the first action. During execution, record the current step, verified progress, evidence, blockers, and next action as applicable.
- `MEMORY.md` carries knowledge across executions. Initialize it with any durable knowledge from the source, or record that there are no lessons yet. Keep decisions and rationale, findings, and lessons that can improve later execution.

## Design or revise

1. Identify the goal, inputs, constraints, and observable completion criteria. Use the fewest steps that preserve dependencies, useful checkpoints, and any decisions or approvals that gate progress.
2. Put the process and the execution rules below in the generated `SKILL.md` in language specific to the workflow. The workflow must be usable by an agent with access to its files.
3. When converting or revising, preserve source material, working artifacts, verified progress, and durable knowledge. Carry over open decisions and label uncertain progress as unverified.
4. Check that all three files agree and that a fresh agent can find the next eligible action and tell when the work is complete. For a review, report problems with evidence. Run the workflow only when the user asks to execute it.

## Execution rules to include

1. Read `STATE.md` and `MEMORY.md` before acting. For a resume, check relevant artifacts and continue from the first unfinished eligible step. For an authorized new execution, initialize state for that execution and retain memory. If the request leaves it unclear whether to resume or start over and the choice would affect work, clarify.
2. Work within the requested scope and stop at a safe checkpoint when it is reached or when a blocker prevents progress. Apply the workflow's prerequisites and approval gates before acting.
3. Checkpoint after meaningful progress and before handing off. Record verified results, evidence and the next action in `STATE.md`. On failure record what happened and what remains. Reconcile any intervening changes before writing. If the files cannot be written, report that and provide replacement content for the files that need updating.
4. Mark completion after verifying the completion criteria. Keep the final state until the next execution starts. Update `MEMORY.md` with reusable lessons when evidence warrants it, replacing entries that newer evidence supersedes.
