---
type: reference
title: Integration
description: Verify the frozen candidate and advance the Hub through a serial handoff.
status: active
tags: [automation, integration]
updated: "2026-12-24"
---

# Integration

Only an authorized maintainer holds the Hub-wide serial reservation. Search live Issues and PRs including older reservations. Record owner, session, scope, branch, expiry in UTC and frozen manifest. Recheck for conflicts. Stop on a competing reservation or moved base.

1. Verify the reviewed heads, ancestry, exclusions, resolution diffs and acceptance mapping. Require independent review of material edits and all applicable [gates](verification-gates.md). Preserve both source and local judgments. Apply the additional core reviews.
2. For HTT run the warning-fatal default build, standalone axiom audit, required ledger, source and public import checks at the exact final candidate. Capture [build evidence](builds.md) before cleanup. Do not rerun a completed identical trusted integration job solely for distribution.
3. Merge through the child PR. Check that the merge tree equals the verified tree. On mismatch block promotion and return for verification. Preserve the verified outputs independently of worktree lifetime.
4. Follow [serial Hub steps](parallel-workflow.md#4-integration) starting with the handoff check. Start on fresh Hub main, advance only verified pins, regenerate inventory and progress as applicable, validate OKF, merge through a Hub PR and read back the remote pin.
5. Queue publication asynchronously. Reconcile each included Issue and direct dependents against the mounted scope. Keep partial results open. Record pending tasks and release the reservation. A failed upload is a publication incident. Retry it without repeating the merge.
