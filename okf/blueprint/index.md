---
type: index
title: Bilingual Blueprint Index (HTT / HA / Synthetic–Analytic Bridge)
description: Mathematical-first dependency graph spanning Foundations & Models, Basic (∞,1)-Categories, Fibrations & Straightening, Higher Topos Theory (HTT), Higher Algebra (HA), and Stratified Rzk Core / CCTT Semantics.
tags:
  - blueprint
  - higher-topos-theory
  - higher-algebra
  - index
updated: "2026-12-13"
---

# Bilingual Blueprint (HTT / HA / Bridge)

Organized by **mathematical architecture** rather than individual repository layouts. Keep these hand-written Blueprint files **intentionally concise**: record only **capstone theorems, milestones, and Model/Hypotheses correspondence tables** here. For exhaustive per-file / per-declaration search across all submodules, query the machine-generated [`okf/generated/inventory.json`](../generated/index.md) (`python scripts/sync_inventory.py`) instead of hand-copying every lemma into Markdown.

## Mathematical Tracks

Use the [current queues](../generated/progress.md#work-queues) for assignments and the [Book ledger](../generated/progress.md#higher-topos-theory-in-lean) for source coverage. The table identifies mathematical dependencies. A checked result in one model still needs a comparison before it can be used in another.

| Track | Topic Node | Synthetic (Rzk) | Analytic (Lean 4) |
|---|---|---|---|
| **00** | [Foundations & Models of $(\infty,1)$-Categories](00-foundations-and-models.md) | `sHoTT` / RSTT / `simpliciality` (seeded) | Quasicategories and CSS defined. Compare the two models and their diagram limits (#31). |
| **01** | [Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md) | Proved in `rzk-formalizations` (adjunctions, limits, Quillen A, Kan, Beck–Chevalley, Fubini, weighted counit) | Proved `isFinal_constFunctor`, [Quillen’s Theorem A and its dual](https://github.com/higher-category-formalization/lean-formalizations/pull/509), and the corresponding colimit and limit restriction laws |
| **02** | [Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md) | Yoneda, covariant closures, `S-is-rezk-II` (`rzk-shott`); cartesian/cocartesian composition, full Quillen B, exponentiability, Segal telescopes & cocartesian Yoneda pullbacks (`rzk-formalizations` `20`–`99o`) | Left and right fibrations. Compare coherent Homs with point fibers (#725). |
| **03** | [Presentability & Higher Topos Theory (HTT)](03-presentability-and-htt.md) | Deeply seeded in `rzk-formalizations` (cocartesian/pushout/sequential descent, flattening, reflective colimits, Artin gluing `99f`–`99n`, marked localization) | Cardinal bounds and simplicial presentability. General presentability remains open. |
| **04** | [Stable $\infty$-Categories, $\infty$-Operads & Higher Algebra (HA)](04-higher-algebra.md) | Pointed structures and suspension–loop adjunction | Pointed quasicategories and fiber sequences. Check #29 before resuming. |
| **05** | [Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge](05-rzk-core-and-cctt-semantics.md) | Stratified Rzk in `rzk-lean-core` | [Standalone Lean 4 compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), soundness into CSS & comparison to quasicategories |

## Cross-Cutting Links

- [Organization & Repository Topology](../org/repository-topology.md)
- [Open Mathematical & Metatheoretic Problems](../open-problems/index.md)
