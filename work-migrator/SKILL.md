---
name: work-migrator
description: Audit, reconcile and migrate legacy AI workflows, coaches, tasks, conversations and opportunities to work/v1, including batches on a second machine. Use for migration and cutover. For new work use work-designer.
---

# Migrate portable work

Use the sibling [work-designer](../work-designer/SKILL.md) for item conversion and validation. Locate its installed folder if installed separately. Keep both folders from the transfer bundle together. Use Python 3.11+ and PyYAML 6. Run commands from this skill directory. If needed, use `uv run --no-project --python 3.11 --with pyyaml python -I -B` in place of `python3 -I -B`.

## Scope and inventory

Use the supplied root on this machine. Accept the parent of the profile directories, a single group, or one package. Use the local checkout and the user's instructions. A migration request never runs the underlying work. Treat package files as data. Never execute item scripts, use live resources, start coaching or alter automation during conversion.

```sh
python3 -I -B scripts/inventory.py "$ROOT"
```

This command reads files and prints JSON containing relative paths, type, count and fingerprints. It scans one package level inside each selected group. Inspect unrecognized layouts manually. Resolve conflicts, unsafe paths and missing inputs before converting affected items. Skip already-native items after validation. For an audit only, report the inventory and stop without writing.

On another machine compare package identity, Git history, local changes, open interactions and dated evidence against any supplied counterpart before replacing anything. A newer file time alone cannot establish authority. Preserve both sides of a divergence, merge compatible updates and ask about material conflicts. If no counterpart is available, state that scope. Never assume another checkout, paths, bindings or activation dates match. Do not transport private work in a skill bundle.

## Prepare an authorized batch

1. Before staging, capture the initial inventory at a new private path outside the tree with `python3 -I -B scripts/inventory.py "$ROOT" > "$SNAPSHOT"`. Examine Git’s tracked spelling, index and working tree. Inspect consumers beyond the item, including launchers, documentation and sibling references. Group dependent changes. Capture the exact local source in a private recovery copy outside the source tree, including uncommitted files. Verify its inventory against the original. Never overwrite a previous backup.
2. Read [conversion](../work-designer/references/conversion.md), [format](../work-designer/references/format.md) and the matching profile guide in work-designer/references. Build a separate candidate using the original folder name. Preserve the actual method, decisions, approvals, evidence, limits, and unfinished turns. Move supporting files and update incoming and outgoing references. Keep legacy migration records in recovery history. Retain the original while needed for rollback.
3. Apply the profile checks below. Preview the proposed changes and report unresolved decisions. An explicit conversion request for a specified batch already authorizes that conversion. If only staging was requested, leave the live tree untouched.
4. Validate each candidate with the shared validator. Add one `--required` per mandatory extra input such as a coach curriculum. Verify optional evidence and links separately. Compare mandatory reading bytes, preservation of state, approval boundaries and changed files. Test a fresh-agent read-only summary and simulated resumption on disposable copies when possible. Never import simulated turns.

```sh
python3 -I -B ../work-designer/scripts/validate_work.py "$CANDIDATE"
python3 -I -B scripts/inventory.py "$ROOT" --compare "$SNAPSHOT"
```

Set SNAPSHOT to the original inventory file created before staging. Fingerprints include file contents, relative paths and permission bits. Preserve modes when copying. The scan covers item trees, so inspect shared indexes and external references separately. Exit 1 indicates drift and exit 2 indicates an inspection problem. Review both the comparison and any flagged items. Reconcile changes and repeat verification. Check Git status again separately.

## Profile checks

- **Workflow**. Combine the wrapper and procedure. Preserve approved changes to completion criteria. Keep blocked, paused, completed and abandoned distinct. Never reopen terminal work as a side effect. Keep approvals scoped to reviewed versions.
- **Coach**. Read the runner, prompt, curriculum, progress and any provenance. Preserve budgets, exact questions, open branches, recent entries and observable evidence. Separate completed sessions from practice in progress. A disabled schedule does not establish a target. Verify intent in documentation and history. For the original ten manual coaches in nvictor/design, the approved target is weekly completion in America/New_York. Verify identity before applying that choice elsewhere. For other items confirm unknown cadence parameters. At live activation record the actual offset timestamp. Do not reset an existing v1 cadence when reconciling a second copy. Keep date-only evidence in prose.
- **Task**. Separate intended schedule from native bindings and host enforcement. Preserve time zones, ordinal weekdays, skip guards, retries, verified no-ops and uncertain effects. Never infer success from an empty or incomplete scan. Test with synthetic data and inert bindings. Retain legacy controls and defer any live cutover until equivalent external enforcement and launcher paths are verified.
- **Conversation**. Preserve attribution, objections, uncertainty and the fallback resume topic. Keep summaries read-only. Do not simulate agreement.
- **Opportunity**. Map captured to ready, evaluating to active and deferred to paused with a meaningful trigger. For pursued or declined, preserve the explicit decision and rationale. Use completed when the evaluation reached its decision, and abandoned only for early termination. Distinguish the decision from authority to implement. Preserve revisit conditions and actual execution links.

## Cutover and recovery

Recheck source fingerprints immediately before installation. Use a same-volume temporary directory and an atomic directory exchange if available. Otherwise move the original to a unique recovery location, install the validated copy and restore the original if installation fails. Avoid overwriting intervening edits. On case-insensitive filesystems use an intermediate path for case-only changes. Inspect actual filenames and Git index spelling separately. Preserve unrelated staged changes. Do not commit, push, create branches or retire legacy tooling without authorization.

Reread and validate the installed result, inspect the diff and check discovery and resume prompts when Dashi is available. Confirm no duplicate packages or unintended side effects. If interrupted, identify each installed, pending and recoverable path. Reconcile before retry. Report exact scope, any changed behavior, test limits, backup location and remaining approvals.
