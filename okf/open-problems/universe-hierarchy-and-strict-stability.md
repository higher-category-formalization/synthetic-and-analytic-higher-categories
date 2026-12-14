---
type: open-problem
title: Universe Hierarchy, MPL Separation & Strict Stability of Restrictions
description: Open problems in extending Weinberger's (2026) strict stability of extension types to stratified universe hierarchies, multi-layer contexts, free-standing restrictions, and Lean concrete models.
status: open
priority: critical
tags:
  - open-problem
  - universe-hierarchy
  - strict-stability
  - bisimplicial-sets
updated: "2026-12-14"
rzk_refs:
  - external/rzk-formalizations/src/categories/05-quillen-theorem-a.rzk.md::is-weakly-contractible
lean_refs:
  - external/rzk-lean-core/RzkCore/Universe.lean::Level
  - external/rzk-lean-core/Semantics/CCTT.lean::UniverseStack
  - external/rzk-lean-core/Semantics/Bisimplicial.lean::BisimplicialSet
target_repo: rzk-lean-core
---

# Universe Hierarchy, MPL Separation & Strict Stability of Restrictions

## Context

Upstream Rzk still accepts `U : U` (and includes Hurkens's paradox). To obtain a sound, model-interpretable foundation in Lean, `RzkCore` stratifies object-level universes $\mathcal{U}_0 : \mathcal{U}_1 : \mathcal{U}_2 : \cdots$.

Meanwhile, Weinberger (*Strict stability of extension types*, TAC 2026) proved strict stability of extension types under substitution—resolving a gap left open in RS17 Appendix A.2—but under explicit scope restrictions: a **single fixed universe** and **fibrant shapes**.

## Open Subproblems

1. **Multi-universe strict stability**: Extending Weinberger (2026) and Lumsdaine–Warren local-universes strictification from a single universe to a cumulative (or explicit-lifting) hierarchy $p_i : \widetilde{\mathcal{U}}_i \to \mathcal{U}_i$ closed under $\Pi, \Sigma, \mathrm{Id}$, `shapePi`, and free-standing restrictions `Restrict`, strictly commuting with reindexing across the full 3-layer tower $A \twoheadrightarrow \Gamma \twoheadrightarrow \Phi \hookrightarrow I$.
2. **Non-fibrant shapes & faithful multi-layer contexts**: Reconciling Weinberger's fibrant-shape assumption with RSTT/Rzk's split cube/tope context $\Xi \mid \Phi \mid \Gamma$ where shapes arise as subobjects $\Phi \hookrightarrow I$.
3. **MPL vs internal object universes**: Kudasov–Sim–Ahrens (2026) introduce the Meta-theoretic Parameter Layer (MPL) for theorem schemas over arbitrary shapes/types. Clarifying how MPL interacts with object-level universe polymorphism—especially for definitions like `is-weakly-contractible` (`05-quillen-theorem-a.rzk.md`) that quantify over `(S : U)`—is needed to avoid accidentally collapsing universe levels when importing Yonoha's library.
4. **Lean host-universe encoding ($\omega$-tower vs finite stack)**: Lean's universe levels are not first-class `Nat` values and are non-cumulative. `Semantics.UniverseStack` uses finite stacks of height $N$ (following SynthLean/HoTTLean) so individual proofs can be interpreted concretely; constructing a single proof-relevant concrete bisimplicial model in Lean carrying a full $\omega$-hierarchy (e.g. via inaccessible cardinals / Grothendieck universes in Mathlib) remains a separate meta-theoretic target.
5. **Relative extension for the finite classifiers**. Small Reedy displays extend along the exterior boundary–horn generators with prescribed pullback and strict fiber bounds at every infinite cardinal $\kappa$. This gives fibrant classifiers of selected ordinal tables when $\kappa \le \mu$. For finite stacks, the gaps $2^{\kappa_i} < \kappa_j$ for $i < j$ and $2^{\kappa_i} < \mu$ at each level give strict nested decoding. The concrete shape and restriction structure for the decoded CCTT model is still required. Extension along arbitrary acyclic cofibrations with prescribed pullback and exact restriction of chosen codes remains unestablished. [Track 05](../blueprint/05-rzk-core-and-cctt-semantics.md) · [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690)

## Architectural Impact in This Repo

The actual Π projection has the ambient section adjunction, relative Reedy lifting and cartesian base change. At strongly inaccessible ambient μ, the selected product of two μ-small realized tables and its abstraction, bodies and application commute with substitution, with the dependent transports. At a supplied strongly inaccessible level, smallness of both inputs allows a code for that same table. The code decodes to that table and commutes with substitution and lifting to higher admissible levels. `OrdinalHierarchy.standard` supplies classifier gaps. The required ambient and level cardinals for the wider hierarchy and the remaining type formers stay open in #696. Comparison across allowed finite heights remains open in #700. [#1446 actual comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1446) · [#1454 selected tables](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1454) · [#1458 selected terms and codes](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1458) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

- The finite concrete specification uses the elegant Reedy classifier theorems for ordinary type formers and the fixed-shape extension theorem of Riehl–Shulman. It states the cardinal and split stability assumptions, separates the lower-universe code from inclusion of classifiers, and identifies the bidegree fiber equivalence needed to transport smallness under pullback. [Reviewed specification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/552#issuecomment-7627182917)
- Keep `RzkCore.Universe` fully polymorphic over `Level` in `rzk-lean-core`, while interpreting concrete proofs into `UniverseStack M N` for sufficient finite $N$.
- **Blueprint links**: [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md), [01. Basic $(\infty,1)$-Categories](../blueprint/01-infty-categories-basics.md), [03. Presentability & HTT](../blueprint/03-presentability-and-htt.md).
