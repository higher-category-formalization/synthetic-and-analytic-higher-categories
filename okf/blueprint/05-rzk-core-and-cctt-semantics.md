---
type: blueprint-topic
title: 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge
description: Architecture and milestones for the dedicated rzk-lean-core repository: Mathlib-free stratified Rzk Core verifier, Path 2 direct CCTT semantics with shapes and restrictions, concrete bisimplicial model, and synthetic-to-analytic theorem transport.
track: metatheory-bridge
status: in-progress
tags:
  - rzk-core
  - cctt
  - semantics
  - bisimplicial-sets
  - tope-certificates
  - transport-bridge
updated: "2026-12-10"
rzk_refs: []
lean_refs:
  - external/rzk-lean-core/RzkCore/Universe.lean::Level
  - external/rzk-lean-core/RzkCore/Universe.lean::LevelConstraint.check_sound
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeTyping
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeSubst
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeTyping.subst
  - external/rzk-lean-core/RzkCore/Cube.lean::checkCubeTyping
  - external/rzk-lean-core/RzkCore/Cube.lean::checkCubeTyping_sound
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeEntails
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeEntails.subst
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeCert
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert_sound
  - external/rzk-lean-core/RzkCore/Syntax.lean::Expr
  - external/rzk-lean-core/RzkCore/Judgment.lean::Derivable
  - external/rzk-lean-core/RzkCore/Judgment.lean::CertifyingChecker
  - external/rzk-lean-core/Semantics/CCTT.lean::SplitComprehensionCat
  - external/rzk-lean-core/Semantics/CCTT.lean::CCTTWithShapes
  - external/rzk-lean-core/Semantics/CCTT.lean::UniverseStack
  - external/rzk-lean-core/Semantics/Soundness.lean::ModelInterpretation
  - external/rzk-lean-core/Semantics/Soundness.lean::IsSoundModel
  - external/rzk-lean-core/Semantics/Bisimplicial.lean::BisimplicialSet
---

# 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge

## Purpose & Target Repository

This track specifies the dedicated Org repository **`rzk-lean-core`** (mounted at `external/rzk-lean-core` once created), designed to turn synthetic HTT/HA proofs written in Rzk into machine-verified analytic theorems usable inside Lean 4 (`lean-formalizations`).

## Layered Architecture (`rzk-lean-core`)

1. **`RzkCore` (strictly Mathlib-free — fast build, minimal TCB)**:
   - **Universe layer**: Predicative object-level universe expressions (`zero`, `succ`, `max`, `var`) and decidable constraint checker, eliminating upstream Rzk's `U : U` paradox and separating object universes from MPL theorem schemas.
   - **Cube layer ($\Xi$)**: Directed interval `𝕀`, unit cube `1`, cube products, executable typechecking (`checkCubeTyping_sound` / completeness / uniqueness), and well-typed cube substitution (`CubeSubst`, `CubeTyping.subst`).
   - **Tope layer ($\Phi$)**: Declarative tope entailment $\Xi \mid \Phi \vdash \psi$, cube-substitution preservation (`TopeEntails.subst`), and executable certificate checker `verifyTopeCert` covering all 16 rules including interval endpoints (`leZero`, `leOne`) with soundness proof `verifyTopeCert_sound` (aligned with Ahrens's tope certificate research).
   - **Core syntax & judgments**: 3-layer contexts $\Xi \mid \Phi \mid \Gamma$, $\Pi/\Sigma/\mathrm{Id}$, `shapePi`, Rzk's free-standing restrictions $A[\phi \mapsto a]$, explicit coercion witnesses for Path 2, optional `♭`/`ᵒᵖ` modality hooks, and `CertifyingChecker` contract (`verify j c = true → Derivable j`).

2. **`Semantics` (Path 2 — CCTT Direct Semantics + Bisimplicial Model)**:
   - **Abstract model**: `SplitComprehensionCat` (`CCTTsplit`, Najmaei–van der Weide–Ahrens–North POPL 2026) extended to `CCTTWithShapes` capturing the fibration tower $A \twoheadrightarrow \Gamma \twoheadrightarrow \Phi \hookrightarrow I$, free-standing restriction types, forgetful coercions, and strict reindexing.
   - **Universes**: Finite-height `UniverseStack` (SynthLean/HoTTLean strategy) for concrete proof-relevant interpretation in Lean.
   - **Concrete model**: Reedy-fibrant bisimplicial sets $\mathsf{ssSet}_u = \mathrm{Fun}(\Delta^{\mathrm{op}} \times \Delta^{\mathrm{op}}, \mathrm{Type}_u)$, aligning with the Complete Segal Space definitions in `lean-formalizations`.

3. **Transport Bridge (`rzk-lean-core` → `lean-formalizations`)**:
   - Prove definition correspondences (`is-segal` ↔ Segal space, `is-rezk` ↔ Complete Segal space, `is-final`, `is-covariant`, pointwise Kan extensions) so synthetic proofs verified by `RzkCore` yield analytic theorems in CSS and (via Track 00 Joyal–Tierney comparison) in Mathlib Quasicategories.

## Tracked Open Problems on the Critical Path

- [Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity](../open-problems/direct-restriction-and-coercion-coherence.md)
- [Universe Hierarchy, MPL Separation & Strict Stability](../open-problems/universe-hierarchy-and-strict-stability.md)
- [Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence](../open-problems/triangulated-modalities-and-directed-univalence.md)
- [Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms](../open-problems/normalization-and-tope-conversion.md)
