---
type: open-problem
title: Triangulated Modalities (♭, ᵒᵖ), Tiny Interval & Directed Univalence Semantics
description: Open semantic and type-theoretic problems for extending CCTTWithShapes and stratified Rzk Core to cover the organizational sHoTT fork’s triangulated layer (flat/opposite modalities, tiny interval, amazing covariance, S-is-rezk-II).
status: open
priority: high
tags:
  - open-problem
  - directed-univalence
  - modalities
  - tiny-interval
  - triangulated
updated: "2026-12-14"
rzk_refs:
  - external/rzk-shott/src/triangulated/01-tiny.rzk.md::rar
  - external/rzk-shott/src/triangulated/04-amazing-covariant.rzk.md::is-a-cov
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::dirglue
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::dua
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S-is-rezk-II
  - external/rzk-shott/src/triangulated/06-simpliciality.rzk.md::simp-monad
lean_refs:
  - external/rzk-lean-core/RzkCore/Syntax.lean::Modality
  - external/rzk-lean-core/Semantics/CCTT.lean::CCTTWithShapes
target_repo: rzk-lean-core
---

# Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence Semantics

## What the fork proves

The [organizational fork](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L817-L822) packages directed univalence in `dua`, with `dirglue` as its forward map. The later `S-is-rezk-II` combines the Segal proof with a comparison of paths, isomorphisms and equivalences. See [Gratzer, Weinberger and Buchholtz v2](https://arxiv.org/abs/2407.09146v2), Theorem 6.13 and Corollary 6.18. Simpliciality of S is another result, Lemma 6.19. The [source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/667) found no dependency path from the Rezk proof to the later `simp-monad` postulates. Exact elaborated support remains open.

## What to check first

1. **Modal lookup.** [#694](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/694) should distinguish a crisp variable from an ordinary one under a flat lock and preserve this distinction through substitution. The fork's `b-total-shape-ind` uses a named motive and one nonrecursive point. Both pinned checkers accept it. Keep the [#378 restrictions](https://github.com/rzk-lang/rzk/pull/378) on recursive matches and sharp coverage. A sharp cover can choose different faces at different vertices.
2. **Interval separation.** [#695](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/695) must keep the ordered interval `2` separate from the bounded distributive lattice `𝕀` in `ar`. Admit the inclusion of `2` into `𝕀` used by `dirglue` and reject implicit coercion in the reverse direction. Incomparable coordinate projections of the square obstruct unconditional totality. Check endpoint reversal and exchange of meet and join under opposition. The guarded zero face in `dirglue` uses the opposite of a one-face argument.
3. **Size and assumptions.** For S classifying small types, check the successor universe and the levels of the amazing predicate and its transpose. Retain FunExt, WeakFunExt, ExtExt where used, univalence, the flat and opposite path comparisons, the crisp adjunction data for `rar`, cube separation and the fork's monotonicity postulate as explicit obligations until discharged.

## Model comparison

**Conditional simplicial obstruction.** On a full class with crisp codes and full boxed mapping spaces, the transpose induces the external right adjoint when it computes exponentiation with coherent counit action and both operations land in the class. The square test also requires the relevant colimits to be computed in the ambient category. In simplicial presheaves the square is a pushout of two triangles along the diagonal. At `[1]` the comparison from the pushout after exponentiating misses the identity square, which factors through neither triangle. The stronger density argument also requires the small representable presentations and pointwise colimits in scope. These tests constrain the stated interpretations under their hypotheses. [#1403 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801)

**Cubical source result and first mixed failure.** GWB v2 obtains the ambient cubical right adjoint by coordinate shift and right Kan extension in the injective model, with a pullback-stable correction for flat. The fork uses a directed interval `2` and a separate lattice interval `𝕀`. Any comparison must preserve that inclusion and the lattice binder. In the mixed probe, restricting `D^I` gives two global points, while exponentiating after restriction gives three. Pure cubes also miss the generic directed edge in the boundary-inclusion test. Applying that second failure to the fork's cube-detection postulate requires the corresponding crisp `Shape` objects, map, cube powers and full boxed mapping spaces. [GWB v2, §§3–4](https://arxiv.org/abs/2407.09146v2) · [#1403 mixed tests](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801)

**Size and transfer.** The transpose uses crisp codes for `Uᵢ`, `Propᵢ` and the universal family at an adequate higher level. The resulting predicate needs its own smallness proof. At level `i`, an `is-a-cov` classifier places `S` in `i+1` in the audited scenario, with level-preserving flat and admissible introduction still required for `S-b`. CRS v1 uses a type-theoretic model topos, structured Reedy left fibrations and a common sufficiently large regular cardinal for the fibration and left-fibration universes. The model-topos comparison in Theorem 4.4.4 uses a fibration-extensive presentation. Theorem 6.2.5 gives the pointwise classifier equivalence natural up to homotopy in simplicial objects of the presented ∞-topos. Fork applicability remains **Unverified**. Compare the interval action first, then match `S`, decoding, the actual glue maps and both inverse homotopies with the chosen universe and base changes. Track the modal model in #709, a common interpretation in #710, actual root dependencies in #711 and height and lift stability in #700. [Reviewed size note](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801) · [CRS v1](https://arxiv.org/abs/2607.02420v1) · [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) · [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710) · [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

The Phase I external classifier audit uses small vertical Reedy displays, prescribed recoding at the boundary and generic parameter choices at the next level. A comparison with the chosen Lean universe requires the relative recoding and the actual transport action at those levels. The moving-source and export arguments then require the all-target test and the comparison on the specified cell. Track those obligations in #709–#711 and #715. [Reviewed model scope](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561#issuecomment-7727105405)

## Blueprint Links

- [02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](../blueprint/02-fibrations-and-straightening.md)
- [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md)
- [Universe Hierarchy & Strict Stability](universe-hierarchy-and-strict-stability.md)
