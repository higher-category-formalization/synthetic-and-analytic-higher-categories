---
type: reference
title: Integration
description: Verify the frozen candidate and advance the Hub through a serial handoff.
status: active
tags: [automation, integration]
updated: "2026-12-24"
---

# Integration

[Launch prompt](../prompts/integration.txt)

Only an authorized maintainer holds the Hub-wide serial reservation. Search live Issues and PRs including older reservations. Record owner, session, scope, branch, expiry in UTC and frozen manifest. Recheck for conflicts. Stop on a competing reservation or moved base.

1. Verify the reviewed heads, ancestry, exclusions, resolution diffs and acceptance mapping. Require independent review of material edits and all applicable [gates](../policies/verification-gates.md). Preserve both source and local judgments. Apply the additional core reviews.
2. For HTT prepare the [committed root](../policies/verification-gates.md#book-builds) from the frozen inputs and record its final SHA on the lead Issue. Reuse a matching trusted result or request the [final build](builds.md#from-request-to-result) once by that SHA. Verify the warning-fatal default build, standalone axiom audit, ledger, source and public import checks on that candidate. Capture [build evidence](builds.md) before cleanup. Do not rerun a completed identical trusted integration job solely for distribution.
3. Merge through the child PR. Check that the merge tree equals the verified tree. On mismatch block promotion and return for verification. Preserve the verified outputs independently of worktree lifetime.
4. Follow [serial Hub steps](#serial-hub-steps) starting with the handoff check. Start on fresh Hub main, advance only verified pins, regenerate inventory and progress as applicable, validate OKF, merge through a Hub PR and read back the remote pin.
5. Link the [Book release](builds.md#publication) if already available or hand off publication asynchronously. Record the actual Hub pin independently. Reconcile each included Issue and direct dependents against the mounted scope. Keep partial results open. Record pending tasks and release the reservation. A failed upload is a publication incident. Retry it without repeating the merge.

For HA after explicit resumption, use the [HA verification procedure](../policies/verification-gates.md#higher-algebra) for step 2. Merge the combined integration PR only. Verify the mounted HA revision independently of the Hub's HTT and Shared pins.

## Book candidate check

Before the final build, compare the frozen candidate with each reviewed SHA in parent-first order. Retain the Book's `agent/integrator/` branch prefix where required by its CI. Record the base and candidate SHAs, included PRs and held descendants in the [existing handoff](staging.md#issue-group-record).

If available in a trusted checkout, [Book #1902](https://github.com/higher-category-formalization/higher-topos-theory/pull/1902) can assist with `python3 tools/batch_preflight.py CANDIDATE --reviewed PR=FULL_SHA` repeated per reviewed input. Otherwise compare Git objects and ledger rows by HTT reference manually. Confirm the SHA belongs to the PR. An open head, matching filename or clean scan supplies no review verdict. Check shared files, namespaces, inherited changes, import order and resolution edits. Reconcile missing heads, rebases and cherry-picks before crediting them.

For any adjustment link the diff, affected consumers, final SHA and independent findings on both correctness and source applicability. Reconstruct from source whenever hypotheses, definitions, universes, conclusions or dependency semantics change, or the scope is unclear. A proof-only classification never waives required reviews or gates.

## Serial Hub steps

Apply [document status](../../index.md#document-status) and [current Track 05 goals](../../blueprint/synthetic-proof-transfer.md) before using historical plans. For [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) apply the [revision procedure](issue-planning.md#directed-type-theory-revisions) when integrating a paper pin, a source audit or a consuming declaration. State the exact scope credited, update the affected checklist and direct consumers, and check whether the mounted results unlock a grouped comparison. A documentation pin can record a candidate without certifying its mathematics. Recheck direct GitHub dependencies at each integration and release unclaimed units only when their actual inputs are available. Keep detailed handoffs on the Issue. Update only the relevant area page for a milestone or change of assumptions.

**Check the handoff.** Start on latest Hub `origin/main`. Verify reviews and gates on each merged child head, including [Lane C reports](adversarial-review.md). Advance only the relevant pins to verified descendants on child `main`. For Lane D, verify the draft, decision and applicable reports against the acceptance criteria, recording unresolved premises. A Blueprint-only handoff needs no pin change. Match both judgments to the claim being integrated. If a legacy report covers only the local result, retain that scope and mark the source comparison Unverified until independently established. Require a supplemental report for a missing mandatory finding before crediting a broader claim.
Update the Blueprint only for capstones, milestone or assumption changes. Add a one-line milestone in the log. After the Hub merge check all open reviewed units for each updated child, including inherited merges from other tracks. Link any pending PR, failed check or missing decision in the handoff.

### Reconciling open work units

Any agent with GitHub permission to label and close Hub issues may do this when it finds a stale issue. No new claim or reassignment is needed. Only Integration may change pins and integration records.

1. Re-read the issue and recent handoffs. Require an open `kind:work-unit` with satisfied acceptance criteria. Skip disputed, reopened for further work, blocked or actively claimed tasks and any debt, policy, proposal or erratum. Check all required reviews and gates against the actual merged head, including Lane C's extra reports where applicable.
2. For a Blueprint-only result, verify the linked deliverable, required review and decision in Hub `main`. For each child PR, verify the merge into child `main`. Read the pin from current **remote hub main** with `git ls-tree origin/main:external` after fetching. Run `git merge-base --is-ancestor <merge> <pin>` in the child and check that later changes retain the result. A descendant mounted for a different track counts.
3. Confirm the applicable Blueprint, log, inventory and parent tracker reflect the result and the OKF checks passed on the integrated tree. If anything is missing, leave the issue open and identify the gap for Integration. Check that the reported source scope meets the Issue. A review label, passing CI or a checked box alone cannot certify it. Keep broader milestones open.
4. Recheck state and labels immediately before writing. Cite the child PR and merge or the Blueprint handoff, plus the Hub integration in a completion comment, replace the workflow status with `status:done`, preserve other labels and close as completed. Verify the result. Skip already closed issues and avoid duplicate comments on retry.
