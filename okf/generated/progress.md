---
type: progress-dashboard
title: Formalization Progress
description: Selected milestones, book coverage, project queues, proof advice and Rzk verification evidence.
---

# Formalization Progress

[HTT ledger](#higher-topos-theory-in-lean) · [Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · [Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)

## Organization roadmap

`█████▉░░░░░░░░░░░░░░` **29.6%** (8 / 27)

Only Complete results count at their stated scope. [Source comparisons](../blueprint/index.md#source-applicability) marked Conditional or Unverified remain outside the score. Book coverage and verification evidence are separate.

| Project | Complete |
| --- | ---: |
| sHoTT foundations (Rzk) | 0/2 |
| Higher Topos Theory in Rzk | 0/5 |
| Quasicategories and fibrations in Lean | 3/4 |
| Filtered colimits and presentability in Lean | 1/3 |
| Higher Algebra in Rzk | 1/3 |
| Higher Algebra in Lean | 0/2 |
| Algebraic K-theory | 0/2 |
| Rzk–Lean model comparison | 2/3 |
| Rzk Core and Path 2 semantics | 1/3 |

## Higher Topos Theory in Lean

`▊░░░░░░░░░░░░░░░░░░░` **4.3%** (74 / 1,730)

61 proved · 13 reused · [HTT ledger at `9658a9a`](https://github.com/higher-category-formalization/higher-topos-theory/blob/9658a9a6aa881b0db65f493a7e7e1b066cd45101/docs/ledger.csv)

<details>
<summary>Coverage by chapter and appendix</summary>

| Scope | Covered | Proved | Reused |
| --- | ---: | ---: | ---: |
| Chapter 1 | 47/110 (42.7%) | 35 | 12 |
| Chapter 2 | 27/177 (15.3%) | 26 | 1 |
| Chapter 3 | 0/128 (0.0%) | 0 | 0 |
| Chapter 4 | 0/162 (0.0%) | 0 | 0 |
| Chapter 5 | 0/427 (0.0%) | 0 | 0 |
| Chapter 6 | 0/297 (0.0%) | 0 | 0 |
| Chapter 7 | 0/203 (0.0%) | 0 | 0 |
| Appendix A | 0/226 (0.0%) | 0 | 0 |

</details>

## Work queues

**2026-12-14 19:46 JST** · Issue labels by lane. Done counts use rolling windows. Ready can include paused work. Lane E can integrate without a separate Issue.

| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Arzk+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 1 | 3 | 120 |
| [B · Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Alean+label%3Akind%3Awork-unit) | 1 | 2 | 30 | 3 | 88 | 827 |
| [C · Core](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Acore+label%3Akind%3Awork-unit) | 0 | 1 | 1 | 14 | 60 | 112 |
| [D · Blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Ablueprint+label%3Akind%3Awork-unit) | 9 | 0 | 0 | 0 | 9 | 22 |
| [E · Integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Aintegrator+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 0 | 1 | 5 |

### Long-term projects

Checked = top-level tracker boxes. Projects can share open units. See the [integration log](../log.md) for milestones.

| Tracker | Checked | Open units | Focus |
| --- | ---: | ---: | --- |
| [Higher Algebra #29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) | 3/6 | 0 | [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) |
| [Synthetic HTT #30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | 0/4 | 10 | Library [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) · Read-only comparisons ([#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) |
| [First transports #31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | 1/5 | 46 | Final objects ([#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707)) and Yoneda evaluation ([#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706)) |
| [Full Rzk verification #530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) | 0/6 | 16 | Interpret general substitutions and dependent applications ([#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)) |
| [HTT library reuse #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) | 4/6 | 6 | Compare cubical and simplicial lifting tests ([#1520](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1520)) |
| [Standalone Rzk compiler in Lean 4 #1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) | 0/5 | 2 | Check the fourth ind-path argument at its substituted motive ([#1521](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1521)) |

<details>
<summary>Checklists and linked work units by project</summary>

**Higher Algebra** · HA-W1, HA-W3, HA-W5 checked (3/6)

- No open units

**Synthetic HTT** · No stage checked (0/4)

- Ready [#1391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391), [#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392), [#1393](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1393), [#1394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1394), [#1395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1395), [#1397](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1397), [#1398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1398), [#1399](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1399), [#1400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1400)
- Blocked [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088)

**First transports** · BR-1 checked (1/5)

- Claimed [#1524](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1524), [#1525](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1525)
- In review [#1379](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1379), [#1382](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1382), [#1385](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1385), [#1389](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1389), [#1407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1407), [#1412](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1412), [#1416](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1416), [#1419](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1419), [#1424](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1424), [#1427](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1427), [#1430](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1430), [#1432](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1432), [#1436](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1436), [#1439](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1439), [#1445](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1445), [#1451](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1451), [#1456](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1456), [#1460](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1460), [#1468](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1468), [#1472](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1472), [#1477](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1477), [#1481](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1481), [#1489](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1489), [#1493](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1493), [#1502](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1502), [#1508](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1508), [#1513](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1513), [#1518](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1518), [#1521](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1521), [#1523](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1523)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131)

**Full Rzk verification** · 0/6 acceptance criteria checked · 59/74 child boxes checked

- Claimed [#1525](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1525)
- In review [#1521](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1521)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131)

**HTT library reuse** · 4/6 migration steps checked

- Ready [#1076](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1076)
- Claimed [#1520](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1520)
- In review [#1516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1516)
- Blocked [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725), [#1087](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1087), [#1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111)

**Standalone Rzk compiler in Lean 4** · 0/5 acceptance criteria checked · 11/11 child boxes checked

- Claimed [#1525](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1525)
- In review [#1521](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1521)

[Full snapshot](issue-progress.json)

</details>

### Informal mathematical research

Astra notes on open Lane C work units are proof advice. They confer no review verdict or formal credit.

<details>
<summary>Research notes (10)</summary>

- [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696#issuecomment-7629775717) · Informal proof · The free-standing restriction over a horizontal face is a small Reedy display
- [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700#issuecomment-7629829270) · Partial result · Finite prefixes preserve validity. higher universe codes need a coherent choice
- [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703#issuecomment-7630452425) · Conditional proof · A Reedy left fibration supplies coherent covariance and transport witnesses
- [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704#issuecomment-7630255475) · Partial result · Indexed vectors and nonrecursive path signatures in Reedy displays
- [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706#issuecomment-7630085100) · Conditional proof · A pointed comparison identifies Yoneda evaluation in every simplicial degree
- [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707#issuecomment-7630089798) · Conditional proof · Vertexwise finality supplies a coherent source witness and the correct functor hom
- [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709#issuecomment-7629960837) · Conditional proof · Why the simplicial model alone cannot supply a nondegenerate externally tiny interval
- [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710#issuecomment-7630457021) · Partial result · Comparing the mixed and simplicial models on the shared shape fragment
- [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711#issuecomment-7630039167) · Conditional proof · Realizing the assumptions reported at one root suffices for its checked dependency history
- [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715#issuecomment-7630653028) · Conditional proof · comparing only maps to and from a proposed zero object suffices for the CSS export

</details>

## Rzk verification evidence

**Conditional source claims** · [Kan extensions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391), [Quillen A](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392) and [Quillen B](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1397). [All comparisons](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387).

**Rezk completeness of S** · [`S-is-rezk-II`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L2596) at `76c5b0c`. **Unknown** means evidence is missing or stale.

| Stage | Evidence |
| --- | --- |
| Upstream typecheck | **Passed**. [Rzk v0.11.4](https://github.com/higher-category-formalization/rzk-shott/actions/runs/48761740828/job/149903147210) checked all 33 modules without `--allow-holes` at [this pin](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/542#issuecomment-7622617696). |
| RSTT diagnostic | **Unknown** · [RSTT profile](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/532#issuecomment-7626460266) |
| Lean replay | **Unknown** · [Full declaration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714) |
| Model and assumptions | **Unknown** · [Witnesses](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) |
| End to end | **Unknown** · [Source to model](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712) |

<details>
<summary>Assumptions, historical checks and missing evidence</summary>

The [recorded optimized postfix comparison](https://github.com/higher-category-formalization/rzk-formalizations/blob/586ac54659fff554e5d0f73a46b534e1547ca690/scripts/compare-rzk-checkers.md#default-check-results) also passed all 33 modules at this same sHoTT pin. At the [revised formalizations pin](https://github.com/higher-category-formalization/rzk-formalizations/blob/3ce70761cf42cafd19c9fc621f239170bdc7eea5/scripts/compare-rzk-checkers.md#explicit-retraction-law), v0.11.4 passed all 243 modules. The optimized postfix run checked only through the revised declaration in module 115. Full optimized acceptance of that separate corpus remains unverified. The [v0.11.4 typecheck](https://github.com/higher-category-formalization/rzk-formalizations/actions/runs/49069949795/job/150940939261) passed for the historical formalizations revision `f09b66e0d50d26ce458480f6d4edd0762a268089`. The [independent review](https://github.com/higher-category-formalization/rzk-formalizations/pull/116#issuecomment-7647460511) checked 272 project modules plus a scratch module on the reviewed PR head. This job establishes upstream typechecking only.

**Directed univalence.** [`dua`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L817-L822) and Rezk completeness are different declarations. The example is [`S-is-rezk-II`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L2596) in the organizational `rzk-shott` fork at `76c5b0c`. It uses [`FunExt`, `WeakFunExt` and `ExtExt`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L8-L10). The corpus also postulates [`rar`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/01-tiny.rzk.md#L43). The [pinned source dependency scan](https://github.com/higher-category-formalization/rzk-lean-core/blob/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies/README.md) traces a possible path from this declaration to `rar`. Elaboration and conversion dependencies remain unverified. The [reviewed source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/826#issuecomment-7641099903) distinguishes directed univalence, Rezk completeness and reflection; it is not a source-linked Lean replay. The full dependency and assumption audit remains open in [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709).

- No declaration-specific result is linked for `--rstt-safe=error`.
- The [universe test for `S`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530#issuecomment-7629312479) covers level constraints only.
- The [modal rule comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/667) needs witnesses for the modalities, tiny interval and reachable assumptions.
- End-to-end verification needs the [checked instance](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714) and the model theorem at the same judgment.

</details>


## Book and source roadmaps

Partial stages have checked components or prerequisites. These counts are separate from the HTT ledger.

| Source | Complete | Partial |
| --- | ---: | ---: |
| [Cisinski — Higher Categories and Homotopical Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | 0/4 | 3 |
| [Riehl–Verity — Elements of ∞-Category Theory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | 0/4 | 3 |
| [Lurie — Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/6) | 0/4 | 1 |
| [Clausen–Scholze — Condensed Mathematics](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/7) | 0/3 | 0 |
| [Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10) | 0/4 | 2 |

<details>
<summary>Stage targets and Blueprint evidence</summary>

### Cisinski — Higher Categories and Homotopical Algebra

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CIS-1 | Ch. 3 · Joyal model structure, equivalences, joins and slices | Partial | [Track 01](../blueprint/01-infty-categories-basics.md) |
| CIS-2 | Ch. 4–5 · Finality, limits, fibrations and Yoneda | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| CIS-3 | Ch. 6 · Pointwise Kan extensions and limits | Open | — |
| CIS-4 | Ch. 7 · Localization and calculus of fractions | Partial | [Track 01](../blueprint/01-infty-categories-basics.md) |

### Riehl–Verity — Elements of ∞-Category Theory

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| RV-1 | ∞-Cosmoi and homotopy 2-categories | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |
| RV-2 | Adjunctions, limits and comma constructions | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |
| RV-3 | Cartesian fibrations and model-independent Yoneda | Open | — |
| RV-4 | Cosmological functors and the CSS–quasicategory comparison | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |

### Lurie — Higher Algebra

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| HA-1 | Pointed and stable ∞-categories | Partial | [Track 04](../blueprint/04-higher-algebra.md) |
| HA-2 | ∞-Operads and symmetric monoidal ∞-categories | Open | — |
| HA-3 | Algebras, modules and monadicity | Open | — |
| HA-4 | Presentable tensor products and Eₖ-algebras | Open | — |

### Clausen–Scholze — Condensed Mathematics

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CM-1 | Condensed sets, anima and abelian groups | Open | — |
| CM-2 | Solid modules | Open | — |
| CM-3 | Analytic rings and gaseous modules | Open | — |

### Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| MW-1 | Internal fibrations and straightening | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| MW-2 | Internal Yoneda, adjunctions and Kan extensions | Partial | [Track 03](../blueprint/03-presentability-and-htt.md) |
| MW-3 | Internal presentability and localizations | Open | — |
| MW-4 | Interpretation in an ambient ∞-topos | Open | — |

</details>

## Blueprint milestones by project

<details>
<summary>All 27 milestones and their status</summary>

Complete credits the named result only. Conditional flags a variant or an extra premise. Unverified flags a missing comparison. Partial covers components or prerequisites. Specified means a documented target. Open means the result is outstanding.

### sHoTT foundations (Rzk)

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Segal and Rezk foundations | Unverified | [00](../blueprint/00-foundations-and-models.md) |
| Covariant closures and directed univalence | Conditional | [00](../blueprint/00-foundations-and-models.md) |

### Higher Topos Theory in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointwise limits and Kan extensions | Conditional | [01](../blueprint/01-infty-categories-basics.md) |
| Synthetic Yoneda lemma | Unverified | [02](../blueprint/02-fibrations-and-straightening.md) |
| Quillen B for fibration base change | Conditional | [02](../blueprint/02-fibrations-and-straightening.md) |
| Descent, flattening and marked localization constructions | Unverified | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and the Giraud characterization | Partial | [03](../blueprint/03-presentability-and-htt.md) |

### Quasicategories and fibrations in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Quasicategory foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Strong finality and contractible spaces of final vertices | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Left and right fibrations under composition and base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Straightening and unstraightening | Partial | [02](../blueprint/02-fibrations-and-straightening.md) |

### Filtered colimits and presentability in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Strict κ-filtered colimits of κ-filtered quasicategories | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Accessibility, presentability and the adjoint functor theorem | Partial | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and Giraud characterization in Lean | Open | [03](../blueprint/03-presentability-and-htt.md) |

### Higher Algebra in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Zero morphisms in a Segal type with a specified zero object (ExtExt for absorption) | Complete | [04](../blueprint/04-higher-algebra.md) |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Higher Algebra in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Algebraic K-theory

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Exact and Waldhausen ∞-categories and connective K-theory | Specified | [04](../blueprint/04-higher-algebra.md) |
| Additivity and BGT corepresentability | Specified | [04](../blueprint/04-higher-algebra.md) |

### Rzk–Lean model comparison

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Coherent nerve and realization adjunction | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Cosmological biequivalences of CSS and quasicategories (Riehl–Verity E.2.2) | Complete | [00](../blueprint/00-foundations-and-models.md) |
| End-to-end transport of covariant Yoneda evaluation | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

### Rzk Core and Path 2 semantics

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Cube substitution and sound tope certificate checking | Complete | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Verifier for full universe-stratified Rzk | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Direct CCTT restriction semantics and concrete bisimplicial soundness | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

</details>

Regenerate offline with `python scripts/sync_progress.py`. Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.
