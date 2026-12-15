# Authoring work/v1

Every item has exactly three case-sensitive root files. Create optional directories only as needed. Inputs and curricula go in `references/`, reusable templates in `assets/`, executable operations in `scripts/`, results and reports in `artifacts/`, schedules and provider bindings in `deployments/`. Subdirectories may be organized freely.

## SKILL.md

The following frontmatter illustrates a directory named `review-release`.

```yaml
---
name: review-release
description: Review release notes against the verified changes and prepare a draft for approval.
metadata:
  format: work/v1
  kind: workflow
  title: Review release notes
---
```

Match `name` exactly to the containing directory. Give a nonempty purpose. All metadata values are strings. `title` is optional and falls back to `name`. Include the profile's actual behavior in Markdown. State what to do, evidence to check, when to stop and how to resume. Include meaningful review gates and completion criteria where appropriate. Load detail only as needed. Avoid a wrapper that requires the entire old procedure. Measure actual mandatory reading without a 1 KiB cutoff.

**Embed the following behavior in generated instructions**, in words appropriate to the item. No reference to this designer is needed at runtime.

1. Read STATE.md and MEMORY.md before resuming. Use the latest request and reconcile current evidence before acting. Reviews and summaries are read-only.
2. Checkpoint meaningful progress and decisions. Keep position, obstacles and evidence in state. Keep durable reasoning and lessons in memory. Immediately before saving, reread both files and merge compatible outside edits. Preserve unresolved conflicts and ask for judgment when needed.
3. Replace only changed files, each atomically. Verify both afterward. On interruption or failure, report what persisted and provide a handoff for unsaved changes. Reconcile before retrying.

## STATE.md and MEMORY.md

Example of an initial state

```markdown
---
status: ready
next_action: Compare the proposed release notes with the verified changes.
---

# State

No draft has been reviewed yet.
```

Follow frontmatter with concise current context and evidence. MEMORY.md can start with just `# Memory`. Preserve attribution, reasons and revisions. Avoid transcripts. Keep unknowns explicit. Quote ISO 8601 timestamps with an offset or `Z`. Preserve legacy date-only observations in the body at their original precision. Never invent times to pass a check.

| Status | Meaning | next_action | blockers |
| --- | --- | --- | --- |
| ready | Prepared to begin | Required | Optional |
| active | Ongoing or recurring | Required | Optional |
| paused | Intentionally suspended | Where to resume | Optional |
| blocked | Progress stopped | How to unblock | Required |
| completed | Objective achieved | Omit | Omit |
| abandoned | Discontinued early | Omit | Omit |

`next_action` is a nonempty string and grants no authority. `blockers` is a list of nonempty obstacles. Omit it when empty. `attention` is a request Victor can act on now. Remove it when resolved. `archived_at` hides an item from the default view without changing the status, location, schedule or history. Remove it to restore visibility.

## Event and cadence fields

Include the relevant update instructions in the generated item. For discrete operations, use the [task outcome rules](task.md). Only record `last_completed_at` when explicit completion criteria are met. A successful run alone cannot establish completion. Preserve the previous timestamp during incomplete work.

If and only if a cadence is intended, add all three strings under `metadata` in SKILL.md. Confirm any missing parameters instead of inferring from a schedule.

- `cadence_frequency` is `daily`, `weekly` or `monthly`.
- `cadence_basis` is `success` (use `last_success_at`, including verified no-ops) or `completion` (use `last_completed_at`).
- `cadence_timezone` is an explicit IANA zone, for example `America/New_York`.

Record `cadence_started_at` in STATE.md when cadence takes effect. Omit cadence timestamps without a cadence. Keep the original start and event history when pausing. Record `cadence_resumed_at` only on actual resumption, replacing it each time.

Calendar days, Monday-based weeks and months use the declared zone. Dashi calculates cadence separately. Ready, active and blocked items can be due. A qualifying event in the current period satisfies it, including credit earned before a same-period pause. A partial first period is due immediately but cannot count as missed. A full missed period makes work overdue until a qualifying event. Pause suspends evaluation. On resumption count full periods anew. Completed or abandoned items stop accruing targets. Never guess a result from invalid or incomplete history.

## Deployment boundary

A cadence can exist independently of a schedule. Store an explicitly requested portable schedule in `deployments/schedule.json` and native scheduling details, IDs and resource bindings in separate provider JSON files. Preserve known scheduling semantics precisely. Do not infer a provider schema, enable an automation or copy credentials, grants or access policies into any file. Permissions are managed by each agent and host outside the work item. No `deployments/execution.json`.
