---
type: index
title: Bilingual Blueprint Index (HTT / HA / Synthetic–Analytic Bridge)
description: Mathematical-first dependency graph spanning Foundations & Models, Basic (∞,1)-Categories, Fibrations & Straightening, Higher Topos Theory (HTT), Higher Algebra (HA), and Stratified Rzk Core / CCTT Semantics.
tags:
  - blueprint
  - higher-topos-theory
  - higher-algebra
  - index
updated: "2026-12-10"
---

# Bilingual Blueprint (HTT / HA / Bridge)

Organized by **mathematical architecture** rather than individual repository layouts. Keep these hand-written Blueprint files **intentionally concise**: record only **capstone theorems, milestones, and Model/Hypotheses correspondence tables** here. For exhaustive per-file / per-declaration search across all submodules, query the machine-generated [`okf/generated/inventory.json`](../generated/index.md) (`python scripts/sync_inventory.py`) instead of hand-copying every lemma into Markdown.

## Mathematical Tracks

| Track | Topic Node | Synthetic (Rzk) | Analytic (Lean 4) |
|---|---|---|---|
| **00** | [Foundations & Models of $(\infty,1)$-Categories](00-foundations-and-models.md) | `sHoTT` / RSTT / `simpliciality` (seeded) | Mathlib `Quasicategory` + CSS (planned) |
| **01** | [Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md) | Proved in `rzk-formalizations` (adjunctions, limits, Quillen A, Kan, Beck–Chevalley, Fubini, weighted counit) | **Milestone 1 proved** (`isFinal_constFunctor` on Mathlib `v4.35.0`); next: Quasicategory cofinality (#2) |
| **02** | [Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md) | Yoneda, covariant closures, `S-is-rezk-II` (`rzk-shott`); cartesian/cocartesian composition, full Quillen B, exponentiability, Segal telescopes & cocartesian Yoneda pullbacks (`rzk-formalizations` `20`–`99o`) | Planned (HTT Ch. 2–3) |
| **03** | [Presentability & Higher Topos Theory (HTT)](03-presentability-and-htt.md) | Deeply seeded in `rzk-formalizations` (cocartesian/pushout/sequential descent, flattening, reflective colimits, Artin gluing `99f`–`99n`, marked localization) | Planned (HTT Ch. 5–7) |
| **04** | [Stable $\infty$-Categories, $\infty$-Operads & Higher Algebra (HA)](04-higher-algebra.md) | Planned | Planned (HA Ch. 1–7) |
| **05** | [Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge](05-rzk-core-and-cctt-semantics.md) | Target: `rzk-lean-core` (Path 2) | Soundness into CSS & comparison to Quasicategories |

## Cross-Cutting Links

- [Organization & Repository Topology](../org/repository-topology.md)
- [Open Mathematical & Metatheoretic Problems](../open-problems/index.md)
