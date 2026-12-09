---
type: open-problem
title: Triangulated Modalities (♭, ᵒᵖ), Tiny Interval & Directed Univalence Semantics
description: Open semantic and type-theoretic problems for extending CCTTWithShapes and stratified Rzk Core to cover kotonagusi/sHoTT's triangulated layer (flat/opposite modalities, tiny interval, amazing covariance, S-is-rezk-II).
status: open
priority: high
tags:
  - open-problem
  - directed-univalence
  - modalities
  - tiny-interval
  - triangulated
updated: "2026-12-10"
rzk_refs:
  - external/rzk-shott/src/triangulated/01-tiny.rzk.md::rar
  - external/rzk-shott/src/triangulated/04-amazing-covariant.rzk.md::is-a-cov
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::dirglue
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S-is-rezk-II
  - external/rzk-shott/src/triangulated/06-simpliciality.rzk.md::simp-monad
lean_refs:
  - external/rzk-lean-core/RzkCore/Syntax.lean::Modality
  - external/rzk-lean-core/Semantics/CCTT.lean::CCTTWithShapes
target_repo: rzk-lean-core
---

# Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence Semantics

## Context

`external/sHoTT-kotonagusi` (`fix/covariant-closures`, `src/triangulated/`) goes well beyond base RSTT: it formalizes Gratzer–Weinberger–Buchholtz's (GWB) directed univalence (`S-is-rezk-II`) using crisp/flat (`♭`) and opposite (`ᵒᵖ`) modalities, a tiny cubical interval `𝕀` equipped with an amazing right adjoint `rar`, amazing covariance `is-a-cov`, and a simpliciality reflection (`simp-monad`).

## Open Subproblems

1. **Modal CCTT with shapes (`♭` and `ᵒᵖ`)**: Integrating cohesive/crisp (`♭`) and involutive (`ᵒᵖ`) modalities with `CCTTWithShapes` so that modal context restrictions, `b-extract`, and `op-ext-commute-equiv` are modeled strictly alongside free-standing restrictions and coercive subtyping.
2. **Stratified directed univalence (`S` without `U : U`)**: In `05-diruniv.rzk.md`, `S := Σ (A : U), is-a-cov A` lives in the same unstratified `U`. Formulating and proving `S_i : U_{i+1}` (with directed univalence for `S_i` at each universe level $i$) and verifying its semantics in a Reedy-fibrant / triangulated bisimplicial (or cubical-simplicial) model without resizing inconsistency is open.
3. **Concrete model for tiny interval `𝕀` + `rar` + `simp-monad`**: Standard bisimplicial sets model RSTT, whereas `triangulated/` assumes a cubical interval `𝕀` that is tiny (so `(-)^𝕀` has a right adjoint `rar`) together with a simpliciality localization (`totality-shape`, `is-simplicial`). Reconciling this presheaf/triangulated model with the bisimplicial model used for Yonoha's pure RSTT library requires an explicit semantic comparison.
4. **Conversion & stuck terms in `dirglue`**: Commit history in `kotonagusi/sHoTT` notes stuck terms encountered during `diruniv` development; characterizing the exact definitional computation rules needed for `dirglue` and `rar` under boundary conditions is open.

## Blueprint Links

- [02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](../blueprint/02-fibrations-and-straightening.md)
- [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md)
- [Universe Hierarchy & Strict Stability](universe-hierarchy-and-strict-stability.md)
