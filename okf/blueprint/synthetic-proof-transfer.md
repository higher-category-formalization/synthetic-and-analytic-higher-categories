---
type: blueprint-topic
title: Synthetic mathematics and proof transfer
description: Current Track 05 goals and criteria for reusing historical results.
status: active
---

# Synthetic mathematics and proof transfer

Start with the mathematical statement, its hypotheses and the maps a user needs. C1 is no longer the project foundation. Its design, implementation, research plan, compatibility requirements and work order impose no constraints. Do not open an adoption study. Independently justified designs may coincide with C1 in any respect.

## What counts as progress

- **Internal mathematics.** Give the construction in the proposed language. Separate principles assumed once from coherence data supplied at every use. For example, a density argument should specify the inverse to restriction along the standard legs and both homotopies. Pointwise existence alone leaves the coherent family open.
- **Compilation (#1090).** Identify the actual source, assumptions, imported declarations and accepted judgment. Test rejection as well as acceptance. Choose syntax and checking methods from the needs of the examples.
- **Soundness (#530).** Prove the interpretation of the same judgment in a stated model. List missing rules and model assumptions. Distinguish a fragment from the full language.
- **Transfer (#31).** For constant finality or covariant Yoneda, compare the resulting maps and hypotheses with the target Lean theorem. Record precisely what survives interpretation.

These questions can progress independently. For an end-to-end claim, connect the evidence for the same declaration across all stages.

## Earlier work

The [former plan](directed-type-theory/implementation-roadmap.md) is obsolete. The [implementation record](05-rzk-core-and-cctt-semantics.md) and [paper coverage map](directed-type-theory/index.md) preserve examples, results and limitations. Reuse any of them after checking its hypotheses and relevance. An archived comparison or a failed attempt can still inform a construction.

For older Issues, retain independently motivated mathematics and reframe the acceptance criteria around its consumer. Skip work supported only by the retired plan, even when a queue snapshot lists it as ready. Preserve leases and independent review of existing contributions. Review of an old result creates no obligation to continue that design.
