---
type: blueprint-topic
title: 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge
description: Capstone summary and model/hypothesis map for the standalone Lean 4 mRsk compiler, Mathlib-free RzkCore verifier, Path 2 / Phase III directed semantics, bisimplicial model, and synthetic-to-analytic theorem transport.
track: metatheory-bridge
status: in-progress
tags:
  - rzk-core
  - cctt
  - semantics
  - bisimplicial-sets
  - tope-certificates
  - transport-bridge
  - c1
updated: "2026-12-17"
rzk_refs: []
lean_refs:
  - external/rzk-lean-core/RzkSource.lean::parse_sound
  - external/rzk-lean-core/RzkSource/Correspondence.lean::checkFile_sound
  - external/rzk-lean-core/RzkCore/Judgment.lean::Derivable
  - external/rzk-lean-core/RzkCore/FullVerify.lean::closed_sound
  - external/rzk-lean-core/RzkCore/DiagramCalculus/DependentFrame.lean::PullCertificate.verify_sound
  - external/rzk-lean-core/Semantics/Fundamental.lean::fundamental
  - external/rzk-lean-core/Semantics/CoreSoundness.lean::sound
  - external/rzk-lean-core/Semantics/FinalitySection.lean::run_section
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::standard
  - external/rzk-lean-core/Bridge/RzkBridge/SectionAdjunction.lean::sectionEquiv
---

# 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge

## Purpose & Target Repository

[mRsk on C1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982) permits a fresh synthetic proof of the intended theorem. Compare the mathematics with the cited statement, then check the actual new source through elaboration, explicit verification and interpretation. Historical manifests remain evidence for their own revisions. The [port criteria](../automation/issue-planning.md#mrsk-ports) and [transfer register](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1977) keep both judgments visible.

[Soundness of mRsk (#530)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530), the [standalone Lean 4 compiler (#1090)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), [directed type theory (#1587)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) and [the first theorem transports (#31)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) share `external/rzk-lean-core`. Each has its own completion criteria.

> **Unified C1 Track (2026-12-16):** All active compiler ([#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090)), full soundness ([#530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530)), and first proof-transfer ([#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)) development is unified onto **Phase III C1** ([#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587), specification `8c97f8ab716bc372`, edition `d63a8df`). See the [DTT coverage map](directed-type-theory/index.md) and [C1 implementation roadmap](directed-type-theory/implementation-roadmap.md). Earlier legacy `RzkCore`/`RzkSource` (`G0.1`–`G0.16`) and Bridge `Ordinal*`/`DirectSoundness` modules remain preserved as reusable infrastructure and verified historical assets, without further legacy-only feature expansion.

| Result | Evidence required |
|---|---|
| Initial core | [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5) proves the fundamental theorem for the bounded rules under the evaluation and realization laws; [#1402](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402) showed unrestricted pointwise realization fails for horizontal restrictions, motivating direct compatible-section semantics and C1. |
| Standalone compiler | Install a Lean 4 CLI that reads and parses ordinary and literate mRsk projects, resolves arbitrary ordered imports ([#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798)), elaborates terms and checks the full admitted profile without external parsers or prepared certificates. Prove that acceptance on the actual input yields a derivation of the written claim with its checked dependencies and assumptions ([#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)). |
| First transports | BR-1 checks a bounded derivation and its dependencies. BR-2 supplies the concrete C1 Reedy model interpretation ([#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) → [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742) / [#1743](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1743) → [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)). BR-3 identifies the checked source judgment with an analytic final-object ([#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707)) or Yoneda ([#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706)) statement. |
| Full language | For every admitted rule of the versioned C1 language, connect source elaboration ([#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708)), certificate replay and validity in a compatible model at the same judgment ([#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710)–[#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712)). |
| Library use | Check the mathematical ports of the two libraries separately ([#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714)) and export validated HTT and HA statements to downstream Lean consumers ([#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715)). |

### Candidate research on frozen C1

- The [algorithms edition `e29d3a2`](https://github.com/higher-category-formalization/directed-type-theory/tree/e29d3a2445c8544dc0c0e83cde4cfe0422611ade/okf/algorithms) gives proof-producing directed conversion for certified inputs and direct X3 extraction for certified X1 inputs. The verification argument checks the explicit evidence for each algorithm. Lean implementation and verification are tracked by [#1740](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1740), [#1741](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1741) and [#1751](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1751).
- The [transfer edition `7a0ae24`](https://github.com/higher-category-formalization/directed-type-theory/tree/7a0ae24627fe0f15a52fc45ab6db8d088fce571f/okf/transfer) proves semantic promotion on the subterminal locus of solutions. Its marked comparison is a pullback over the plain mate for matched probes and evidence. Equivalence of the marked solutions further requires contractible plain refinement on the passing locus. The analytic promotion core is [#1885](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1885), the mode-facing classification and transfer are [#1887](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1887), and their composition with the extraction interface is [#1886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1886).

Both editions are paper results on specification `8c97f8ab716bc372`. The [source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883) records the eligible model, universes and benchmark comparisons. The [implementation roadmap](directed-type-theory/implementation-roadmap.md) records their outstanding Lean obligations.

### Companion detail documents (section-by-section correspondence)

To keep this Blueprint file concise and capstone-focused (`AGENTS.md` §2.6), detailed per-profile, per-layer, and per-PR records live in paired companion files mirroring the headings below:

| Summary section in this file | Detailed companion record | Scope |
|---|---|---|
| [Source Profiles & Legacy G0.1–G0.16 Summary](#source-profiles-and-legacy-g01g016-summary) | [05.1 Source Profiles & Conditional Guards](rzk-core-details/01-source-profiles-and-g0.md) | `J0.1`, `L0.1`, `G0.1`–`G0.16`, named discharges (`#1659`), `#1103` sketches, conditional order guards (`Core #218`) |
| [Layered Architecture (`rzk-lean-core`)](#layered-architecture-rzk-lean-core) | [05.2 Layered Architecture Detail](rzk-core-details/02-layered-architecture.md) | Detailed `RzkCore`, `Semantics`, and `Bridge` module rules, replay planes, and ordinal Reedy constructions |
| [Source-to-model boundary](#source-to-model-boundary) | [05.3 Source-to-Model & C1 Evidence Log](rzk-core-details/03-source-to-model-boundary.md) | Per-PR `DirectSoundness` (`Core #180`–`#210`, `#247`), C1 kernel/checker/CLI (`Core #223`–`#252`), and `#1746` (`Core #253`) |
| Active C1 roadmap & 54-target coverage | [Directed Type Theory Map](directed-type-theory/index.md) · [C1 Roadmap](directed-type-theory/implementation-roadmap.md) | Phase III areas DTT I–VI (`#1587`, `#1589`–`#1594`) and milestones M1–M6 |

---

## Source Profiles and Legacy G0.1–G0.16 Summary

> Full per-profile specifications, byte/fence grammars, and regression evidence: [**05.1 Source Profiles & Conditional Guards**](rzk-core-details/01-source-profiles-and-g0.md).

- **Foundational design decisions (`J0.1`, `L0.1`, `G0.1`)**: `#1100` fixed level, schematic, and object binder separation; `#1101` fixed natural-number level expressions (`Zero`, `Param`, `Succ`, `Max`), inside-out classifier computation `J(l,k)`, and strict finite height bounds; `#1102` adopted the first byte-exact source grammar and literate `rzk` fence masking rules.
- **Standalone legacy CLI progression (`G0.1`–`G0.16` & `#1659`)**: Progressed from single-file identity checking (`#1091`–`#1093`, `#1374`) and two-file literate projects (`#1094`, `#1410`) through local functions, identity types, based `J`, `Π`/`Σ` universe codes, and ordered multi-dependency clients (`Core #173`–`#176`, `#221`, `#224`), checking `hasSectionOpen`/`hasRetractionOpen` against `#699` entries 9–10 with exact proof/conversion ledgers.
- **Conditional order guards (`Core #205`, `#218`)**: Finite interval-order certificate search and disjunction-splitting guard discharge (`ConditionalGuard.search_ok_iff`, `Application.check_sound`) handle resolved shape applications (including the pinned `Δ²` fixture).
- **Handoff to C1**: Further source/CLI growth now runs on the **C1v1 CLI** mounted in `#1671` (`Core #248`), with arbitrary ordered import lists delivered in [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798) and the remaining full constant-finality root with explicit `FunExt` in [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799).

---

### mRsk notation

mRsk is the surface language for C1. These are design decisions for the next source profile under [#1993](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1993). The task remains paused. Existing C1v1 files retain their versioned grammar, including `section s [j le i] : P (w j)` and `s [i]`. The examples below are prospective notation. They confer no parser, typing or model coverage.

Use directed mode by default and `dir` when explicit. A lock determines the next mode. Use `U` in both styles with an explicit level such as `U 0` or `U u`. Parentheses bind terms and square brackets bind shape coordinates. The latter form an extension, even when written with Pi and no boundary. The following pairs show canonical output.

```text
Unicode                         ASCII
♭                               flat
⊟ A                             const A
ev₀ X                           ev0 X
⧄ X                             diag X
op X                            op X
Π (x : A), B x                  Pi (x : A), B x
Π [j ≤ i], P (w j)              Pi [j <= i], P (w j)
Π [j : 𝕀 | j ≤ i], P (w j)      Pi [j : II | j <= i], P (w j)
Σ (x : A), B x                  Sigma (x : A), B x
A → B                           A -> B
λ [i : 𝕀] ⇒ t                   \ [i : II] => t
s @ i                           s @ i
t[i ↦ j ∨ k]                    t[i |-> j \/ k]
i ∧ j                           i /\ j
⟨ Π [i : 𝕀], D ⟩ᶠ               < Pi [i : II], D >^f
⟨ Π [i : 𝕀], D ⟩ᵐ               < Pi [i : II], D >^m
```

The four operations above follow C, H, Q, R in order. Their context actions are flat to directed, directed to flat, directed to flat and directed to directed. Keep the direction of modal type formation explicit. Use 0 and 1 for endpoints. Use the same join and meet symbols in conditions, distinguished by syntactic role. Separate evaluation from capture-avoiding substitution. Parenthesize mixed applications until precedence is specified.

```text
⟨ Π [i : 𝕀], D | i ≡ 0 ↦ a, i ≡ 1 ↦ b ⟩
< Pi [i : II], D | i === 0 |-> a, i === 1 |-> b >

⟨ Π [i : 𝕀], Σ (x : A), D ⟩ᵐ(y ↦ snd y)
< Pi [i : II], Sigma (x : A), D >^m(y |-> snd y)
```

The literal separator is ASCII U+007C. Read `|->` as one token. A postfix tag attaches to the whole extension. Untagged means plain. Omit the observer on a tagged extension only when the identity observer checks at D. Record it explicitly in evidence. Fixed tests hold the base parameter fixed. Moving tests cover all domain edges and license the corresponding Safe judgment after evaluation. A fixed tag alone cannot supply it. Preserve the [frozen rules](https://github.com/higher-category-formalization/directed-type-theory/blob/f003b1d560874d6623759042babd2cec0be2ade6/okf/phase3/00-specification/judgments.md#L32-L34).

#### Mixed input and formatting

Accept aliases independently within an expression. For example `Π [j <= i], P (w j)` and `Pi [j ≤ i], P (w j)` must yield the same syntax as both canonical forms, modulo spelling and locations. Keep raw bytes, UTF-8 spans, ordered imports and revision identity for each input. A shared syntax tree does not authorize reusing a stale source certificate.

For each supported fragment, [#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) tracks two formatter outputs and [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708) tracks the connection to checked C1. Convert only recognized built-ins. Preserve identifiers, comments, literal text and literate prose even in ASCII mode. Avoid global compatibility normalization. Check parse after printing in either style, both round trips and idempotence per style. Compare scopes, levels, endpoints, patch order, tags and observers. Exercise collisions involving `II`, `const`, `<`, `<=`, `>`, `>^m`, `|` and `|->`. Record unresolved name and precedence rules, optional dependent-arrow input and lock syntax before claiming support. Formatting is outside the trusted verifier.

### Early mRsk export to a second Lean project

Run this small compiler milestone now, independently of the paused [#1993](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1993) finality and Yoneda specification. Keep [#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) and [#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) paused. The following is an acceptance fixture for development, not a shipped command.

```text
#define pick (A : U 0) (x : A) (y : A) : A := x
```

1. [#2175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2175) checks the written bytes, binds A as a code and x,y at El₀ A, and obtains a replayable closed C1 term. Preserve the exact binder selected. In parallel [#2176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2176) proves the native meaning of this restricted term shape, at least for Bool.
2. [#2179](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2179) joins those results. An installed CLI emits deterministic Lean source with a source-bound certificate, checked definition and named theorem such as `Generated.pick_eq (x y : Bool) : Generated.pick x y = x`. The proof must use the checked correspondence and interpretation. Returning a certificate alone or proving an unrelated tautology fails.
3. [#2183](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2183) runs a clean Lake package with a separate root and declared dependencies. Import the generated module and use that theorem to prove `∀ x : Bool, Generated.pick x (!x) = x`. Audit assumptions and proof dependencies. Change only the last x to y. Both programs typecheck. Regeneration must change the theorem, break the old consumer and pass with the adapted consumer. Reject stale manifests and tampered evidence. Publish the commands, versions, source and module digests and downstream proof in [#1977](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1977).

No dependency on a general solver, formatter, full model, D extraction or CSS. This bounded result gives no credit for those milestones. [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707) then [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) remain the first HTT comparisons.

### Explicit input and checked elaboration

- [#2178](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2178) specifies level variables, declarations and section closure. Require `#universe u v`, `U 0`, `U u`, `U (u + 1)`, `U (max u v)` and explicit use-site arguments such as `f.{u,v}` as appropriate. Bare U is missing a level in the initial profile. Keep levels external to C1 object binders. Check every El/quote insertion and require explicit Lift. [#2180](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2180) covers each supplied valuation. [#2184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2184) separately asks whether checking once suffices for every admissible valuation.
- [#2181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2181) specifies an independent elaboration relation and checks proposed insertions against written binders, scope, imports, omitted arguments, universe constraints and all assumptions. The producer may use heuristics. Preserve a fully explicit fallback. Distinguish unsupported syntax, ambiguity and resource exhaustion from invalidity. Agents choose and document unambiguous grammar and precedence within these rules.
- [#2177](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2177) compares scoped `#lock μ … #end`, `box μ { t }` and `open[μ, A] g` with checked shorthand. No child-local escape or unrestricted parent lookup. [#2182](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2182) checks line, moving and fixed-only base instructions. Permit limited reconstruction per K §7.2. No general proof search requirement.
- [#2185](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2185) tests mixed aliases, round trips, idempotence and preservation of comments and prose as software properties. No Lean proof of formatter correctness is required. Recheck edited bytes. Keep [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708) source fidelity, [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705) verification and [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712) interpretation as mathematical obligations.

### Lean export beyond the pilot

[#2186](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2186) packages two independent routes. Apply [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712) to the actual checked declaration with explicit model and assumption witnesses, then compare the interpreted definitions and maps to the native Lean API. For eligible inputs use [#1751](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1751) to extract a D deduction and comparison, then interpret D and apply [#1752](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1752). Respect polarity, levels and strict versus based comparison. Neither route licenses an unconditional native theorem without the required comparisons. Export names, source revisions, dependencies and a downstream use in [#1977](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1977).

## Layered Architecture (`rzk-lean-core`)

> Full layer-by-layer rule and replay inventory: [**05.2 Layered Architecture Detail**](rzk-core-details/02-layered-architecture.md).

1. **`RzkCore` (strictly Mathlib-free — minimal TCB)**
   - **Legacy core & replay kernel**: Predicative universe levels, cube typing (`2`, `1`, products), tope entailment and 16-rule certificate verifier (`verifyTopeCert_sound`), 3-layer contexts `Ξ | Φ | Γ`, `Π`/`Σ`/`Id`/`shapePi`/single-face restrictions, ordered/modal/point/face/boundary replay planes, and finite-height level-trace audits.
   - **Active Phase III C1 & DiagramCalculus (`RzkCore/C1/*`, `RzkCore/DiagramCalculus/*`)**: Scoped C1 syntax, monotone Boolean chains, positive tope entailment decision (`Core #230`), raw and typed simultaneous substitution across binders/locks/patches (`Core #231`, `#232`, `#252`), dependent C1 products and typed `β` (`Core #249`), level-zero/level-one forced decoding (`Core #238`, `#243`, `#250`), explicit proof-tree verifier and annotated checker with footprint/height accounting (`#1667`–`#1670`, `Core #236`–`#245`), and polarized/dependent finite display sharpening (`#1675`, `#1746`, `Core #246`, `#253`). Landed fragments include `Σ` ([#1769](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1769)) and `Id`/based `J` ([#1777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1777)). The general preservation target remains ([#1738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1738)).
2. **`RzkSource` (standalone Lean 4 CLI)**
   - Byte-exact lexing/parsing, literate fence extraction, ordered import resolution, and source-correspondence theorems (`RzkSource.checkFile_sound`, `Project.check_sound`, and C1v1 ordered checking in `#1671` / `Core #248`). Ordered lists landed in [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798).
3. **`Semantics` (abstract Path 2 / CCTT model contracts)**
   - Split comprehension categories (`SplitComprehensionCat`, `CCTTWithShapes`, `UniverseStack`), decoded universe lifts, lower-coherence normalization, fundamental soundness (`Semantics/Fundamental.lean`), and `FinalitySection.run_section` (`#1372`).
4. **`Bridge/RzkBridge` (concrete bisimplicial Reedy model — Mathlib + `lean-formalizations`)**
   - Ordinal Reedy classifier hierarchy (`#1262` satisfying `#690`), ambient `Π` section adjunction (`#1371`), closure for `Π`, `Σ`, horizontal restrictions, `OrdinalIdentity` (`#1558`), `OrdinalBasedJ` (`#1566`), `OrdinalShapeProduct` (`#1559`), moving-boundary relative union test (`#1731` / `Core #251`), and direct compatible-section soundness modules (`#1560`).

---

### Source-to-model boundary

> Full per-PR soundness, substitution, restriction, and C1 verification log (including `Core #180`–`#253`): [**05.3 Source-to-Model & C1 Evidence Log**](rzk-core-details/03-source-to-model-boundary.md).

Read each implication separately; a proof at one stage may take the next stage's input as a hypothesis.

- **Direct compatible-section infrastructure (`#1560`, `Core #180`–`#210`, `#247`)**: Following the `#1402` obstruction to unrestricted pointwise `Presentation.realize`, `Bridge/RzkBridge/DirectSoundness.lean` and `DirectLocalBranches.lean` establish direct natural-section validity on bounded ordinal Reedy telescopes for ordinary universes, `Π`/`Σ`, projected codes, nested `recOr` descent, named-face restriction formation/forgetting, mixed ordinary/cube substitution, and checked single replacement at a restricted binder (`Core #247`), verified against mixed two-color negative controls lacking global sections. Under the Unified C1 policy, `#1560` closes once its two published checkpoints (`1560-restricted-prefix`, `1560-pasted-face`) integrate as reusable Bridge infrastructure.
- **C1 metatheory, CLI & extraction slices (`Core #226`–`#253`)**:
  - **Kernel & checking (`#1662`–`#1670`, `#1709`, `#1714`, `#1716`, `#1733`, `#1734`, `#1737`)**: Explicit C1 derivations, restriction-aware conversion certificates, forced decoding under restriction (`Core #250`), dependent `Π` with typed `β` (`Core #249`), and dependent lock substitution (`Core #252`).
  - **Installed C1v1 CLI (`#1671`, `Core #248`)**: Checks ordered C1v1 imports and replays dependent uses directly from source bytes.
  - **Display sharpening (`#1675`, `#1746` / `Core #253`)**: Compiles finite ordered dependent display signatures of arbitrary finite arity into level-one C1 frames with `PullCertificate.verify_sound` and typed reindexing `PullCertificate.reindex_sound`.
  - **Reedy model steps (`#1672`–`#1674`, `#1731` / `Core #251`)**: Horizontal guard pullback, pasted prescriptions under mixed substitution, and the shared-parameter relative union test.
- **Active convergence to BR-2 / BR-3 (`#530`, `#31`)**: Remaining closure and joint soundness now route through **`#1732` (`status:ready`, marked extensions) → `#1742` (joint split C1 Reedy presentation) & `#1743` (strict section / derived fiber comparison) → `#703` (BR-2)**, which directly unblocks constant-finality transport (`#707`, paired with `#1799`) and covariant Yoneda transport (`#706`). `#690` is satisfied by `#1262` and is no longer an active blocker on `#696` or `#700`.

---

### Source checking and analytic targets for the first HTT transports

At Core `ff2b92e`, the installed C1v1 CLI checks a fixed directed-section signature and indexed clients over an ordered prefix of arbitrary finite length. Its project report traces each checked declaration and its verified earlier dependencies. The Lean verifier also replays ordinary lambda abstraction and typed β in verification forests. [Ordered C1v1 checks](https://github.com/higher-category-formalization/rzk-lean-core/pull/260) · [Ordinary Π replay](https://github.com/higher-category-formalization/rzk-lean-core/pull/261)

Constant finality still needs checked elaboration of its ordinary dependent telescope, including the explicit FunExt input and its earlier uses. Yoneda still needs source-linked elaboration of the interval, both hom endpoints and evaluation at the identity under its dependent telescope. A port may use a fresh proof of the same theorem, with its actual dependencies and assumptions checked on the written input. Historical reader diagnostics belong to optional compatibility work. [Independent source review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1978#issuecomment-7780791328) · [Finality source unit #1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799) · [Yoneda source unit #1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131) · [Source correspondence #708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708)

The reviewed map comparison fixes the targets in a single simplicial universe. Verified evidence covers the analytic maps and their tests. Both theorem transfers remain **Unverified**. [Reviewed map comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1979#issuecomment-7779005609) · [Transfer evidence tracker #1977](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1977)

| Result and source hypotheses | Actual complete-Segal-space target | Open comparison |
|---|---|---|
| **Constant finality.** Given types $A,B$, $b:B$, finality of $b$, and FunExt, the constant at $b$ has contractible incoming homs. [Rzk declaration](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/01-final-objects.rzk.md#L8-L22) | For complete Segal spaces $Y,X$, `IsFinalConstant Y X b` tests the ordered mapping space from each functor vertex $f$ to `constantFunctorVertex Y X b`. Uncurrying recovers the specified constant map. In every vertical degree the endpoints are $d_1=f$ and $d_0=\operatorname{const}(b)$. The walking arrow detects reversal. [Ordered fibers and Kan test](https://github.com/higher-category-formalization/lean-formalizations/blob/cab5938018ba82844075142585ec2e1c2a4d73a9/LeanFormalizations/CompleteSegalSpaces/Finality.lean#L158-L207) · [Target](https://github.com/higher-category-formalization/lean-formalizations/blob/cab5938018ba82844075142585ec2e1c2a4d73a9/LeanFormalizations/CompleteSegalSpaces/Finality.lean#L237-L267) | Interpret the function object, constant, and ordered hom, and compare the dependent products and paths with coherent sections and vertical homotopies. The #1372 extraction is **Conditional** on sound interpretation. The concrete interpretation and evaluation must supply the contraction for [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707). |
| **Covariant Yoneda.** For a Segal type $A$, a point $a$, a covariant family $C$, and FunExt, `evid` evaluates at $(a,\mathrm{id}_a)$ and is an equivalence. [Rzk declaration](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/09-yoneda.rzk.md#L198-L209) | Over a complete Segal space $X$, take a Reedy left fibration $p:E\to X$. The actual `covariantYonedaEvaluation p a` sends the derived vertical slice mapping space from the columnwise-join representable to the strict Kan fiber at $a$. On every simplicial parameter $K$, uncurrying identifies the first fiber projection with restriction along the marked identity times $K$. The other fiber projection is fixed. [Representable projection](https://github.com/higher-category-formalization/lean-formalizations/blob/cab5938018ba82844075142585ec2e1c2a4d73a9/LeanFormalizations/CompleteSegalSpaces/YonedaEvaluation.lean#L407-L421) · [Evaluation](https://github.com/higher-category-formalization/lean-formalizations/blob/cab5938018ba82844075142585ec2e1c2a4d73a9/LeanFormalizations/CompleteSegalSpaces/YonedaEvaluation.lean#L577-L737) | Identify the interpreted family and representable over $X$, carry the interpreted identity to the marked point, and compare application with the actual restriction on all parameters. Rasekh proves trivial fibrancy for the marked restriction from his arrow-object undercategory. Applying that proof to the Lean join model requires a pointed comparison over $X$. A direct proof for the join model is also possible. The interpreted map still needs its comparison for [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706). [Rasekh v3, Def. 3.41](https://arxiv.org/pdf/1711.03160v3#page=30) · [Cor. 3.50](https://arxiv.org/pdf/1711.03160v3#page=33) |

[#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715) needs both actual exports. For a native quasicategory application, [BR-5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) needs the point- and map-specific comparison. The pinned shared library proves the [zero-row and coherent-nerve biequivalences](https://github.com/higher-category-formalization/lean-formalizations/blob/cab5938018ba82844075142585ec2e1c2a4d73a9/LeanFormalizations/CompleteSegalSpaces/ModelCosmologicalBiequivalence.lean#L75-L100). For finality, compare the incoming CSS spaces to the Book right mapping spaces at the vertex representing the chosen constant, where `SimplicialMap.isHFinal_iff_isFinal` supplies the vertex criterion. For Yoneda, compare the two marked representables, the slice spaces and the fibers, preserving the evaluation square. [Book criterion](https://github.com/higher-category-formalization/higher-topos-theory/blob/2b342c226f620f28e3b43fa0ba740f8769a18193/HigherToposTheory/Chapter4/RightMappingComparisonConsequences.lean#L106-L119) · [#580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580)

### Constant finality and coherent sections

The [reviewed comparison for #1541](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1541#issuecomment-7702989366) is **Source-faithful** for two separate arguments. In the ordinary-type case of [Riehl–Shulman v5, Proposition 6.3](https://arxiv.org/pdf/1705.07442v5#page=32), an arrow from f to the constant at b gives a dependent family of arrows from f(a) to b by swapping the interval and object arguments. The inverse swap sends the family of centers to the center. The [Rzk proof](https://github.com/higher-category-formalization/rzk-formalizations/blob/d171b847b3e968dcc04bd3b42903b78b03f4ca1d/src/categories/01-final-objects.rzk.md#L8-L22) uses FunExt on the component contractions and then the retraction to obtain the contraction of the arrow.

Externally, take small complete Segal spaces A and B in one universe, with B Reedy fibrant and b final. Fix the **target** of the horizontal arrow object at b and project its source to B. For any f from A to B, sections of the pullback along f form the [ordered mapping space](https://github.com/higher-category-formalization/lean-formalizations/blob/db44b88b44d9e2020a6b55a57e3ff26b874a93ab/LeanFormalizations/CompleteSegalSpaces/Finality.lean#L159-L207) from f to the constant at b. Write F[1] for the horizontal interval and V[k] for the vertical k-simplex. In each vertical degree k, currying identifies both sides with maps out of A × F[1] × V[k] with source d₁ fixed by f and target d₀ fixed at b. The identification commutes with vertical operators and precomposition in A.

Apply [Rasekh v3, Theorem 3.44](https://arxiv.org/pdf/1711.03160v3#page=31) to the horizontal opposite ([endpoint clarification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1543)). The resulting right fibration has contractible fibers at degree zero. The last-vertex comparison makes the projection a Reedy trivial fibration. Lifting against A × ∂V[k] → A × V[k] over B gives contractibility of the section space. Coherence matters even for the walking arrow. Before imposing finality, a functor sending its generator to 1 in the one-object monoid (ℕ,+) forces the components of a transformation to the constant to satisfy r = s + 1. Independent choices would admit (0,0).

**Transfer remains Unverified.** The [checked section](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1372) is **Conditional** on the [sound interpretation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) at `[0]` and height three. For [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), compare the interpreted constant, ordered homs, dependent products and vertical paths on all tests, compatibly with substitution. Supply the FunExt argument and coherent input contraction, then recover the output contraction by evaluating the checked section. The external lifting argument alone leaves this evaluation open.

### Covariant Yoneda evaluation in complete Segal spaces

The #1406 comparison is **Source-faithful** for the synthetic statement and maps of Riehl–Shulman v5 Theorem 9.1 at organizational sHoTT `76c5b0c`. Evaluation at the identity and transport of the chosen element give the specified maps and their two inverse laws. The source proof uses ordinary `FunExt` for the two nested equalities in `yon-evid`. The paper retains its standing relative extensionality convention. A stratified port is **Conditional** on the shared small-type level, the successor requirements for object binders, and checked elaboration with the exact transitive dependencies. [#1406 reviewed comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1406#issuecomment-7688312072) · [Theorem 9.1](https://arxiv.org/pdf/1705.07442v5#page=46)

Full source-to-Lean and CSS applicability remain **Unverified**. At Core `f367bb5` a manually expanded certificate checks `φ a (id-hom A a) : C a`. The historical variable/application projection loses the dependent product and lambda. #1131 must tie the interval, endpoint restrictions, identity and evaluation to their source under the adopted language rules. #706 must identify the interpreted representable, marked identity and evaluation in every vertical degree, using coherent model validity from #703. [#1085 projection gap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1085#issuecomment-7665984181) · [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131) · [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) · [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)

Use a fixed universe of small simplicial sets for the horizontal levels of $X$ and $E$, and take the Rzk universe interpreting $A$ and the fibers of $C$ at a level that classifies those types and supports the dependent products in the statement. A Reedy left fibration is a Reedy fibration whose initial-vertex comparison $E_n\to X_n\times_{X_0}E_0$ is a weak equivalence for each $n$. Define $(X_{a/})_n=\{a\}\times_{X_0}X_{n+1}$ using the first vertex, with simplicial operators on the remaining vertices and projection to $X_n$ along the last $n+1$ vertices. Reedy fibrancy gives the relative matching fibrations by restriction along the horizontal boundaries. The Segal maps give the left-fibration comparisons by restricting to the first edge and the remaining $n$-simplex. The point $F[0]\to X_{a/}$ over $a$ is induced by the degeneracy $s_0(a)$, where $F[0]$ is the horizontal representable at $[0]$ with discrete vertical levels.

Compute the derived mapping space by the vertical simplicial enrichment of the Reedy slice. Its $k$-simplices are maps $X_{a/}\times\Delta[k]\to E$ over $X$, using the vertical simplex $\Delta[k]$. The source is Reedy cofibrant since Reedy cofibrations of simplicial spaces are monomorphisms, and the target is Reedy fibrant in the slice by the left-fibration hypothesis. Restrict along $F[0]\times\Delta[k]\to X_{a/}\times\Delta[k]$ to evaluate. The result is $\operatorname{Map}_{/X}(F[0],E)\cong \{a\}\times_{X_0}E_0=E_a$, the strict Kan fiber computing the homotopy fiber of $E_0\to X_0$.

The comparison must identify the interpreted context extension for $C$ with $E\to X$ and the interpreted total family $\sum_z\operatorname{hom}(a,z)$ with $X_{a/}\to X$. The latter identification must carry $(a,\operatorname{id}_a)$ to the degeneracy point. The comparison of the interpreted dependent function type with the slice mapping space must be compatible with simplicial parameters and application, so the square formed by the interpreted `evid` and the displayed restriction map commutes. This is the map-level obligation for transporting the equivalence.

The Lean API constructs the covariant representable and proves its projection is a Reedy left fibration. It evaluates vertical families at the degenerate identity into the strict Kan fiber and proves the identity equation. The comparison with the interpreted Rzk application is tracked in [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706). [lean-formalizations#458](https://github.com/higher-category-formalization/lean-formalizations/pull/458) · [#684](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/684)

| Direct unresolved dependency | Owner and evidence |
|---|---|
| Derivation and sound interpretation of the evaluation term | Lane C, [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5) then the checker and model work in [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). The target is the actual application in `evid`, with `id-hom` inhabiting the endpoint-restricted shape function. The kernel has dependent and guarded shape applications, typed β and substitution. The bounded checker replays universe formation and variable typing with explicit declaration dependencies. Replay of the actual evaluation and the fundamental soundness theorem remain open. |
| Equivalence of the specified evaluation | The historical proof uses `yon`, `evid-yon` and `yon-evid`, including covariant transport, the Segal unit law and FunExt. The transport can use any checked proof of equivalence for the same evaluation map with the required model, hypotheses and levels. Record the actual proof and its dependency inventory with the export. [Historical Rzk proof](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/09-yoneda.rzk.md) · [#1979 clarification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1979#issuecomment-7779650478) |
| Identification of evaluation in the concrete model | Lanes B and C must establish the comparison square for the same interpreted judgment, after the definitions and interpreted terms above are available. |

For the walking arrow $0\to1$, regarded as a horizontally simplicial nerve with discrete vertical levels, take the left fibration specified by $\varnothing\to *$. The undercategory of $0$ is the whole arrow category over the base, so it has no map over the base to this left fibration. The undercategory of $1$ is the point over $1$, and the unique map evaluates at its identity to the point in the fiber over vertex $1$. For the terminal base, take a Kan complex $K$ of type $B\mathbb Z$ and the left fibration with levels $K^{\Delta[n]}$. Then $X_{a/}=F[0]$ and evaluation identifies the mapping space with $K$, retaining $\pi_1\cong\mathbb Z$.

The shared [Track 02 Yoneda milestone](02-fibrations-and-straightening.md) uses this covariant form. Contravariant presheaves in Track 03 require the opposite-category construction that converts the representable left fibration to a representable right fibration. Riehl–Verity’s Theorem 5.7.1, in its dual form, provides a comparison in an ∞-cosmos. Martini–Wolf internal Yoneda also requires an ambient ∞-topos and change of base. [Riehl–Verity #8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) · [Martini–Wolf #10](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10)

### Zero objects in complete Segal spaces

| Synthetic declaration | Analytic target | Model and hypotheses |
|---|---|---|
| `is-zero-object A z` pairs `is-initial A z` with `is-final A z`. These require contractibility of `hom A z x` and `hom A x z`, respectively, for every `x : A`. [Rzk declaration](https://github.com/higher-category-formalization/rzk-formalizations/blob/8b8c288b080c2d8ae34a73cc64c0a0d56ca147ea/src/categories/99t-zero-morphisms.rzk.md#L17-L21) | A vertex $z$ of the object space is zero if $\operatorname{Map}_X(z,x)$ and $\operatorname{Map}_X(x,z)$ are contractible for every vertex $x$ of that space. [Lurie, *Higher Algebra*, Definition 1.1.1.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=18) | The Rzk predicate binds a type $A$ and a point $z$, with no Segal, Rezk, function-extensionality or extension-extensionality argument. Interpret $A$ as a Segal type in the bisimplicial model, with a Reedy-fibrant complete Segal space $X$ as the analytic target in the universe conventions above. Reedy fibrancy supplies the mapping-space model. Completeness belongs to the choice of target. |

With horizontal face maps $d_1$ for source and $d_0$ for target, the Reedy matching map at degree one is $(d_1,d_0)\colon X_1\to X_0\times X_0$. In the vertical simplicial direction this map is a Kan fibration, and the fiber over $(a,b)$ computes the homotopy fiber $\operatorname{Map}_X(a,b)$. The two fibers for $z$ are thus over $(z,x)$ for initiality and $(x,z)$ for finality.

The analytic API constructs these ordered Kan fibers and the point represented by the actual constant map in the ambient functor object. The resulting finality predicate uses the incoming fibers, with Reedy fibrancy needed for their Kan interpretation. The walking-arrow regression distinguishes both endpoints. [lean-formalizations#450](https://github.com/higher-category-formalization/lean-formalizations/pull/450) · [#683](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/683)

The future comparison must identify the interpreted object space with $X_0$, take the distinguished point to $z$, and give equivalences of spaces from the interpreted two hom-types to the corresponding ordered fibers. Those equivalences must preserve and reflect contractibility and cover the universal quantification over objects on both sides. The comparison uses the public CSS API from [#3](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3) and depends on [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5), and the model-soundness and transport stages BR-2/BR-3 in [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). The [quasicategory predicate in #49](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/49) and the [internal Rzk isomorphism criterion in #50](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/50) concern their respective models. Zero morphisms and exactness require subsequent correspondence entries.

For the walking arrow $0\to1$ with discrete vertical levels, the $0\to1$ mapping space is a point and the $1\to0$ mapping space is empty. Both endomorphism spaces are points. Thus $0$ is initial and $1$ is final, and each fails the other condition. In a complete Segal space presenting the ordinary category of finite pointed sets, the mapping spaces have the weak homotopy types of the discrete sets of based maps. The singleton pointed set has exactly one based map to and from every object, including pointed sets with more than one element. Both fibers are contractible, so the singleton is zero.

## Tracked Open Problems on the Critical Path

- [Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity](../open-problems/direct-restriction-and-coercion-coherence.md)
- [Universe Hierarchy, MPL Separation & Strict Stability](../open-problems/universe-hierarchy-and-strict-stability.md)
- [Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence](../open-problems/triangulated-modalities-and-directed-univalence.md)
- [Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms](../open-problems/normalization-and-tope-conversion.md)
