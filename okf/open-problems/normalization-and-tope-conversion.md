---
type: open-problem
title: Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms
description: Open metatheoretic problems on normalization for multi-layered STT with boundary-triggered conversion (stabilized neutrals), decoupling soundness from decidability, and eliminating type-constructor injectivity axioms.
status: open
priority: medium
tags:
  - open-problem
  - normalization
  - tope-conversion
  - palomar-hygiene
updated: "2026-12-14"
rzk_refs: []
lean_refs:
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert_sound
  - external/rzk-lean-core/RzkCore/Judgment.lean::CertifyingChecker
  - external/rzk-lean-core/Semantics/Soundness.lean::IsSoundModel
target_repo: rzk-lean-core
---

# Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms

## Context

In RSTT/Rzk, topes directly control term conversion: a term $f(s)$ that is neutral in a general context reduces definitionally to $a(s)$ once the tope context entails $\Phi \vdash \phi(s)$. Weinberger–Ahrens–Buchholtz–North (TYPES 2022) initiated a Synthetic Tait Computability (STC) gluing proof using *stabilized neutrals*, without `FunExt`/`Univalence`, as work in progress.

Separately, SynthLean/HoTTLean (CPP 2026) notes that its certifying typechecker relies on an unproven Lean `axiom` for type-constructor injectivity (even though semantic soundness itself does not depend on that axiom).

## Open Subproblems

1. **Full normalization & decidability of conversion for Stratified Rzk Core**: Completing normalization by evaluation (NbE) for the full 3-layer tower $\mathrm{STT} \xrightarrow{\pi_1} \mathrm{Tope} \xrightarrow{\pi_0} \mathrm{Cube}$ with predicative universes, free-standing restrictions, and coercive subtyping.
2. **Eliminating injectivity axioms for Palomar compliance**: Palomar rejects any custom Lean `axiom` (allowing only `propext`, `Classical.choice`, `Quot.sound`). Therefore, unlike SynthLean's prototype checker, our `CertifyingChecker` must either:
   - Prove type-constructor injectivity via a semantic/NbE model (or syntactic confluence/Church–Rosser), **or**
   - Emit explicit conversion derivation certificates that never invoke unproven injectivity rules inside `Derivable`.
3. **Decoupling semantic soundness from normalization**: Clarifying the exact certificate format (`TopeCert` + conversion/typing certificates) so that `verify j c = true → Derivable j → ⟦j⟧_M` holds **prior to** solving full normalization, while keeping the door open for NbE to power completeness and ergonomic elaboration later.

## Current proof boundary

The certificate route permits proving soundness for accepted inputs before full normalization. For ordinary and ordered G0.1, success entails the independent source judgment and bounded replay evidence. Broader elaboration and the composition with model validity remain open, along with completeness and a decision theorem for full conversion. [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705) · [#1374](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1374) · [#1410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1410) · [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708) · [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712)

## Blueprint Links

- [05. Stratified Rzk Core & CCTT Semantics](../blueprint/05-rzk-core-and-cctt-semantics.md)
