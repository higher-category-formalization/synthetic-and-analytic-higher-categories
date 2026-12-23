---
type: blueprint
title: "Directed internal language"
description: "DTT VI · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-15"
status: archive-reference
---

> **Archived reference.** Historical instructions and priorities have expired. See [current Track 05 goals](../synthetic-proof-transfer.md).

# Directed internal language

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1594](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1594) · [Internal language of geometric C1 models](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/06-internal-language/recognition.md)

## Paper scope

R1 reconstructs the flat slice and the category of simplicial objects. R2–5 compare operations and presentations on a fixed geometric ground. B1–5 handle permitted changes of ground. Only strong model maps transport arbitrary dependent terms.

## Mounted evidence and limits

The first ordinary-category slice and nerve calculations are prerequisites. They do not give an equivalence on higher mapping spaces. Keep localization and compatibility with extraction as separate Lean obligations.

## Next Lean work

M6 · Begin both R1 calculations [#1678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1678) and [#1679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1679). These ordinary-category inputs do not establish an infinity-categorical equivalence. Follow the actual model maps through R2–5, then B1–5. Keep the general elementary problem separate.

## Comparison

Check the model maps inverted, the actual comparison on morphisms and coherence across changes of ground. B4 uses a common stage bound across degrees and stage-colimit preservation. Arbitrary elementary bases and unrestricted realization remain open. Record the scoped verdict in [#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603). Use the [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md) and [generated inventory](../../generated/inventory.json) to locate the mounted declarations.
