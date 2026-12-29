---
type: reference
title: Quality assurance after integration
description: Proposal for a small, opt-in check of HTT statements and their use at a fixed Hub revision.
tags: [automation, source-fidelity, proposal]
updated: "2026-12-26"
---

# Quality assurance after integration

**Proposal for discussion only.** Merging this document would neither start a pilot nor add a release gate. Existing assignments, pauses, review rules and Dot schedules stay in force.

Can a reader apply a mounted result with exactly the assumptions in the book? Start with a concrete use where the answer is unclear even after reading the original reviews. The useful outcome is a precise answer or the first missing premise.

## One HTT pilot

With separate maintainer approval, a human or an AI contributor could coordinate **one dependency chain of at most three numbered passages** in an existing Hub discussion. Prefer a shared definition or corrected result and a theorem that actually uses it. Keep unfinished proofs moving in parallel.

1. Agree on the question, coordinator, scope and stopping point in that thread. Fix the Hub commit and its mounted Book commit. Check [ownership and pauses](parallel-workflow.md#choosing-the-next-assignment), related PRs, [source fidelity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) and [known discrepancies](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4131). Skip overlapping work.
2. Read the ledger, exact-head reviews, [Staging reports](staging.md#optional-htt-reports) and [Integration evidence](integration.md#book-candidate-check). Reuse evidence for the same revisions and scope. If it answers the question, link it and stop. Otherwise identify the one gap each participant will check.
3. Follow the actual declaration into a caller. Mark unexamined aspects as unchecked. Keep independent judgments separate and disclose prior involvement.

| Question | Evidence to look for |
|---|---|
| Does the statement match? | Reconstruct the edition, objects, maps, quantifiers, hypotheses, conclusion, universes and equality or equivalence from the source. Try the printed inputs. Exhibit a specialization, a comparison of definitions or the first obstruction. Identify any premise supplied by the caller. |
| Can the proof be maintained? | Trace a long proof or deep dependency to a specific fragile step. Look for duplicate lemmas, reusable Book or Mathlib results, excess imports and effects on the public API. Suggest a simpler argument only with a concrete benefit to this caller. Length and import counts alone warrant no rewrite. |
| What was verified? | Link the official Lean build, axiom audit, public import and regression tests at the checked revision. Record the [independent judgments](adversarial-review.md#two-independent-judgments) on correctness and applicability separately. Flag missing evidence before requesting any [shared build](builds.md#from-request-to-result). |

## Example from the mounted Book

For HTT 6.3.3.8 (IAS, April 9, 2017, p. 609), [the counterexample](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter6/CartesianSectionsPrintedCounterexample.lean#L1957-L1967) concerns the printed claim. The [corrected theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter6/CartesianSectionsGeometricDetection.lean#L149-L162) requires `IsToposFibration`. Where does the proof of 6.3.3.1 get that hypothesis?

At [this Hub revision](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/tree/09642799009dc4c61b70302a565f4858460f3e27/external), `comparison_mem_rTop` [obtains `hp` from `exists_toposFibration_comparison`](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter6/FilteredRTopLimits.lean#L550-L563) and [passes it to the corrected theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter6/FilteredRTopLimits.lean#L783-L785). This answers the question for that use. The unrestricted statement stays refuted. Link [the existing report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4255) and stop.

## One handoff for the selected passages

Use the existing discussion for a dated [observation](../policies/evidence.md). Link prior reports, preserve disagreements and append any later resolution at its own revision. Use one header and repeat the block below it for each passage.

~~~text
Date | coordinator | full Hub and mounted Book SHAs | question and limits

Edition, page and number | declaration and caller | auditor, role and prior involvement
Printed scope | actual scope | finding, open premise or distinguishing example
Human source check | AI analysis | Lean checks | independent review links
Affected consumers | existing Issue or correction PR | disposition and verified revision
~~~

- **Source discrepancy.** Link the existing erratum or follow [issue planning](issue-planning.md#htt-book-eligibility) for a suspected source error. Route a missing [Findings](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md) entry to its editors. Follow the separate [human review method](https://github.com/higher-category-formalization/.github/blob/main/profile/audit/METHOD.md) for attribution and consent. The pilot confers no human credit or statistical coverage.
- **Formalization mismatch.** Link the observation from [#4131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4131) when appropriate. That register carries no assignments. Keep the original, conditional result and correction distinct. The child ledger remains authoritative.
- **Confirmed defect.** Only confirmed problems warrant a fix. Any code change goes through the owning repository in a separate PR with [verification gates](../policies/verification-gates.md#book-builds), fresh independent review, Staging and Integration. Recheck affected consumers on the new revision. Recording an observation alone requires no Lean rebuild.

Stop after this chain. Report which new gaps were confirmed, what prior evidence sufficed and how much review and build time was needed. Maintainers could then decide whether to repeat the exercise for Riehl–Verity or Cisinski, and for Higher Algebra only after its pause is lifted.
