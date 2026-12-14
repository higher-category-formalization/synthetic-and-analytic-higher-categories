---
type: open-problem
title: Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity
description: Open problems in giving direct CCTT-based semantics to Rzk's free-standing restriction types and coercion-free subtyping, and resolving the general RSTT conservativity conjecture.
status: open
priority: critical
tags:
  - open-problem
  - cctt
  - restriction-types
  - coercive-subtyping
  - conservativity
updated: "2026-12-14"
rzk_refs: []
lean_refs:
  - external/rzk-lean-core/RzkCore/Syntax.lean::Expr
  - external/rzk-lean-core/RzkCore/Judgment.lean::Derivable
  - external/rzk-lean-core/Semantics/CCTT.lean::SplitComprehensionCat
  - external/rzk-lean-core/Semantics/CCTT.lean::CCTTWithShapes
target_repo: rzk-lean-core
---

# Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity

## Context

Unlike Riehl–Shulman's RSTT (where extension types bundle a shape-function with a boundary condition), Rzk splits extension types into:
1. Shape function types (`shapePi`)
2. Free-standing restriction types $A[\phi \mapsto a]$ (`Expr.restrict`), coupled with coercion-free subtyping (e.g., forgetting a restriction $A[\phi \mapsto a] \le A$ or shrinking a shape).

Path 2 models these directly via `CCTTWithShapes` (inspired by Najmaei–van der Weide–Ahrens–North, *From Semantics to Syntax: A Type Theory for Comprehension Categories*, POPL 2026, and Ahrens's Nov 2026 restriction/subtyping problem).

## Open Subproblems

1. **Direct semantics of free-standing restrictions**: Kudasov–Sim–Ahrens (2026) explicitly leave direct semantics for Rzk's split constructors open. A free-standing restriction $A[\phi \mapsto a]$ constrains the *ambient* cube/tope context rather than introducing a local shape binder; characterizing which comprehension-category-with-shapes axioms are necessary and sufficient to interpret arbitrary nested restrictions remains open.
2. **Which Rzk subtyping rules are derivable in CCTT**: Determining precisely which subtyping rules of Rzk (forgetting restrictions, shape narrowing, covariance/contravariance through $\Pi$, $\Sigma$, `shapePi`) arise canonically from type morphisms `TyHom A B` in `CCTTWithShapes`.
3. **Coercion coherence & erasure**: Rzk's surface syntax is coercion-free, whereas CCTT carries explicit proof-relevant coercions $\Gamma \vdash A \le_c B$. To soundly verify surface Rzk terms via CCTT, we must construct coercions from subtyping derivations and prove **coherence**: any two subtyping derivations between the same types induce equal semantic morphisms (and preserve substitution and boundary reduction).
4. **General RSTT conservativity conjecture**: Kudasov–Sim–Ahrens (2026) prove conservativity of declarative Rzk over RSTT only for a restricted fragment; the general case (and full machine-checked back-translation / coercion coherence) remains open.
5. **Non-split vs split CCTT coherence**: `CCTTsplit` assumes strict substitution (`reindexTy_comp`), whereas general non-split CCTT coherence is still open in the POPL 2026 paper.

## Architectural Impact in This Repo

[Typed restrictions](https://github.com/higher-category-formalization/rzk-lean-core/pull/136) cover specific horizontal boundaries and chosen reindexing. At `[0]` and height three, `DecodedInterval.section_iff` applies to the selected level-zero code for the constant Boolean display on the horizontal edge. Its decoded restriction has a section exactly when the prescribed endpoint colors agree. Either mixed prescription is legal on the actual disjoint union, and each endpoint restriction separately has a section. Transport through decoding and forgetting give an agreeing ambient section. Its naturality on the identity edge forces equality, and constant sections extend the equal colors. The fixture uses `OrdinalHierarchy.standard` at height three. [Geometric calculation](https://github.com/higher-category-formalization/rzk-lean-core/blob/d93f3d6dbf7ffee0fb0bd210d46316d4fbeb27c0/Bridge/RzkBridge/DecodedInterval.lean#L24-L96) · [Both independent reviews](https://github.com/higher-category-formalization/rzk-lean-core/pull/159#issuecomment-7693211861)

The walking-arrow calculation is **Source-faithful** for the scoped geometry. A.10 and A.16 use a fresh shape variable. For the free-standing restriction in the existing context, the pointwise realization law analyzed in #1402 would force a section. At `[0]` and height three, the actual substitution into `A : U₀, x : A, y : A` is defined by pairing over the identity of the horizontal edge. The composite projection recovers the edge. Evaluation computes the code after both weakenings and the two selected constant sections in order after transport along the decoded type equality. These code and term calculations also hold after arbitrary test precomposition. [Actual assignment and lookups](https://github.com/higher-category-formalization/rzk-lean-core/blob/b0f38d1ce1baef121453253c5024e337d750d5a2/Bridge/RzkBridge/IntervalTelescope.lean#L93-L198) · [#1492](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1492)

Applying the obstruction remains **Conditional** on a one-way map from sections of the interpreted restriction to agreeing sections of the Boolean display. Equality of the substituted restriction codes suffices for that map. [#1495](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1495) tracks the next comparison of the substituted face and its `recOr` boundary. The free-standing restriction and its forgetting map still require comparison. Concrete applicability and coherent evaluation beyond the established operations remain **Unverified** in #703. [Riehl–Shulman, Appendix A.1–A.6 and A.9](https://arxiv.org/pdf/1705.07442v5#page=64) · [#1402 audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) · [One-way comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/d93f3d6dbf7ffee0fb0bd210d46316d4fbeb27c0/Bridge/RzkBridge/DecodedInterval.lean#L98-L114) · [#703 next comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703#issuecomment-7693529528)

- **Short-term pragmatic anchor**: Work inside `SplitComprehensionCat` (`CCTTsplit`) inside `rzk-lean-core` and prove coherence on the core fragment needed for Track 01–02 synthetic proofs.
- **Blueprint links**: [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md), [01. Basic $(\infty,1)$-Categories](../blueprint/01-infty-categories-basics.md).
