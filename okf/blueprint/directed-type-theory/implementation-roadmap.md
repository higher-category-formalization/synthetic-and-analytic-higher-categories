---
type: blueprint
title: "C1 implementation roadmap"
description: "Executable verification, mathematical proof and model reconstruction in parallel."
updated: "2026-12-15"
---

# C1 implementation roadmap

[Coverage map](index.md) · [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) · [C1 judgments](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/00-specification/judgments.md) · [Typed equality](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/00-specification/equality-policy.md)

## Work order

| Milestone | Work units | Useful result |
| --- | --- | --- |
| M1 · Explicit kernel | [#1662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1662) [#1663](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1663) → [#1664](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1664) [#1665](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1665) → [#1666](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1666) → [#1667](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1667) | Replay a marked extension derivation with the exact forced patch and typed conclusion |
| M2 · Certified checking | [#1668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1668) and [#1669](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1669) → [#1670](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1670) | Return checked evidence from annotated requests and record actual dependencies |
| M3 · Source | [#1671](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1671) → [#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) | Resolve ordered imports from bytes and check a dependent use in the installed CLI |
| M4 · Model and comparisons | [#1672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1672) [#1673](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1673) [#1674](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1674) · [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676) [#1677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1677) | Interpret a specified operation and compare the actual universal map |
| M5 · Transfer | [#1675](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1675) → [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | Check a D deduction, sharpen it and recover a proof with its comparison |
| M6 · Internal language | [#1678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1678) [#1679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1679) → [#1594](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1594) | Reconstruct the flat slice and directed nerve, then prove localization on model maps |

M4 and M6 can start with independent inputs. M5 starts from the explicit verifier. Follow the individual prerequisite edges. Keep [#1609](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1609)–[#1611](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1611) available for analytic work. A new paper claim cannot supply a premise of a Lean proof.

## Implementation boundaries

Lane C uses separate C1 and DiagramCalculus namespaces under the Mathlib-free RzkCore library. Keep RzkSource independently runnable and Bridge downstream of both Core and the analytic library. Lane B supplies general mathematical constructions in lean-formalizations. Retain existing CLI routes. Reuse each historical result through an explicit comparison at its actual scope. Check C,H,Q,R actions on contexts before importing a modal result. Existing order certificates cover a sublanguage of chain entailment.

Finish [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560) and [#1659](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1659) at their agreed scope. Prefer general substitution, arbitrary ordered dependency lists and application-driven model construction for follow-ups. Require a named consumer, a concrete defect or mandatory verification to extend a legacy replay. Fix unsound acceptance immediately. Do not grow per-case inventories in the Blueprint.

## Open algorithm questions

1. [K §2](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/03-normalization/checking.md) uses equality proof enumeration. Build a proof-producing evaluator and readback that resumes under forced restrictions. Prove correctness before relying on positive answers and completeness before treating search failure as refutation.
2. [X3](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/effective.md) recovers a subject while D evidence may still require search. Recover typing, comparison and safety data with their supports. Prove the exact scope of a direct algorithm. Preserve paths at free endpoints.

The explicit verifier can proceed independently of both investigations. Keep source correspondence, model soundness ([#530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530)), and analytic transfer ([#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)) as separate targets.
