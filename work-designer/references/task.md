# Task

Describe one bounded attempt. Identify inputs, freshness checks, intended results, verification and safe stop conditions. Preserve supplied time and cost limits. When none are given, bound the operation by its natural endpoint, such as one scan plus verification. Avoid inventing numerical caps. Check for duplicates and compare current inputs before changes. Preserve review gates and privacy constraints. Keep grants and enforcement outside the package. Manual runs leave schedules unchanged.

Include these run semantics in the generated procedure. After **every actual attempt**, replace `last_run` in STATE.md with `at` and `outcome`. A skipped schedule leaves it untouched. Apply the first matching outcome.

1. `no-op` when all checks verified no further action was needed.
2. `success` when the complete result was delivered and verified.
3. `partial` for usable incomplete results or any uncertain change. Record what to verify before retrying.
4. `blocked` when a prerequisite prevented progress without a useful result or uncertain change.
5. `failed` for an execution error or interruption without a useful result or uncertain change.

Set `last_success_at` to `last_run.at` only for success or verified no-op. Otherwise preserve it. Omit both history fields until their corresponding events. Distinguish a run from the recurring item's lifecycle. State updates alone are bookkeeping. Document actual evidence, gaps and remaining work without unnecessary sensitive data.

Review with three scenarios. Unchanged inputs should avoid duplicate effects. A missing input should never appear as verified inactivity. A lost response after a write should trigger reconciliation before retry.
