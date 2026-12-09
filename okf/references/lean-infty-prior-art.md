---
type: reference
title: External Lean 4 (∞,1)-Category & HTT Prior Art
description: Curated reference map of external Lean 4 formalizations of Lurie's Higher Topos Theory, Kerodon, Land, Joyal model structure, and ∞-cosmoi for optional consultation, comparison, or audited reuse.
status: reference-snapshot
tags:
  - references
  - lean4
  - higher-topos-theory
  - quasicategories
  - infinity-cosmos
  - kerodon
updated: "2026-12-10"
---

# External Lean 4 $(\infty,1)$-Category & HTT Prior Art

> **Usage policy**: None of these repositories are hard dependencies of `higher-category-formalization`. They are catalogued so human contributors and LLM agents can decide case-by-case whether to reference, compare statements/hypotheses against, or (after independent build, license, and `#print axioms` / `sorry` audits) reuse components.

Snapshot status as of **2026-12-10** (based on public sources and coverage tables; independent local rebuilds and axiom audits have not been run in this hub).

## 1. Lurie's *Higher Topos Theory* & *Kerodon*

### `unaoya/SerrePositivity`
Broadest public Lean 4 coverage of HTT / Kerodon quasicategory theory (as of its 2026-11-11 audit: out of 1,730 numbered HTT items, 192 matched declarations, 50 in pinned Mathlib, 291 partial matches).
- **HTT coverage summary**: <https://github.com/unaoya/SerrePositivity/blob/main/research/htt-coverage/review/summary.md>
- **HTT Ch. 3 coverage table** (notes HTT Thm. 3.2.0.1 marked simplicial sets Quillen equivalence is still open there): <https://github.com/unaoya/SerrePositivity/blob/main/research/htt-coverage/review/ch3.csv#L45>
- **Yoneda embedding fully faithful** (small quasicategories): <https://github.com/unaoya/SerrePositivity/blob/main/SerrePositivity/InfinityCategories/Kerodon/TheYonedaEmbedding/TheYonedaEmbedding/YonedaInfinityFullyFaithful.lean#L76>
- **Adjoint Functor Theorem** (HTT Cor. 5.5.2.9, presentable $\infty$-categories): <https://github.com/unaoya/SerrePositivity/blob/main/SerrePositivity/InfinityCategories/Kerodon/LargeInfinityCategories/PresentableInfinityCategories/AdjointFunctorTheorem.lean#L30>
- **Space-valued Left Straightening** ($\mathrm{LFib}(B) \simeq \mathrm{Fun}(B, \mathcal{S})$ for small quasicategory $B$): <https://github.com/unaoya/SerrePositivity/blob/main/SerrePositivity/InfinityCategories/Kerodon/FibrationsOfInfinityCategories/ClassificationOfCocartesianFibrations/LeftStraighteningInfinityEquivalence.lean#L51>
- **$\mathrm{Cat}_\infty$-valued straightening over finite simplices $\Delta^n$**: <https://github.com/unaoya/SerrePositivity/blob/main/SerrePositivity/InfinityCategories/Kerodon/FibrationsOfInfinityCategories/ClassificationOfCocartesianFibrations/FiniteSimplexEquivalence.lean#L59>
- **Relevant Blueprint tracks**: [Track 01](../blueprint/01-infty-categories-basics.md), [Track 02](../blueprint/02-fibrations-and-straightening.md), [Track 03](../blueprint/03-presentability-and-htt.md).

### `yun2liu3/lean4-simplicial`
Standalone Lean 4 library explicitly referencing HTT and Kerodon: joins, slices/coslices, left/right fibrations, Joyal's special outer horn theorem, and **HTT Thm. 4.1.3.1 (Joyal's Quillen Theorem A) in both directions**.
- **README**: <https://github.com/yun2liu3/lean4-simplicial/blob/main/README.md>
- **Module contents**: <https://github.com/yun2liu3/lean4-simplicial/blob/main/docs/CONTENTS.md>
- **HTT declaration index**: <https://github.com/yun2liu3/lean4-simplicial/blob/main/SimplicialHomotopy/Cofinal/HTT.lean>
- **Quillen's Theorem A proof**: <https://github.com/yun2liu3/lean4-simplicial/blob/main/SimplicialHomotopy/Cofinal/TheoremA.lean#L119>
- **Relevant Blueprint tracks**: [Track 01](../blueprint/01-infty-categories-basics.md), [Track 02](../blueprint/02-fibrations-and-straightening.md).

## 2. Mathlib4 Core & Land's *Introduction to Infinity-Categories*

### Mathlib4 & Jack McKoen (`mckoen/quasicategory`)
**Land Cor. 1.3.38 / HTT Prop. 1.2.7.3(1)** is already in Mathlib4: for a simplicial set $K$, if $X$ is a quasicategory (resp. Kan complex) then the internal hom $X^K$ is a quasicategory (resp. Kan complex).
- **Mathlib4 (`Quasicategory` internal hom)**: <https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/AlgebraicTopology/SimplicialSet/AnodyneExtensions/Inner/PushoutProduct.lean#L156>
- **Mathlib4 (`KanComplex` internal hom)**: <https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/AlgebraicTopology/SimplicialSet/AnodyneExtensions/Inner/PushoutProduct.lean#L159>
- **Jack McKoen's repository**: <https://github.com/mckoen/quasicategory>
- **Land PDF (Cor. 1.3.38)**: <https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Land-Cat.pdf#page=86>
- **Relevant Blueprint tracks**: [Track 00](../blueprint/00-foundations-and-models.md), [Track 01](../blueprint/01-infty-categories-basics.md).

### `jeffrey-dot-li/lean-homology`
Follows Land Ch. 1 (§1.1: simplex category, presheaves, Yoneda, colimits of representables) with Mathlib `#check`/`#print` and short proofs (note: Lemma 1.1.21 still has `sorry`).
- **Ch. 1 Lean file**: <https://github.com/jeffrey-dot-li/lean-homology/blob/main/HomologyLean/InfinityCategories/Ch1.lean>

## 3. Related Lean 4 Infrastructure & Model Comparisons

### `TauCetiProject/TauCeti`
Proves that the homotopy coherent nerve of a locally Kan simplicial category is a quasicategory (**HTT Prop. 1.1.5.10**) and uses it to construct $\mathrm{Cat}_\infty$.
- **Homotopy coherent nerve**: <https://github.com/TauCetiProject/TauCeti/blob/main/TauCeti/AlgebraicTopology/SimplicialNerve/Quasicategory.lean#L49>
- **Construction of $\mathrm{Cat}_\infty$**: <https://github.com/TauCetiProject/TauCeti/blob/main/TauCeti/AlgebraicTopology/Quasicategory/CatInfty.lean>
- **Relevant Blueprint tracks**: [Track 00](../blueprint/00-foundations-and-models.md), [Track 02](../blueprint/02-fibrations-and-straightening.md).

### `Shamrock-Frost/atoms-formal`
Constructs the **Joyal model structure** on simplicial sets, proves its fibrant objects are quasicategories, and establishes a Quillen equivalence with the model structure for diagrammatic $(\infty,1)$-categories.
- **Joyal model structure**: <https://github.com/Shamrock-Frost/atoms-formal/blob/main/Atoms/Homotopical/Simplicial/Joyal.lean#L44>
- **Quillen equivalence comparison**: <https://github.com/Shamrock-Frost/atoms-formal/blob/main/Atoms/Diagrammatic/Joyal/Comparison.lean#L60>
- **Relevant Blueprint tracks**: [Track 00](../blueprint/00-foundations-and-models.md).

### `emilyriehl/infinity-cosmos` (Riehl–Carneiro–Verity)
Model-independent $\infty$-cosmos framework in Lean 4 (`CategoryTheory.InfinityCosmos` defined; verifying the quasicategory cosmos axioms is tracked as in-progress in its blueprint).
- **$\infty$-cosmos definition**: <https://emilyriehl.github.io/infinity-cosmos/blueprint/sec-cosmos.html>
- **Quasicategory example status**: <https://emilyriehl.github.io/infinity-cosmos/blueprint/sec-examples.html>
- **Relevant Blueprint tracks**: [Track 00](../blueprint/00-foundations-and-models.md).
