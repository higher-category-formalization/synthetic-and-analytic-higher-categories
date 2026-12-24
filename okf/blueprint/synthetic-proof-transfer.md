---
type: blueprint-topic
title: Synthetic mathematics
description: Track 05 studies mathematical constructions in directed type theory and the assumptions they need.
status: active
---

# Synthetic mathematics

What can a mathematician construct and prove internally about higher categories? Start with a mathematical question. Choose the language, hypotheses, proof method and level of formalization to suit it.

## Example of a useful result

For a small category A and a suitable cocomplete target D, consider restriction along Yoneda from colimit-preserving functors out of the presheaf category to functors from A to D. Which assumptions let us construct an inverse and prove both composites equivalent to the identities?

A useful partial result might construct one comparison with the specified maps, identify the coherence needed to assemble pointwise choices, or exhibit a counterexample to a proposed rule. State the universe bounds and distinguish principles assumed once from evidence required at each use. This example illustrates the question a contributor can ask. It creates no work order.

## Scope of a contribution

Judge a result by its stated claim. A mathematical argument can stand on its own. An internal derivation should expose its external assumptions. A claim of soundness must justify the rules it uses. A claim of executable verification or transport must connect the actual source, judgment, hypotheses and intended conclusion. Give each claim only the credit its evidence warrants.

### Typed conversion: sufficient termination hypotheses

**Reviewed source argument; conditional, not executable verification.** In the [mounted normalization argument, §§7–9](https://github.com/higher-category-formalization/directed-type-theory/blob/f003b1d560874d6623759042babd2cec0be2ade6/okf/phase3/02-metatheory/normalization.md#L147-L243), the structural and semantic hypotheses give interpretation at a realized identity and tightness/readback, yielding a typed normal representative with a finite equality derivation. Equality is equivalent to agreement of normal trees (using a common sufficient universe segment and, at a dead stack, the parallel-equality lemma C2a 4.2). Given a complete finite-alphabet encoding of finite explicit-premise derivations and decidable certificate and normal-form tests that do not invoke conversion, length-lexicographic enumeration terminates on certified parallel inputs in the same valid context: types at one level, or terms at a common type. Comparing the outputs of the two terminating searches decides equality, including rejection. The mathematical interpretation on proper stored subtrees need not itself be effective. [Checking §6](https://github.com/higher-category-formalization/directed-type-theory/blob/f003b1d560874d6623759042babd2cec0be2ade6/okf/phase3/03-normalization/checking.md#L215-L233) starts from certified ambient data, checks prefixes before conversion, decreases expanded written occurrences with an explicit same-size dispatch order and bounded-loop progress, and gives completeness only relative to the written annotation choices. Structural action, reflection/gluing and the realized-environment fundamental lemma remain premises of the extracted implication, not formally discharged here. This establishes neither strong normalization, confluence, arbitrary untyped inference, nor a general executable checker. [#1997 audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1997#issuecomment-7780691648) · [independent PASS on the conditional report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1997#issuecomment-7983252637). This evidence creates no work order or compatibility obligation.

## Work selection

Select a question with an independent mathematical purpose. Explain what a solution would establish or change. For implementation work, name the specific consumer or defect. Existing review, claim and integration rules still apply. Preserve leases and reviews. A completed contribution creates no automatic follow-up.

The former projects for standalone compilation (#1090), full-language soundness (#530), first Lean transports (#31) and exhaustive paper coverage (#1587) are references. Their checklists, blockers and milestones do not define progress or generate tasks. A ready label on inherited work alone gives no reason to resume it. Reuse an Issue when its scope fits, recording the independent purpose before claiming it. Leave unrelated legacy requirements out of its acceptance criteria.

## Earlier work

C1 is retired as a foundation. Its design, implementation, research plan, compatibility and [roadmap](directed-type-theory/implementation-roadmap.md) impose no constraints. The adoption decision is settled. Freely reuse independently justified choices, including identical ones. Consult the [implementation record](05-rzk-core-and-cctt-semantics.md) and [paper coverage](directed-type-theory/index.md) when relevant.
