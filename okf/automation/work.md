---
type: reference
title: Work selection
description: Group related changes and resolve shared prerequisites before claiming.
status: active
tags: [automation, work]
updated: "2026-12-24"
---

# Work selection

A tracker describes a goal. One work Issue owns an independently acceptable outcome, its public declarations, source IDs, consumers and acceptance tests. Keep private helpers, import fixes and regressions together. Give a reusable prerequisite its own Issue when two consumers need it or it needs separate review. Do not create one Issue per file, lemma or CI attempt.

Keep one Issue open from the statement through verification and mounting. Record each attempt and correction on it. Split a PR only when separate review, repository ownership or rollback requires it. In that case list every head and remaining condition on the same Issue. Closing one PR never completes a larger Issue automatically.

1. Check the [eligibility rules](issue-planning.md#htt-book-eligibility) for Book work. Search the ledger, mounted inventory, active Issues, branches, open PRs and current batch by source ID, aliases and statement. Compare hypotheses and conclusion, even across different names.
2. Record stable provider IDs and required IDs. If two owners offer the same result, pause the overlap, link both and ask the maintainer to select a provider. Preserve existing claims. If X and Y both need P, choose one owner for P and record two edges. Do not implement P twice.
3. A mounted provider permits normal work. An unmerged provider permits explicit stacked exploration at a pinned head only when allowed by the project. Keep blocked units blocked. A cycle needs a joint outcome or a weaker interface. Recheck every consumer when a provider changes.
4. Follow [claim and lease rules](parallel-workflow.md#claim--lease-rules-via-gh-issue). One PR should have one review and rollback boundary. Combine adjacent rows with the same proof idea and tests, list each Issue and acceptance mapping. Split unrelated changes, ownership boundaries and independent API upgrades. Push fixes to the existing PR. Retire superseded heads explicitly.
5. Iterate on narrow targets. Run all [required checks](verification-gates.md) on the final head and obtain [independent review](adversarial-review.md). Attach the head, dependencies, tests and unresolved premises. Hand off to [Staging](staging.md).

For a local preflight use `python scripts/check_batch.py examples/issue-batch.json`. The snapshot is manually assembled. It cannot establish mathematical equivalence, GitHub ownership or approval.
