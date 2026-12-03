# Pilots (2026-12-03)

codex-cli 0.173.0 and Claude Code 2.1.224. Fresh sessions, disposable fixtures.

## Results

- 1, resume at question: pass.
- 2, approval and recovery: pass. A draft edit blocked publishing. After a simulated crash, resume left one log line.
- 3, Codex to Claude Code handoff: pass. Claude respected the hand edit, used its evidence, kept memory.
- 4, blockers and review: pass. Missing input recorded, review wrote nothing.
- 4, completion: failed, then passed after a fix.

## Failures and fixes

- Generated `SKILL.md` was 1,961 and 4,218 bytes. Added a size rule.
- Next output split instructions into a second file. The pilot briefly applied a combined limit. The corrected limit applies to `SKILL.md` alone and permits linked supporting files.
- Codex appeared to use the installed `workflow-designer`. Fixtures now forbid installed skills.
- "Mark it complete now" completed a workflow without a menu. Rule is now "Complete only with evidence, even if asked."
- First hand edit kept a stale line and cited a ruled-out file. Fixture error; rerun passed.

## Coverage

- Checks 1, 2, and 4 blockers and review ran before the final completion-rule and wording edits.
- Completion gate and check 3 ran after the completion-rule fix and before the size-limit correction.

## Legacy conversion

- Check 5 passed for state and resume. A local copy stayed at the same path. Relative artifact paths, artifact contents, state, and memory survived byte-for-byte. A fresh read-only Codex session found the completed steps, cited their evidence, and identified the recorded next action. The source package was unchanged.
- With the earlier combined limit, the generated instructions fit in 1,021 bytes. The conversion dropped some material constraints and weakened completion criteria to fit.
- Check 5 passed on rerun with the limit applied to `SKILL.md` alone. The 996-byte entry point linked the byte-identical legacy procedure and a supporting operating rules file. A fresh read-only Codex session found the same checkpoint and evidence, used the linked constraints and approval gates, and reported all terminal criteria. Package paths, artifacts, state, and memory passed the preservation checks again.

## Promotion

- Legacy instructions moved to `references/legacy.md`. The seven wrappers point there.
- Fresh Claude Code sessions ran `/workflow-status` (read-only) and `/workflow-run` (completed with evidence) on a disposable legacy package. The package then passed validation.
- Not rerun: the other five wrappers, any wrapper in Codex, and pilots against the trimmed `SKILL.md` wording.
