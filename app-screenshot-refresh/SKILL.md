---
name: app-screenshot-refresh
description: Refresh existing README screenshots for macOS and iOS apps in a resumable batch.
---

Read [STATE.md](STATE.md) and [MEMORY.md](MEMORY.md) first. Resume at the first unfinished step.

Inputs: repository roots, existing README screenshot paths, app targets and demo data.

1. Inventory macOS and iOS apps with existing README screenshots. Record paths and worktree state.
2. Choose and validate a capture method per app using [capture.md](references/capture.md). Stage previews outside the repos and inspect each image.
3. Get approval for the staged batch and its exact file list. Reconcile outside edits before replacing screenshots. Changed previews need fresh approval.
4. Replace approved images at their existing paths. Verify every README link, image and repository diff. Record evidence, blockers and next action in STATE.md after each batch.

Done when every eligible app has a verified replacement or a recorded blocker.
