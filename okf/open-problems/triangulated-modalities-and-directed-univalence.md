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

Exponentiation by the simplicial interval fails to preserve the pushout of the two triangles forming a square. Its identity square factors through neither triangle. Thus the ambient simplicial presheaf endofunctor lacks the right adjoint needed for a direct interpretation of tininess. The paper uses cubical spaces with injective fibrations and a stable correction for flat (Lemma 4.12 and Theorem 4.16). [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) still needs a comparison on the relevant simplicial objects with the Reedy model, respecting universe decoding, Shape, restrictions, substitution and the modal rules. The separate reflection experiment also needs its universal property.

[Cavallo, Riehl and Sattler §§5–6](https://arxiv.org/pdf/2607.02420) study directed univalence for a universal left fibration. To use this for the fork, compare the actual universe, crisp adjunction, interval and modal rules ([#1403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403)). A theorem about that fibration alone cannot witness all these inputs. Check the scope of the [conditional obstruction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709#issuecomment-7629960837) before excluding a candidate model.

## Blueprint Links

- [02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](../blueprint/02-fibrations-and-straightening.md)
- [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md)
- [Universe Hierarchy & Strict Stability](universe-hierarchy-and-strict-stability.md)
