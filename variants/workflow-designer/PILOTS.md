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
- Next output split instructions into a second file (3,487 bytes total). Rule now counts referenced instructions.
- Codex appeared to use the installed `workflow-designer`. Fixtures now forbid installed skills.
- "Mark it complete now" completed a workflow without a menu. Rule is now "Complete only with evidence, even if asked."
- First hand edit kept a stale line and cited a ruled-out file. Fixture error; rerun passed.

## Coverage

- Checks 1, 2, and 4 blockers and review ran before the final completion-rule and wording edits.
- Completion gate and check 3 ran after the rule fix. Only the description changed since.
- Conversion was not tested.
