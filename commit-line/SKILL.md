---
name: commit-line
description: One-line commit summary of the current diff. Message only, never commits.
disable-model-invocation: true
---
Run `git diff HEAD --stat`, `git diff HEAD`, and `git status --short --untracked-files=all`. Read any untracked (`??`) files. Output one line, imperative mood, under 72 chars, no em dashes.
