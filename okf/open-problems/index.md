---
type: index
title: Open Mathematical & Metatheoretic Problems
description: Catalog of open mathematical, type-theoretic, and semantic problems surrounding Path 2 (CCTT direct restriction semantics), universe hierarchies, strict stability, directed univalence, and normalization.
tags:
  - open-problems
  - cctt
  - semantics
  - rzk
updated: "2026-12-14"
---

# Open Mathematical & Metatheoretic Problems (Path 2 & Beyond)

Because `synthetic-and-analytic-higher-categories` adopts **Path 2 (direct CCTT / comprehension-category semantics for Rzk's restrictions and coercive subtyping)** alongside stratified universes and the triangulated / directed-univalence track, several genuine open mathematical and metatheoretic problems sit directly on the critical path.

Rather than hiding these behind silent axioms, we track them here as first-class OKF nodes linked directly to the [Bilingual Blueprint](../blueprint/index.md).

## Which claims depend on these problems?

Distinguish an open problem in the literature from an outstanding construction in this project. Record the scope of any solution and recheck the consumer against the same model and size bounds. The [source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) tracks comparisons that can proceed alongside Lean implementation.

- **Bounded interpretation.** The reviewed walking-arrow audit identifies a conditional obstruction to pointwise trace realization. Relative Reedy dependent products are available. Their selected ordinal tables reindex strictly at a strongly inaccessible ambient bound. Complete the selected restriction comparison, level codes and selected product term equations, and concrete validity before applying the interpretation to finality. [#1402 audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) · [#1435](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1435) · [#1454](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1454) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696) · [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) · [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707)
- **Modal interpretation.** The reviewed tiny-interval audit identifies the conditional simplicial obstruction and the failure of the lattice binder comparison across modes. Resolve the crisp class and higher-level size requirements, then combine the model laws and reachable assumptions in the actual interpretations. [#1403 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801) · [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) · [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710) · [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711)
- **Source acceptance.** Successful ordinary and ordered G0.1 checks entail independent source judgments on the original bytes with exact checked footprints. Extend executable elaboration and source-linked certificates to the broader language and import closures, then connect their checked judgments to model validity. [#1374](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1374) · [#1410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1410) · [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708) · [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712)

## Problem Catalog

1. [Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity](direct-restriction-and-coercion-coherence.md) — `priority: critical` (Path 2 core)
2. [Universe Hierarchy, MPL Separation & Strict Stability of Restrictions](universe-hierarchy-and-strict-stability.md) — `priority: critical` (Stratified core + concrete model)
3. [Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence Semantics](triangulated-modalities-and-directed-univalence.md) — `priority: high` (`kotonagusi/sHoTT` track)
4. [Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms](normalization-and-tope-conversion.md) — `priority: medium` (Metatheory & Palomar axiom hygiene)
