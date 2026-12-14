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

- **Bounded interpretation.** The decoded two-point restriction over the horizontal edge has a section exactly when its endpoint colors agree at `[0]` and height three. The actual telescope substitution computes the code and both ordinary term lookups, including after test precomposition. The substituted face, glued boundary, restriction code and forgetting compare to the chosen two-point fixture. The checked bounded formation and telescope lookups support a pointwise trace obstruction. The result for a proposed presentation is conditional on the explicit comparison to the chosen interpretation. The partial syntax-directed evaluator computes the raw two-variable boundary on arbitrary tests into the face and respects precomposition. The enclosing raw restriction has a selected code, decoded table and forgetting equation under arbitrary changes of test. In the extended telescope, the checked raw coercion respects substitution and computes the weakened boundary on every test reaching the face. Relative Reedy dependent products are available, with selected tables and term substitution at a strongly inaccessible ambient bound and level codes under separate level bounds. Coherence and concrete validity remain open before transfer to finality. [#1486 geometry](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1486) · [#1492 substitution](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1492) · [#1495 boundary](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1495) · [#1500 restriction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1500) · [#1503 obstruction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1503) · [#1504 boundary evaluation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1504) · [#1510 restriction evaluation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1510) · [#1512 extended coercion](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1512) · [#1458](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1458) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696) · [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) · [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707)
- **Modal interpretation.** The reviewed tiny-interval audit identifies the conditional simplicial obstruction and the failure of the lattice binder comparison across modes. Resolve the crisp class and higher-level size requirements, then combine the model laws and reachable assumptions in the actual interpretations. [#1403 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801) · [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) · [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710) · [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711)
- **Source acceptance.** Successful ordinary and ordered G0.1 checks entail independent source judgments on the original bytes with exact checked footprints. Extend executable elaboration and source-linked certificates to the broader language and import closures, then connect their checked judgments to model validity. [#1374](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1374) · [#1410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1410) · [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708) · [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712)

## Problem Catalog

1. [Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity](direct-restriction-and-coercion-coherence.md) — `priority: critical` (Path 2 core)
2. [Universe Hierarchy, MPL Separation & Strict Stability of Restrictions](universe-hierarchy-and-strict-stability.md) — `priority: critical` (Stratified core + concrete model)
3. [Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence Semantics](triangulated-modalities-and-directed-univalence.md) — `priority: high` (`kotonagusi/sHoTT` track)
4. [Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms](normalization-and-tope-conversion.md) — `priority: medium` (Metatheory & Palomar axiom hygiene)
