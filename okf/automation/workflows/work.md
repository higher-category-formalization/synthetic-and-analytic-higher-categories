---
type: reference
title: Work selection
description: Group related changes and resolve shared prerequisites before claiming.
status: active
tags: [automation, work]
updated: "2026-12-24"
---

# Work selection

[Launch prompt](../prompts/worker.txt)

A tracker describes a goal. One work Issue owns an independently acceptable outcome, its public declarations, source IDs, consumers and acceptance tests. Keep private helpers, import fixes and regressions together. Group reusable prerequisites by independently acceptable outcome. A second consumer or separate review can justify a separate unit. Do not create one Issue per file, lemma or CI attempt.

Keep one Issue open through verification and mounting. Record corrections, all PR heads and remaining conditions there. Closing one PR never completes a larger Issue automatically.

## Partial results

Apply these rules across projects. Preserve project-specific pauses, ownership, review requirements and verification gates. For a non-code deliverable, identify the downstream use and check the cited evidence against the original claim.

Keep helpers, tests and the application for one outcome in one editable draft, including across sessions and retries. Split only for another concrete consumer, a separately acceptable result with its own review or rollback needs, a distinct repository or owner, or to preserve an already reviewed revision. Record the reason, parent heads and acceptance boundary. A file, session or context limit alone never justifies a split. Keep frozen inputs unchanged.

For each partial result, link the original conclusion, first unmet premise, provider PR or declaration, consuming declaration or application and the contributor who will test it when the provider reaches the consumer's target base. The active consumer claimant follows through within their lease or records an agreed handoff. If nobody has accepted, mark the check unassigned and route it through the existing claim process. Never assign someone by inference. Once available, test under the original hypotheses at the mounted revision and record the SHA and discharged premise or first mismatch. Keep the original claim open until its acceptance conditions hold.

## Selecting and verifying work

1. Check the [eligibility rules](issue-planning.md#htt-book-eligibility) for Book work. Search the ledger, mounted inventory, active Issues, branches, open PRs and current batch by source ID, aliases and statement. Compare hypotheses and conclusion, even across different names.
2. Record stable provider IDs and required IDs. If two owners offer the same result, pause the overlap, link both and ask the maintainer to select a provider. Preserve existing claims. If X and Y both need P, choose one owner for P and record two edges. Do not implement P twice.
3. A mounted provider permits normal work. An unmerged provider permits explicit stacked exploration at a pinned head only when allowed by the project. Keep blocked units blocked. A cycle needs a joint outcome or a weaker interface. Recheck every consumer when a provider changes.
4. Follow [claim and lease rules](parallel-workflow.md#claim--lease-rules-via-gh-issue). One PR should have one review and rollback boundary. Combine adjacent rows with the same proof idea and tests, list each Issue and acceptance mapping. Split unrelated changes, ownership boundaries and independent API upgrades. Push fixes to the existing PR. Retire superseded heads explicitly.
5. Iterate on narrow targets. Run all [required checks](../policies/verification-gates.md) on the final head and obtain [independent review](adversarial-review.md). Attach the head, dependencies, tests and unresolved premises. Hand off to [Staging](staging.md).

For full texts and missing editions, agents with access may use the [private research vault guide](https://github.com/higher-category-formalization/research-vault/blob/main/AGENTS.md). Keep public citations usable without vault access.

Use the [candidate checks](staging.md#provider-checks) for a local preflight. The snapshot is manually assembled. It cannot establish mathematical equivalence, GitHub ownership or approval.

For HTT use [Book checks](../policies/verification-gates.md#book-builds) and the [shared build thread](builds.md#one-shared-book-thread). Keep edits, review and acceptance on the work unit. Link its PR and the latest applicable result. A failed check is an attempt on the same outcome.

For HA, [#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) remains paused. After explicit resumption use the [HA gates](../policies/verification-gates.md#higher-algebra). Search the HA lock, existing Shared results, errata and open providers by type and source number. Check the source edition, hypotheses, implicit dependencies and consumers. A citation edge is a lead. An empty list of edges gives no readiness decision.

## Worker preflight

Across projects, check for reuse before each nontrivial proof and each new prerequisite. Record the source statement, consumer and upstream main SHA. Search by type and alternate names on main, in pinned dependencies and in pending work. Test the closest declaration against the original hypotheses with the project’s pinned checker. Link the result or the first concrete mismatch. If the test cannot run, mark it unverified.

For HTT, especially Chapter 7, use the following search order. Check the pinned Book, Shared library and Mathlib (by statement/type as well as name), then the generated inventory, open and closed Issues/PRs and okf/references/lean-infty-prior-art.md. Prefer an existing public declaration via a normal import at the target lock. For a near match, compare models, universes, hypotheses, conclusion and the original maps; implement only the missing comparison or adapter if it is in scope. Record one line per nontrivial premise: consumer | declaration/module@commit (or first missing statement) | reuse / adapt / missing. Audit external ports under verification-gates.md, including licenses/attribution, exact statements, pinned build and axioms. An index entry, an unmerged PR, a stub, or a result in a different model is not a verified prerequisite. Do not add dependencies or move pins during worker preflight. Coordinate necessary changes under the current Hub goals. Keep HA paused. If the first missing lemma belongs to another unit, use the existing handoff/blocked workflow rather than duplicating the work.

For premises the source assumes, read partial proofs and ledger notes first. Use the relevant row of okf/references/lean-prerequisites.md for remaining gaps. Compare adaptation cost with a bounded local proof. If a separate theory is needed, record the smallest missing statement and its consumer in the same decision line and hand off that gap. Keep concrete proofs in their model and preserve the analytic maps and hypotheses for later mRsk comparison. Do not claim transport from Lean export or an unrelated model theorem.

For directed type theory identify the mathematical question and relevant premises before claiming. Apply okf/index.md#document-status and okf/blueprint/synthetic-proof-transfer.md. Ignore retired acceptance criteria even on ready units. Work on reusable Lean proofs and actual executable operations. Advance independent model and analytic results in parallel. Extend legacy code only for a consumer, defect or required check. Separate paper results, executable behavior, local proof, general theorem, concrete instance and application comparison. Escalate a disputed premise before relying on it. Follow okf/automation/workflows/issue-planning.md (Directed type theory revisions).

**Draft Statement First (Before Heavy Proof Search)**: Write the exact theorem signature(s) and helper definitions first, verify they compile with placeholder structure or isolated type-check, and compare the inputs and conclusion with the original source. Identify the first missing premise and its consumer before proof search. For a shared definition or a new rule, have an independent reviewer challenge the signature and the intended use before downstream proofs depend on it. The final report still covers the merged candidate.

Work in an isolated child branch. Use the [PR template](../../../.github/PULL_REQUEST_TEMPLATE.md) and link the Hub Issue. Stop at review handoff for a PR-only assignment. Resolve findings and repeat the applicable checks and independent reviews on changed heads. After three unsuccessful rounds in core, seek an independent dispute review under the [review protocol](adversarial-review.md).

When authorized, post significant progress, milestones, breakthroughs or urgent soundness findings once in English to https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1772. Include impact, verification status and evidence links. Skip routine updates and duplicates.
