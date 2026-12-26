---
type: reference
title: Finding Lean prerequisites for HTT and future HA work
description: Search by the missing mathematical statement, bound prerequisite work and preserve the analytic target for mRsk comparisons.
status: reference-snapshot
tags: [references, lean4, higher-topos-theory]
updated: "2026-12-22"
---

# Finding Lean prerequisites

Use the [HTT search order](lean-infty-prior-art.md#htt-search-order) first. This directory narrows the external search when the pinned libraries leave a gap. A source number indexes a passage. A single passage can contain several independent claims, including mathematics assumed without proof.

## Decide what to search for

1. Write down the consuming theorem, the first missing statement and its actual maps. Read the ledger notes and existing partial proofs even for a planned row. Look for a weaker sufficient lemma before pursuing a general theorem.
2. Search the target imports and pinned Book, Shared and Mathlib by type, alternate names and source number. Consult the inventory, open and closed Issues and PRs, and the [prior-art index](lean-infty-prior-art.md). Check earlier search results against the current lock. Stop on a verified match.
3. For an unresolved premise, pick the relevant row below. Follow a promising declaration through its imports. Compare the work needed to connect it with a short local proof, including any comparisons that would need maintenance. Skip unrelated corpora.
4. Reuse a public declaration, adapt a small in-scope difference or prove the bounded gap locally. If a proof opens a separate theory, requires a new dependency or duplicates another unit, state the first missing lemma and the consumer it would unblock. Continue independent work and follow the [existing handoff procedure](../automation/workflows/parallel-workflow.md#choosing-the-next-assignment) for the blocked part. A failed search alone does not establish a blocker.

## Search by mathematical premise

The repository names below are discovery leads from a December 2026 contributor survey and the Hub index. Verify availability at a specific revision. No live branch, roadmap or registry result establishes compatibility.

| Need | Start with | Check before reuse |
| --- | --- | --- |
| Chapter 7 topology, proper maps, compact-open topology | Pinned Mathlib under `Topology`. Search `IsProperMap`, `IsClosedMap`, `ContinuousMap.curry` and the Book's topological pullbacks. | Separation assumptions, direction of base change and which projection is closed. |
| Covering and inductive dimension | Book §7.2.3 and Mathlib `smallInductiveDimension`. Search for the precise inequality under the required separation and countability hypotheses. | Distinguish covering dimension, small ind and large Ind, including the empty space convention. |
| Ordinary sites, sheafification and geometric examples | Mathlib `CategoryTheory/Sites` and `Topology/Sheaves`, then [Stacks](https://github.com/AxiomMath/Stacks), [Stacks and Moduli](https://github.com/JarodAlper/stacks-and-moduli) or [proétale](https://github.com/chrisflav/proetale) for the specific site. | Value category, topology, size and actual adjunction. An ordinary sheaf result alone cannot supply space-valued descent. |
| Space-valued descent and point sheaves | [Pinned Chapter 7 examples](lean-infty-prior-art.md#htt-search-order), then [SerrePositivity](https://github.com/unaoya/SerrePositivity) by number and [Tau Ceti](https://github.com/TauCetiProject/TauCeti) by construction. | Compare restriction maps, fibrancy and descent versus hyperdescent. Check the declaration behind each coverage label. |
| Joins, nerves, fibrations and model structures | [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial), [atoms-formal](https://github.com/Shamrock-Frost/atoms-formal), [Reedy](https://github.com/joelriou/reedy), [topological models](https://github.com/joelriou/topcat-model-category). | Variance, marked edges, lifting class and model structure. A Reedy lemma alone does not interpret C1. |
| Adjunctions, presentability, straightening | [Indexed declarations](lean-infty-prior-art.md), including SerrePositivity, Tau Ceti and [infinity-cosmos](https://github.com/emilyriehl/infinity-cosmos). | Check universe changes, finite versus general bases, mapping objects and the specified unit or counit. |
| Homological algebra, dg categories, derived examples | Mathlib, Stacks, [dg-lean](https://github.com/apellis/dg-lean) and [LeanCondensed](https://github.com/dagurtomas/LeanCondensed). | Grading, differentials, localization and the comparison to the chosen nerve. |
| Future HA leads only | [lean-operads](https://github.com/landonfox00/lean-operads), [ainfinity-lean](https://github.com/marco-david/ainfinity-lean), Tau Ceti and [formal-papers](https://github.com/google-deepmind/formal-papers) at an identified historical revision. | Check colors, coherence, symmetric actions and whether the result concerns chain complexes or infinity-operads. HA remains paused. |

For a specific unresolved statement, try [Loogle](https://loogle.lean-lang.org/) for type search and [Reservoir](https://reservoir.lean-lang.org/) for package discovery. Check a paper's own formalization or search [openai/math](https://github.com/openai/math) and [atlas-lean](https://github.com/facebookresearch/atlas-lean) by theorem name if relevant. Verify use restrictions before handling external code. Distinguish statements, roadmaps and proof ideas from checked proofs. Omit size rankings and unrelated flagship projects.

## Preserve the analytic target for mRsk

Keep the concrete proof in its native model. Where the consumer allows it, expose the needed universal property or equivalence with its actual maps and hypotheses. Keep auxiliary horn calculations local. Do not weaken a source theorem to obtain a convenient interface.

* For an ordinary prerequisite, use the pinned analytic library directly. No synthetic counterpart is required.
* For an external model, compare with the existing Book or Shared statement. A short comparison may suffice. If a model equivalence would be a project in itself, retain the proof idea and record the remaining gap. Avoid a separate mRsk bridge per provider.
* For a synthetic candidate, identify the analytic target and any existing comparison. Keep model validity, universes and additional assumptions visible. [Track 05](../blueprint/05-rzk-core-and-cctt-semantics.md) requires the checked C1 derivation and dependencies, its concrete interpretation and comparison with that same judgment. Lean export alone leaves the comparison open. Keep C1 and DiagramCalculus Mathlib-free. Do not start a new abstraction layer or wait for future transport to complete independent analytic work.

## Leave a reusable decision

Use the existing Issue or PR. Keep the Worker format and append only material evidence, such as the nearest failed match and the missing hypothesis. Record the search scope for misses. Refresh a prior note when the pin, consumer or evidence changes.

Example from the [Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/245a01366a6425728f7b0f8bd5d0e01b853c5422/docs/ledger.csv) at that revision:

`HTT 7.2.3.4 | separable metrizable coincidence ind = Ind = dim for n ≥ 1 | missing (Book@245a0136 already compares Mathlib ind and proves the zero-dimensional case)`

An external proof idea still leaves the Lean premise missing until checked. Apply the [external reuse checklist](../automation/policies/verification-gates.md#external-prior-art-reuse-checklist) to ports, including licensing, attribution, pinned build and axiom audit. Record local correctness and source applicability separately. Preserve ownership, independent review, freezes and pauses.
