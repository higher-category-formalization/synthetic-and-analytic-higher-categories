---
type: blueprint
title: "Directed type theory formalization"
description: "Six formalization areas, their evidence and the C1 development order."
updated: "2026-12-17"
status: archive-reference
---

> **Archived reference.** Historical instructions and priorities have expired. See [current Track 05 goals](../synthetic-proof-transfer.md).

# Directed type theory formalization

[Track 05](../05-rzk-core-and-cctt-semantics.md) · [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) · [Implementation order](implementation-roadmap.md) · [Live queue snapshot](../../generated/progress.md)

[Theorem VI](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/synthesis.md) connects C1 checking, extraction on polarized diagrams and the internal language of geometric models. The ten research goals and synthesis received independent agent review on specification `8c97f8ab716bc372`. [Edition d63a8df](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/00-specification/index.md) separates three rule documents from later reading guides. These are paper claims. Machine verification and independent human review remain open.

## Verifying the Phase III papers

[#1995](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1995) follows the published arguments through [Theorem VI](https://github.com/higher-category-formalization/directed-type-theory/blob/f003b1d560874d6623759042babd2cec0be2ade6/okf/phase3/08-synthesis/synthesis.md). Keep the 54 area targets below as the scope index. Use the [paper verification plan](implementation-roadmap.md#paper-verification) to record dependencies and distinguish proving a claim from checking its original proof.

The [early Lean export](implementation-roadmap.md#first-usable-lean-theorem) checks a limited mRsk theorem in a separate Lake project. It does not establish general soundness or discharge a Phase III theorem.

The optional [#2001](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2001) comparison concerns only directed hom and evaluation at the identity in RSTT and sHoTT. It has no prerequisite edge with paper verification in either direction. The mRsk surface-language task [#1993](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1993) tracks the separate source specification.

## Coverage

| Area | Checklist | Targets | Comparison |
| --- | --- | ---: | --- |
| [I · Strict foundations](01-strict-foundations.md) | [#1589](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1589) | 9 | [#1595](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1595) [#1596](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1596) |
| [II · Computational metatheory](02-computational-metatheory.md) | [#1590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1590) | 10 | [#1596](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1596) [#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597) |
| [III · Coherent semantics](03-coherent-semantics.md) | [#1591](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1591) | 9 | [#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597) |
| [IV · Applications and specified maps](04-applications.md) | [#1592](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1592) | 8 | [#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598) [#1599](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1599) [#1600](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1600) [#1601](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601) |
| [V · Proof extraction and relative conservativity](05-proof-extraction.md) | [#1593](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1593) | 9 | [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602) |
| [VI · Directed internal language](06-internal-language.md) | [#1594](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1594) | 9 | [#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603) |

The six GitHub checklists hold the 54 stable row identifiers. One proof can serve several rows. Mark a row complete only at its stated generality. Keep the earlier split calculations and the broader coherent results where [the replacement map, §18](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/dependency-map.md) requires them. The [pre-migration evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/b29a477268db5f5d5d9e77f8f72a4d61f6f2223b/okf/blueprint/directed-type-theory.md) preserves the detailed history.

## Current evidence

| Scope | Paper | Executable | Local Lean proof | General Lean proof | Concrete model | Comparison |
| --- | --- | --- | --- | --- | --- | --- |
| [C1 checking](02-computational-metatheory.md) | N and K | Selected annotated requests and an installed C1v1 route | Verifier-backed soundness and scoped source correspondence | Completeness relative to scoped annotation and comparison premises | Open | Scoped [#1670](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1670) and [#1671](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1671), broader elaboration open |
| [Split interpretation](01-strict-foundations.md) | S, T and J | Selected chart computations | Guard and gluing lemmas | Open | Bounded ordinal charts | [#1595](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1595) |
| [Localization](03-coherent-semantics.md) | L | Certificate accounting planned | Mixed substitution | Open | Comparison pending | [#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597) |
| [Applications](04-applications.md) | VA plus semantic premises | Selected replay | Conditional section | Open | Analytic inputs only | [#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598)–[#1601](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601) |
| [Extraction](05-proof-extraction.md) | D, G, O and X | Nullary D verifier, arbitrary-arity dependent display frame compiler (`#1746`) and C1 replay | Forward typing, typed shape substitution and dependent pull certificate soundness (`PullCertificate.verify_sound`, `reindex_sound`) | Replay iff local guard admission in the retained grammar; literal domain check for dependent pulls | Open | Scoped [#1675](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1675) and [#1746](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1746), D3 reflection and extraction comparison open in [#1748](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1748) and [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602) |
| [Internal language](06-internal-language.md) | R and B | Mathematical target | R1 inputs planned | Open | Open | [#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603) |

Each comparison number links to an investigation. It does not imply a pass. Update a cell only when a milestone changes, keeping declaration-level evidence on the linked tracker.

## Evidence and revision policy

Record six separate findings on the work unit and the relevant area. Use the exact declaration and Hub pin for formal credit.

| Evidence | What qualifies |
| --- | --- |
| Paper | Section, edition, assumptions and precise conclusion |
| Executable | A named function on a stated input domain with a working invocation |
| Local Lean proof | A reviewed theorem about that definition and all remaining premises |
| General Lean theorem | All cases and quantifiers of the stated result discharged |
| Concrete instance | Actual operations and model realizing those premises |
| Comparison | Independent verdict on the specified map and its applications |

Use the [revision procedure](../../automation/workflows/issue-planning.md#directed-type-theory-revisions). Revalidate affected consumers after a specification change. Preserve the previous proof and state why its scope changed. Keep [#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561) for Phase I §§4–8, [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563) for disputed ownership, [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) for source fidelity and [#1530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530) for research reports. The pauses on additions to the Rzk libraries and on Higher Algebra remain in force.
