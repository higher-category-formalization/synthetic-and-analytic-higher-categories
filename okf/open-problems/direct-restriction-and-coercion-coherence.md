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

At the same level and height, pull back the actual endpoint union along the telescope projection. The two endpoint preimages cover the face with empty intersection. The typed `recOr` glues the older section on the zero preimage and the newer section on the one preimage, and computes on any test factoring through either piece. Pullback along the actual assignment, using the face square and the transported ambient type square, gives the #1486 typed boundary. [Cover and branch equations](https://github.com/higher-category-formalization/rzk-lean-core/blob/c9837ab91949ee27826e4b1a995f0ce3b5fc0394/Bridge/RzkBridge/IntervalBoundary.lean#L25-L114) · [Typed boundary comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/c9837ab91949ee27826e4b1a995f0ce3b5fc0394/Bridge/RzkBridge/IntervalBoundary.lean#L141-L178) · [#1495](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1495)

The chosen telescope restriction code uses level-zero smallness from decoding and horizontal Reedy closure for the glued boundary. Under the actual assignment its code and decoded table agree with those of #1486. Forgetting commutes with substitution along the transported comparison, including on arbitrary sections over the assignment. The one-way map to agreeing ambient sections gives the equal-color criterion, and a mixed assignment rules out global sections of the chosen telescope restriction. [Code and forgetting comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/6a0e859139c358dd5e27e4ebeddceba45f60dea6/Bridge/RzkBridge/IntervalRestriction.lean#L49-L108) · [Section criterion](https://github.com/higher-category-formalization/rzk-lean-core/blob/6a0e859139c358dd5e27e4ebeddceba45f60dea6/Bridge/RzkBridge/IntervalRestriction.lean#L110-L132) · [#1500](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1500)

At `Verify.limits`, the exact [#1402 expression](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) has a checked level-zero restriction formation using the empty-overlap certificate. The actual `InterpretedTelescope.lookup` reads `A`, `x` and `y` at indices 2, 1 and 0, and the tagged results recover the chosen code and values under the assignment. Given the value laws and a product comparison, the external case split supplies pointwise membership of a trace. The selected restriction has no global section, so realization of every such trace at this one type is impossible there. [Formation and trace](https://github.com/higher-category-formalization/rzk-lean-core/blob/1859ce26055c962ccee0ee430ecd58d3df699598/Bridge/RzkBridge/IntervalObstruction.lean#L19-L85) · [Telescope lookup](https://github.com/higher-category-formalization/rzk-lean-core/blob/1859ce26055c962ccee0ee430ecd58d3df699598/Bridge/RzkBridge/IntervalObstruction.lean#L94-L167) · [#1503](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1503)

Incompatibility for a proposed `Presentation` remains **Conditional** on the explicit comparison. A one-way map from reindexed sections to the selected mixed restriction suffices. Strict equality of the proposed partial interpreter outputs with the chosen context and type, transported along split-category equality, is also ruled out. The syntactic judgments cover type formation and typing of the variables and boundary. [Conditional incompatibility](https://github.com/higher-category-formalization/rzk-lean-core/blob/1859ce26055c962ccee0ee430ecd58d3df699598/Bridge/RzkBridge/IntervalObstruction.lean#L169-L229) · [Riehl–Shulman, Appendix A.1–A.6 and A.9](https://arxiv.org/pdf/1705.07442v5#page=64) · [#1402 audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) · [One-way comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/d93f3d6dbf7ffee0fb0bd210d46316d4fbeb27c0/Bridge/RzkBridge/DecodedInterval.lean#L98-L114)

The partial evaluator for the raw `recOr` accepts the zero and one guards in that order and reads the branch variables from the two element slots of the actual telescope. Typed descent computes the boundary on arbitrary tests into the face, including tests that meet both sides. Precomposition of tests commutes with evaluation. The side equations recover the corresponding variable, and the actual assignment yields the original or swapped endpoint prescription according to the branch order. A derivable expression with reversed guards is outside this evaluator’s supported fragment. [Raw evaluation and test equations](https://github.com/higher-category-formalization/rzk-lean-core/blob/bb3a19a1b4896ca38810efc953c5dec91bfa23f3/Bridge/RzkBridge/IntervalRecOr.lean#L63-L113) · [Assigned prescriptions](https://github.com/higher-category-formalization/rzk-lean-core/blob/bb3a19a1b4896ca38810efc953c5dec91bfa23f3/Bridge/RzkBridge/IntervalRecOr.lean#L115-L154) · [#1504](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1504)

[#1510](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1510) tracks evaluation of the enclosing raw restriction and its code, decoding and forgetting under changes of test. Coherent general evaluation and concrete applicability remain **Unverified** in #703. [Riehl–Shulman, Appendix A.1–A.6 and A.9](https://arxiv.org/pdf/1705.07442v5#page=64) · [#1402 audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) · [One-way comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/d93f3d6dbf7ffee0fb0bd210d46316d4fbeb27c0/Bridge/RzkBridge/DecodedInterval.lean#L98-L114) · [#703 next comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703#issuecomment-7694456635)

- **Short-term pragmatic anchor**: Work inside `SplitComprehensionCat` (`CCTTsplit`) inside `rzk-lean-core` and prove coherence on the core fragment needed for Track 01–02 synthetic proofs.
- **Blueprint links**: [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md), [01. Basic $(\infty,1)$-Categories](../blueprint/01-infty-categories-basics.md).
