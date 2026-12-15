---
type: blueprint
title: "Proof extraction and relative conservativity"
description: "DTT V · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-15"
---

# Proof extraction and relative conservativity

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1593](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1593) · [Conservativity and proof extraction](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/effective.md)

## Paper scope

G and O allow intermediate C1 reasoning for polarized diagram assertions under their signature restrictions. X constructs a deduction and comparison. For free based endpoints retain a path with the specified constant restriction. Do not silently erase arbitrary code paths, local univalence or safety evidence.

## Mounted evidence and limits

Historical replay and the conditional section in [#1372](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1372) are inputs to [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). The D verifier, sharpening and X3 reconstruction still require distinct formal proofs. A finite input alone gives no general extraction theorem.

## Nullary frame for D sharpening (DTT-V.3)

[#1709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1709) supplies C1 formation and explicit replay for the arity-zero display of [D §3](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/diagrams.md#3-sharpening-and-equality-reflection). The checked example places the level-one code declaration before the telescope, weakens it from empty shapes, and forms `El₀(c_F)` at level zero. Extending the context gives the last variable at that weakened display. Typed substitution preserves the actual code. [Replay evidence](02-computational-metatheory.md#replay-of-level-zero-decoding-formation-dtt-ii1-and-ii8) · [Exact reviews](https://github.com/higher-category-formalization/rzk-lean-core/pull/238#issuecomment-7729690526)

The next bounded #1675 work is to represent D contexts and deductions and sharpen a nullary projection, reindexing and identity evaluation. For the directed evaluation, [#1716](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1716) supplies `Rule.eval` and `verifyTyping` on the formed annotation, typed section, admitted identity tuple and formed inserted body. The D translation must produce these actual premises. [Evaluation replay](02-computational-metatheory.md#structural-replay-of-c1-evaluation-typing-dtt-ii8) Positive arities require checked products and annotated application. D equality reflection, X3 reconstruction and the analytic comparison remain open.

## Next Lean work

M5 · Start with [#1675](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1675) and [#1668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1668). Then implement polarity checks and X3 reconstruction, carrying comparison evidence and provenance. Keep strict and based outputs separate. The paper proves termination on its fragment. Eliminating unbounded auxiliary search remains a research goal.

## Comparison

Trace the D subject, typing, safety witnesses, source equation or path and actual signature footprint. X3 can recover a subject while auxiliary proofs still require enumeration. Separate effective termination from direct evidence reconstruction. Record the scoped verdict in [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602). Use the [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md) and [generated inventory](../../generated/inventory.json) to locate the mounted declarations.
