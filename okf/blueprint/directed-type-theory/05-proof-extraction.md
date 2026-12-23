---
type: blueprint
title: "Proof extraction and relative conservativity"
description: "DTT V · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-15"
status: archive-reference
---

> **Archived reference.** Historical instructions and priorities have expired. See [current Track 05 goals](../synthetic-proof-transfer.md).

# Proof extraction and relative conservativity

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1593](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1593) · [Conservativity and proof extraction](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/effective.md)

## Paper scope

G and O allow intermediate C1 reasoning for polarized diagram assertions under their signature restrictions. X constructs a deduction and comparison. For free based endpoints retain a path with the specified constant restriction. Do not silently erase arbitrary code paths, local univalence or safety evidence.

## Mounted evidence and limits

Historical replay and the conditional section in [#1372](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1372) are inputs to [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). Forward sharpening now replays a finite directed fragment. X3 reconstruction still requires its own proof.

## Nullary frame for D sharpening (DTT-V.3)

[#1709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1709) supplies C1 formation and explicit replay for the arity-zero display of [D §3](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/diagrams.md#3-sharpening-and-equality-reflection). The checked example places the level-one code declaration before the telescope, weakens it from empty shapes, and forms `El₀(c_F)` at level zero. Extending the context gives the last variable at that weakened display. Typed substitution preserves the actual code. [Replay evidence](02-computational-metatheory.md#replay-of-level-zero-decoding-formation-dtt-ii1-and-ii8) · [Exact reviews](https://github.com/higher-category-formalization/rzk-lean-core/pull/238#issuecomment-7729690526)

## Checked nullary D deductions (DTT-V.3)

| Evidence | Scope |
| --- | --- |
| Paper | The forward typing operation of [D §§1–3](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/diagrams.md) and the symbol and relative-section polarity clauses of [G §1](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/05-extraction/relative-interpretation.md#1-statement), reading edition `d63a8df`, common specification `8c97f8ab716bc372`. The fragment has one directed root, a nonempty finite ordered signature of nullary symbols and plain, patch-free relative sections with symbol bodies. |
| Executable | In Core `3c17bfb`, `Proof.sharpenForest` checks the written projection, shape reindexing and evaluation deductions and generates exact C1 validity and typing roots. `Proof.verify` replays those roots via `Verify.verifyTyping`. The evaluation proof supplies formation of the written label, section typing, tuple admission and formation of the inserted body in order. [Implementation](https://github.com/higher-category-formalization/rzk-lean-core/blob/3c17bfb2f85dd1cfb7943f83cd168245730405ea/RzkCore/DiagramCalculus/Sharpen.lean) · [Evaluation replay](02-computational-metatheory.md#structural-replay-of-c1-evaluation-typing-dtt-ii8) |
| Local Lean proof | Sharpening decodes the actual code at its position in the weakened level-one frame. Reindexing fixes that frame and retains the ordinary telescope. `Proof.reindex_map` produces the typed substitution for the written tuple. [Typed map](https://github.com/higher-category-formalization/rzk-lean-core/blob/3c17bfb2f85dd1cfb7943f83cd168245730405ea/RzkCore/DiagramCalculus/Sharpen.lean#L468-L476) |
| General Lean theorem | For each written deduction in this grammar, `Proof.verify_iff_admitted` equates replay success with its original local guard premises. `Proof.sharpen_sound` gives negative parameters, a positive result and `CheckedTyping` of the exact translated coordinate at its translated display. [Replay criterion and soundness](https://github.com/higher-category-formalization/rzk-lean-core/blob/3c17bfb2f85dd1cfb7943f83cd168245730405ea/RzkCore/DiagramCalculus/Sharpen.lean#L452-L466) |
| Concrete instance | The syntactic regression projects a relative section at the second code, substitutes `(t, 1)` and evaluates at identity. The tuple `1` fails its domain test. A two-coordinate example rejects each failing bound and rejects reindexing an already inadmissible evaluation onto the diagonal. Evaluating after the diagonal restriction succeeds. A model instance remains open. [Regressions](https://github.com/higher-category-formalization/rzk-lean-core/blob/3c17bfb2f85dd1cfb7943f83cd168245730405ea/tests/c1/Sharpen.lean) |
| Comparison | Both independent reviews pass for local correctness and find the retained forward operation source-faithful. [#1675 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1675#issuecomment-7733380821) · [Core #246 reviews](https://github.com/higher-category-formalization/rzk-lean-core/pull/246#issuecomment-7733319988) |

## Next Lean work

M5 · Positive arities need checked products and annotated application over the preceding telescope. Prescribed and marked sections need ordered agreement and whole-domain safety premises. D3 equality reflection still needs typed label comparison and normal-tree recovery. The G1 bijection and X3 reconstruction of auxiliary proofs remain open. Carry comparison evidence and provenance from [#1668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1668) and keep strict and based outputs separate. The paper proves termination on its fragment. Eliminating unbounded auxiliary search remains a research goal.

## Comparison

Trace the D subject, typing, safety witnesses, source equation or path and actual signature footprint. X3 can recover a subject while auxiliary proofs still require enumeration. Separate effective termination from direct evidence reconstruction. The regression supplies a checked coordinate and typed substitution. [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602) still needs a derivation and its translated maps for an actual [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) consumer. [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) still needs the actual interpreted Yoneda evaluation on the intended spaces and its inverse and homotopies. Use the [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md) and [generated inventory](../../generated/inventory.json) to locate the mounted declarations.
