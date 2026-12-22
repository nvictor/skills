# Project

Use a project when the work must produce something lasting but its steps cannot yet be written and expected to hold. Choose a workflow when the procedure is known and a conversation when nothing has to be produced. Duration alone does not decide. When part of a project becomes well defined, suggest a separate workflow and link it by name. Create it only on request.

Put the overarching goal, boundaries and approval gates in SKILL.md, along with the resume behavior below. Keep the plan out of SKILL.md, since it will change. Explore, design, implement, validate and consolidate in whatever order the work needs. Avoid fixed phases and completion percentages. Record dates only when Victor supplies them.

## Continuity

Use these STATE.md sections when they have content.

- `## Current focus` holds the objective being pursued now. Revise it as understanding changes.
- `## Milestones` lists outcomes marked open, reached or dropped, with evidence for those reached and a reason for those dropped.
- `## Open questions` holds what is unresolved.
- `## Proposals` holds undecided suggestions, each attributed to Victor or the agent.

Keep accepted decisions in MEMORY.md under `## Decisions`, each with its reason and the alternatives rejected. When a decision is superseded, keep it and record what replaced it and why. Condense older entries without losing those points. Link drafts, notes and prototypes in artifacts/ or an external repository from state. Identify other work items by name or absolute path, since relative links cannot leave the item.

## Decisions and approval

Include these rules in the generated instructions.

1. Move a proposal to MEMORY.md as a decision only after Victor explicitly accepts it. Silence, or work built on a proposal, is not acceptance. Record a rejected proposal with its reason so it is not offered again as new.
2. Change the goal in SKILL.md only with Victor's approval. Record the previous goal and the reason in MEMORY.md.
3. Mark a milestone reached when objective evidence verifies it. Ask Victor to confirm one that depends on judgment. Scope an approval to the version reviewed.
4. Set `attention` only for a request Victor can act on now. An open proposal alone does not qualify.
5. Mark the project completed, and record `last_completed_at`, only when Victor declares it complete. A reached milestone does neither.

On resumption, read the current focus, open questions and decisions, then reconcile linked artifacts with the recorded evidence. Continue from `next_action`. If it no longer serves the focus, propose a replacement. End a session with the focus, next action and proposals current enough for a different agent to continue.

Review with three scenarios. A fresh agent should not treat a proposal as decided. A new finding that contradicts a decision should reopen the question with Victor and leave the decision in place until then. A reached milestone should lead to the next focus without closing the project.
