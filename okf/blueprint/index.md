---
type: index
title: Bilingual Blueprint Index (HTT / HA / Synthetic–Analytic Bridge)
description: Mathematical-first dependency graph spanning Foundations & Models, Basic (∞,1)-Categories, Fibrations & Straightening, Higher Topos Theory (HTT), Higher Algebra (HA), and Stratified Rzk Core / CCTT Semantics.
tags:
  - blueprint
  - higher-topos-theory
  - higher-algebra
  - index
updated: "2026-12-15"
---

# Bilingual Blueprint (HTT / HA / Bridge)

Organized by **mathematical architecture** rather than individual repository layouts. Keep these hand-written Blueprint files **intentionally concise**: record only **capstone theorems, milestones, and Model/Hypotheses correspondence tables** here. For exhaustive per-file / per-declaration search across all submodules, query the machine-generated [`okf/generated/inventory.json`](../generated/index.md) (`python scripts/sync_inventory.py`) instead of hand-copying every lemma into Markdown.

## Mathematical Tracks

Use the [current queues](../generated/progress.md#work-queues) for assignments and the [Book ledger](../generated/progress.md#higher-topos-theory-in-lean) for source coverage. The table identifies mathematical dependencies. A checked result in one model still needs a comparison before it can be used in another.

| Track | Topic Node | Synthetic (Rzk) | Analytic (Lean 4) |
|---|---|---|---|
| **00** | [Foundations & Models of $(\infty,1)$-Categories](00-foundations-and-models.md) | `sHoTT` / RSTT / `simpliciality` (seeded) | Quasicategories and CSS defined. Compare the two models and their diagram limits (#31). |
| **01** | [Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md) | Adjunctions and fixed-shape limits. Conditional Kan, Quillen A, base change and Fubini results. | Proved `isFinal_constFunctor`, [Quillen’s Theorem A and its dual](https://github.com/higher-category-formalization/lean-formalizations/pull/509), and the corresponding colimit and limit restriction laws |
| **02** | [Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md) | Covariant Yoneda, composition and exponentiability. Quillen B assumes reflection data. The modal model for `S-is-rezk-II` remains open. | Left and right fibrations. Compare coherent Homs with point fibers (#725). |
| **03** | [Presentability & Higher Topos Theory (HTT)](03-presentability-and-htt.md) | Descent, gluing, localization and diagonal calculations. Source comparisons remain open. | Cardinal bounds and simplicial presentability. General presentability remains open. |
| **04** | [Stable $\infty$-Categories, $\infty$-Operads & Higher Algebra (HA)](04-higher-algebra.md) | Pointed structures and suspension–loop adjunction with chosen data | Pointed quasicategories and fiber sequences. Check #29 before resuming. |
| **05** | [Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge](05-rzk-core-and-cctt-semantics.md) · [Directed type theory](directed-type-theory/index.md) | Stratified Rzk in `rzk-lean-core` | [Standalone Lean 4 compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), soundness into CSS & comparison to quasicategories |

## Source applicability

Read a local proof with its stated inputs. **Source-faithful** requires [independent evidence](../automation/adversarial-review.md#two-independent-judgments) that the cited hypotheses give those inputs and the result gives the requested conclusion. **Conditional** identifies an extra premise or a variant. **Unverified** means that comparison is missing, including for unaudited legacy results. Neither classification establishes an error. A successful typecheck or replay leaves the model and the source comparison to be checked separately.

| Claim being compared | Current scope | Next comparison |
| --- | --- | --- |
| Synthetic Yoneda | **Unverified** against the current foundation definitions. The [earlier review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/11#issuecomment-7594635525) distinguished evaluation from transport | [#1406](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1406), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) |
| Kan and Quillen A | **Conditional**. [Ordinary families and internal section tests](01-infty-categories-basics.md#kan-extensions-and-quillen-a-in-the-synthetic-model) still need comparison with flat data and completion | [GWB §§4–5](https://arxiv.org/pdf/2501.13229v4#page=24) · [#1391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391#issuecomment-7699104900), [#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392#issuecomment-7699094520) |
| Base change, Fubini and counits | **Conditional** on the supplied operations. Derive the required choices, preservation and localization at the stated size | [#1393](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1393#issuecomment-7699256929), [#1394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1394#issuecomment-7699419659), [#1400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1400#issuecomment-7700221623) |
| Quillen B | **Conditional** on coherent reflections or a small classifier | [CCW 13.4.5](https://animarium.org/synthetic-category-theory/section/kan-extensions-categorical-colimits-and-descent/descent-and-quillen-s-theorem-b/index.html) · [#1397](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1397#issuecomment-7701933659) |
| Diagonals, gluing and descent | **Unverified** as general source results. Local calculations retain their explicit choices and tests | [#1395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1395#issuecomment-7699602049), [#1398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1398#issuecomment-7702217919), [#1399](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1399#issuecomment-7701083048) |
| Stability from mere existence | **Conditional** on chosen structure. Track 04 remains paused | [#104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/104) |
| Frozen C1 algorithms and transfer candidates | **Paper scope**. Certified conversion and extraction, promotion of subterminal universal-solution families, and matched marked comparison in the specified model. The Kan, cofinality, classified Yoneda and stability applications have separate model and hypothesis checks. | [#1883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883) · [C1 implementation gates](directed-type-theory/implementation-roadmap.md#candidate-algorithms-and-implementation-gates) |
| Bounded soundness and directed univalence | **Conditional** on distinct interpretation data. The walking-arrow test isolates the selected restriction comparison. The tiny-interval audit isolates the crisp mapping-space, ambient colimit and mode comparisons. Joint model validity remains **Unverified**. | [#1402 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094), [#1403 reviewed audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1403#issuecomment-7688696801), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) |

See the [pinned Rzk index](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/FORMALIZATIONS.md) and [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) for the audit and affected users. These judgments do not extend to independent Lean proofs of related statements.

## Cross-Cutting Links

- [Organization & Repository Topology](../org/repository-topology.md)
- [Open Mathematical & Metatheoretic Problems](../open-problems/index.md)
