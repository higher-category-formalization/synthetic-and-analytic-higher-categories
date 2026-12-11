---
type: progress-dashboard
title: Formalization Progress
description: Organization-wide Blueprint milestones and Lean coverage of the HTT source ledger.
---

# Formalization Progress

## Organization roadmap

`█████████▋░░░░░░░░░░` **48.1%** (13 / 27)

This first edition counts the selected milestone rows below across [Blueprint tracks 00–05](../blueprint/index.md). Each row counts once. Complete means its stated deliverable is formalized. Partial means prerequisites or some of the deliverable are formalized. Specified means a target has been documented. Open means the deliverable remains open. The Lean HTT book's ledger coverage appears separately below.

| Project | Selected milestones completed |
| --- | --- |
| sHoTT foundations (Rzk) | `████████████████████` **100.0%** (2 / 2) |
| Higher Topos Theory in Rzk | `████████████████░░░░` **80.0%** (4 / 5) |
| Quasicategories and fibrations in Lean | `███████████████░░░░░` **75.0%** (3 / 4) |
| Filtered colimits and presentability in Lean | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Rzk | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Lean | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Algebraic K-theory | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Rzk–Lean model comparison | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Rzk Core and Path 2 semantics | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |

## Higher Topos Theory in Lean

Source: [HTT ledger at `32c2b88`](https://github.com/higher-category-formalization/higher-topos-theory/blob/32c2b88bea6cb334b1b85b83c21330f96d53a28a/docs/ledger.csv). Coverage counts `proved` and `reused` entries among all ledger items in each row.

| Scope | Coverage | Proved | Reused |
| --- | --- | ---: | ---: |
| **Full book** | `▍░░░░░░░░░░░░░░░░░░░` **2.4%** (41 / 1,730) | 38 | 3 |
| Chapter 1 | `████▌░░░░░░░░░░░░░░░` **22.7%** (25 / 110) | 22 | 3 |
| Chapter 2 | `█▊░░░░░░░░░░░░░░░░░░` **9.0%** (16 / 177) | 16 | 0 |
| Chapter 3 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 128) | 0 | 0 |
| Chapter 4 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 162) | 0 | 0 |
| Chapter 5 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 427) | 0 | 0 |
| Chapter 6 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 297) | 0 | 0 |
| Chapter 7 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 203) | 0 | 0 |
| Appendix A | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 226) | 0 | 0 |

## Blueprint milestones by project

These rows cover the current roadmap across synthetic Rzk, analytic Lean, Higher Algebra, K-theory, and the verifier and semantics tracks.

### sHoTT foundations (Rzk)

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Segal and Rezk foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Covariant closures and directed univalence | Complete | [00](../blueprint/00-foundations-and-models.md) |

### Higher Topos Theory in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointwise limits and Kan extensions | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Synthetic Yoneda lemma | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Quillen B for fibration base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Descent, flattening and marked localization constructions | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and the Giraud characterization | Partial | [03](../blueprint/03-presentability-and-htt.md) |

### Quasicategories and fibrations in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Quasicategory foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Strong finality and contractible spaces of final vertices | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Left and right fibrations under composition and base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Straightening and unstraightening | Open | [02](../blueprint/02-fibrations-and-straightening.md) |

### Filtered colimits and presentability in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Strict κ-filtered colimits of κ-filtered quasicategories | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Accessibility, presentability and the adjoint functor theorem | Partial | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and Giraud characterization in Lean | Open | [03](../blueprint/03-presentability-and-htt.md) |

### Higher Algebra in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Zero morphisms in pointed Segal types | Complete | [04](../blueprint/04-higher-algebra.md) |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Higher Algebra in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Algebraic K-theory

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Exact and Waldhausen ∞-categories and connective K-theory | Specified | [04](../blueprint/04-higher-algebra.md) |
| Additivity and BGT corepresentability | Specified | [04](../blueprint/04-higher-algebra.md) |

### Rzk–Lean model comparison

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Coherent nerve and realization adjunction | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Joyal–Tierney comparison of CSS and quasicategories | Partial | [00](../blueprint/00-foundations-and-models.md) |
| End-to-end transport of covariant Yoneda evaluation | Specified | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

### Rzk Core and Path 2 semantics

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Cube substitution and sound tope certificate checking | Complete | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Verifier for full universe-stratified Rzk | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Direct CCTT restriction semantics and concrete bisimplicial soundness | Specified | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

Regenerate from the hub root with `python scripts/sync_progress.py`.
