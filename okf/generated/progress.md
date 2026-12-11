---
type: progress-dashboard
title: Formalization Progress
description: Selected milestones, book coverage, project queues, proof advice and Rzk verification evidence.
---

# Formalization Progress

[HTT ledger](#higher-topos-theory-in-lean) · [Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · [Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)

## Organization roadmap

`█████████▋░░░░░░░░░░` **48.1%** (13 / 27)

This score counts selected deliverables across [Blueprint tracks 00–05](../blueprint/index.md). Each row counts once. Complete means its stated deliverable is formalized. Partial means prerequisites or some of the deliverable are formalized. Specified means a target has been documented. Open means the deliverable remains open. The percentages describe these rows only. Whole-book coverage and verification evidence appear separately.

| Project | Selected milestones completed |
| --- | --- |
| sHoTT foundations (Rzk) | `████████████████████` **100.0%** (2 / 2) |
| Higher Topos Theory in Rzk | `████████████████░░░░` **80.0%** (4 / 5) |
| Quasicategories and fibrations in Lean | `███████████████░░░░░` **75.0%** (3 / 4) |
| Filtered colimits and presentability in Lean | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Rzk | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Lean | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Algebraic K-theory | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Rzk–Lean model comparison | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Rzk Core and Path 2 semantics | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |

## Higher Topos Theory in Lean

Source: [HTT ledger at `30469fb`](https://github.com/higher-category-formalization/higher-topos-theory/blob/30469fb831bfb8f3c86cef67acfb0a5b70465509/docs/ledger.csv). Coverage counts `proved` and `reused` entries among all ledger items in each row.

| Scope | Coverage | Proved | Reused |
| --- | --- | ---: | ---: |
| **Full book** | `▋░░░░░░░░░░░░░░░░░░░` **3.2%** (56 / 1,730) | 48 | 8 |
| Chapter 1 | `██████▎░░░░░░░░░░░░░` **31.8%** (35 / 110) | 27 | 8 |
| Chapter 2 | `██▎░░░░░░░░░░░░░░░░░` **11.9%** (21 / 177) | 21 | 0 |
| Chapter 3 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 128) | 0 | 0 |
| Chapter 4 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 162) | 0 | 0 |
| Chapter 5 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 427) | 0 | 0 |
| Chapter 6 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 297) | 0 | 0 |
| Chapter 7 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 203) | 0 | 0 |
| Appendix A | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 226) | 0 | 0 |

## Work queues

Hub snapshot **2026-12-12 08:46 JST**. Each work unit counts once in its lane. The last two columns count completed issues with `status:done` in rolling windows. Lane E also integrates changes without opening a work unit. Ready labels include released work on paused projects.

| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Arzk+label%3Akind%3Awork-unit) | 2 | 0 | 0 | 0 | 71 | 106 |
| [B · Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Alean+label%3Akind%3Awork-unit) | 5 | 1 | 3 | 1 | 378 | 563 |
| [C · Core](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Acore+label%3Akind%3Awork-unit) | 0 | 2 | 1 | 25 | 32 | 33 |
| [D · Blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Ablueprint+label%3Akind%3Awork-unit) | 3 | 0 | 0 | 0 | 5 | 9 |
| [E · Integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Aintegrator+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 0 | 2 | 2 |

### Long-term projects

Parent checkboxes describe different goals. They do not affect the roadmap score. Linked work may serve multiple projects. Check current handoffs before claiming a unit. The [snapshot](issue-progress.json) includes all matched issue numbers.

| Tracker | Parent checklist | Linked work units | Mathematical focus |
| --- | --- | --- | --- |
| [Higher Algebra #29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) | HA-W1, HA-W3, HA-W5 checked (3/6) | [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) · Released [#549](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/549), [#634](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/634) | Compare the restored looped square ([#549](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/549)) and right mapping spaces ([#634](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/634)). W5 covers K-theory specifications. |
| [Synthetic HTT #30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | No stage checked (0/4) | Ready [#733](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/733) | R1 has the fixed-shape diagonal criterion and final-object case ([#734](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/734)); comparison with cardinal-bounded simplicial filteredness is open. R3 needs compatible descent maps ([#733](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/733)). |
| [First transports #31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | No stage checked (0/5) | Claimed [#691](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/691), [#803](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/803) · In review [#698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/698), [#763](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/763), [#800](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/800) · Blocked [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5), [#688](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/688), [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690) (+22) | Both cosmological functors, hom recovery, and the coherent-nerve local-equivalence criterion are mounted ([#779](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/779), [#784](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/784), [#788](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/788), [#792](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/792)). The counit is an isomorphism at poset nerves ([#795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/795)); the general comparison remains open. The CSS finality and Yoneda evaluation targets are mounted ([#683](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/683), [#684](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/684)); the Rzk comparisons remain in [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707) and [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706). |
| [Full Rzk verification #530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) | 0/6 acceptance criteria checked · 30/71 child boxes checked | Check parent [#677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/677), [#678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/678), [#679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/679), [#680](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/680), [#681](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/681), [#682](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/682), [#683](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/683), [#684](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/684), [#686](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/686), [#687](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/687), [#689](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/689) · Claimed [#691](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/691), [#803](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/803) · In review [#698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/698) · Ready [#667](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/667) · Blocked [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5), [#688](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/688), [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690) (+22) | Split Reedy comprehension, invariant conversion, dependent validity and the bounded source binding are mounted ([#686](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/686), [#689](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/689), [#681](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/681), [#557](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/557)). Manifest replay ([#698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/698)), implicit coercions ([#691](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/691)) and faithful section lookup ([#803](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/803)) remain separate from full source-to-model soundness ([#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712)) and corpus replay ([#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714)). |
| [HTT library reuse #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) | 2/6 migration steps checked | Ready [#13](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/13), [#777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/777) | Coherent realization and its vertex formula are mounted ([#782](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/782), [#785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/785)). The comparison with the Book left mapping space remains the source premise ([#777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/777), [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725)). The ordinary join switch is now mounted ([#766](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/766)); the queue snapshot can lag serial integration. Track finality in [#13](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/13). |

### Informal mathematical research

Astra notes on open Lane C work units are proof advice. They confer no review verdict or formal credit.

- [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5#issuecomment-7630157278) · Counterexample · The present variable denotation cannot realize two cumulative universe typings
- [#688](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/688#issuecomment-7630403515) · Informal proof · Inserting recursive hypotheses requires a projection of each constructor prefix
- [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690#issuecomment-7629822957) · Partial result · The size obstruction for literal fibers and a split classifier using ordinal presentations
- [#691](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/691#issuecomment-7629781028) · Conditional proof · Distinct lift and forget paths agree on boundary-constrained codes
- [#692](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/692#issuecomment-7630172266) · Informal proof · The guarded shape display realizes point and dependent elimination
- [#693](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/693#issuecomment-7630306793) · Conditional proof · A vertical path over a constructor and a transported-endpoint method have equivalent spaces of witnesses
- [#694](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/694#issuecomment-7630333058) · Partial result · Opposite acts on Reedy displays, while naïve flat can destroy fibrancy
- [#695](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/695#issuecomment-7629945989) · Informal proof · A two-sort model for mixed lattice terms with a sharp finite test
- [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696#issuecomment-7629775717) · Informal proof · The free-standing restriction over a horizontal face is a small Reedy display
- [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700#issuecomment-7629829270) · Partial result · Finite prefixes preserve validity. higher universe codes need a coherent choice
- [#701](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/701#issuecomment-7630447677) · Informal proof · Reordering complete branches preserves a dependent match, but reordering their arguments does not
- [#702](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/702#issuecomment-7630007055) · Counterexample · A sharp endpoint cover can fail on the generic edge even when both endpoint conversions compute
- [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703#issuecomment-7630452425) · Conditional proof · A Reedy left fibration supplies coherent covariance and transport witnesses
- [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704#issuecomment-7630255475) · Partial result · Indexed vectors and nonrecursive path signatures in Reedy displays
- [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706#issuecomment-7630085100) · Conditional proof · A pointed comparison identifies Yoneda evaluation in every simplicial degree
- [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707#issuecomment-7630089798) · Conditional proof · Vertexwise finality supplies a coherent source witness and the correct functor hom
- [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709#issuecomment-7629960837) · Conditional proof · Why the simplicial model alone cannot supply a nondegenerate externally tiny interval
- [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710#issuecomment-7630457021) · Partial result · Comparing the mixed and simplicial models on the shared shape fragment
- [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711#issuecomment-7630039167) · Conditional proof · Realizing the assumptions reported at one root suffices for its checked dependency history
- [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715#issuecomment-7630653028) · Conditional proof · comparing only maps to and from a proposed zero object suffices for the CSS export

## Rzk verification evidence

The roadmap percentage counts **Complete** deliverables among selected milestones. Each row below needs its own evidence. **Unknown** means evidence is missing or stale, **outside fragment** means a rule is unsupported, and **conditional** identifies a result that depends on stated assumptions.

**Directed univalence.** The example is [`S-is-rezk-II`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L2596) in the organizational `rzk-shott` fork at `76c5b0c`. It uses [`FunExt`, `WeakFunExt` and `ExtExt`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L8-L10). The corpus also postulates [`rar`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/01-tiny.rzk.md#L43). The [pinned source dependency scan](https://github.com/higher-category-formalization/rzk-lean-core/blob/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies/README.md) traces a possible path from this declaration to `rar`; it does not establish elaborated or conversion dependencies. The full dependency and assumption audit remains open in [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709).

| Stage | Evidence for this declaration |
| --- | --- |
| Upstream typecheck | **Passed**. [Rzk v0.11.4](https://github.com/higher-category-formalization/rzk-shott/actions/runs/48761740828/job/149903147210) checked all 33 modules without `--allow-holes` at [this pin](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/542#issuecomment-7622617696). The [recorded optimized postfix comparison](https://github.com/higher-category-formalization/rzk-formalizations/blob/586ac54659fff554e5d0f73a46b534e1547ca690/scripts/compare-rzk-checkers.md#default-check-results) also passed all 33 modules at this same sHoTT pin. At the [revised formalizations pin](https://github.com/higher-category-formalization/rzk-formalizations/blob/3ce70761cf42cafd19c9fc621f239170bdc7eea5/scripts/compare-rzk-checkers.md#explicit-retraction-law), v0.11.4 passed all 243 modules; the optimized postfix run checked only through the revised declaration in module 115. Full optimized acceptance of that separate corpus remains unverified. The later [v0.11.4 typecheck](https://github.com/higher-category-formalization/rzk-formalizations/actions/runs/48898721336/job/150383917138) passed for the mounted formalizations revision `a3082da87cd405a92353b694fb02cbeb99b5a257`. This is upstream typechecking, not Lean replay. |
| Optional RSTT diagnostic | **Unknown**. No linked declaration result for [`--rstt-safe=error`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/532#issuecomment-7626460266). |
| Source-linked stratified Lean replay | **Unknown**. The [universe test for `S`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530#issuecomment-7629312479) covers level constraints. Full declaration replay needs [separate evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714). |
| Named model and hypotheses | **Unknown**. The [modal rule comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/667) and [interpretation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) still need witnesses for the modalities, tiny interval and reachable assumptions. |
| End to end | **Unknown**. Link the [source-to-model theorem](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712) to [the checked corpus instance](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714) at the same judgment. |


## Book and source roadmaps

Each bar shows the tracked proposal stages in source order. `█` Complete · `▒` Partial · `░` Open. Partial stages have formalized components or prerequisites. These stages measure proposal milestones independently of the HTT item ledger and the organization roadmap.

| Source | Stage progress |
| --- | --- |
| Cisinski — Higher Categories and Homotopical Algebra | `▒▒░░` 0 / 4 complete · 2 partial |
| Riehl–Verity — Elements of ∞-Category Theory | `▒░░▒` 0 / 4 complete · 2 partial |
| Lurie — Higher Algebra | `▒░░░` 0 / 4 complete · 1 partial |
| Clausen–Scholze — Condensed Mathematics | `░░░` 0 / 3 complete · 0 partial |
| Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories | `▒▒░░` 0 / 4 complete · 2 partial |

### Cisinski — Higher Categories and Homotopical Algebra

[Hub roadmap #9](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CIS-1 | Ch. 3 · Joyal model structure, equivalences, joins and slices | Partial | [Track 01](../blueprint/01-infty-categories-basics.md) |
| CIS-2 | Ch. 4–5 · Finality, limits, fibrations and Yoneda | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| CIS-3 | Ch. 6 · Pointwise Kan extensions and limits | Open | — |
| CIS-4 | Ch. 7 · Localization and calculus of fractions | Open | — |

### Riehl–Verity — Elements of ∞-Category Theory

[Hub roadmap #8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| RV-1 | ∞-Cosmoi and homotopy 2-categories | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |
| RV-2 | Adjunctions, limits and comma constructions | Open | — |
| RV-3 | Cartesian fibrations and model-independent Yoneda | Open | — |
| RV-4 | Cosmological functors and the CSS–quasicategory comparison | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |

### Lurie — Higher Algebra

[Hub roadmap #6](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/6)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| HA-1 | Pointed and stable ∞-categories | Partial | [Track 04](../blueprint/04-higher-algebra.md) |
| HA-2 | ∞-Operads and symmetric monoidal ∞-categories | Open | — |
| HA-3 | Algebras, modules and monadicity | Open | — |
| HA-4 | Presentable tensor products and Eₖ-algebras | Open | — |

### Clausen–Scholze — Condensed Mathematics

[Hub roadmap #7](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/7)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CM-1 | Condensed sets, anima and abelian groups | Open | — |
| CM-2 | Solid modules | Open | — |
| CM-3 | Analytic rings and gaseous modules | Open | — |

### Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories

[Hub roadmap #10](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| MW-1 | Internal fibrations and straightening | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| MW-2 | Internal Yoneda, adjunctions and Kan extensions | Partial | [Track 03](../blueprint/03-presentability-and-htt.md) |
| MW-3 | Internal presentability and localizations | Open | — |
| MW-4 | Interpretation in an ambient ∞-topos | Open | — |

## Blueprint milestones by project

These rows cover the current roadmap across synthetic Rzk, analytic Lean, Higher Algebra, K-theory, and the verifier and semantics tracks.

### sHoTT foundations (Rzk)

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Segal and Rezk foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Covariant closures and directed univalence | Complete | [00](../blueprint/00-foundations-and-models.md) |

### Higher Topos Theory in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointwise limits and Kan extensions | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Synthetic Yoneda lemma | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Quillen B for fibration base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Descent, flattening and marked localization constructions | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and the Giraud characterization | Partial | [03](../blueprint/03-presentability-and-htt.md) |

### Quasicategories and fibrations in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Quasicategory foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Strong finality and contractible spaces of final vertices | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Left and right fibrations under composition and base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Straightening and unstraightening | Open | [02](../blueprint/02-fibrations-and-straightening.md) |

### Filtered colimits and presentability in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Strict κ-filtered colimits of κ-filtered quasicategories | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Accessibility, presentability and the adjoint functor theorem | Partial | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and Giraud characterization in Lean | Open | [03](../blueprint/03-presentability-and-htt.md) |

### Higher Algebra in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Zero morphisms in pointed Segal types | Complete | [04](../blueprint/04-higher-algebra.md) |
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
| Joyal–Tierney comparison of CSS and quasicategories | Partial | [00](../blueprint/00-foundations-and-models.md) |
| End-to-end transport of covariant Yoneda evaluation | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

### Rzk Core and Path 2 semantics

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Cube substitution and sound tope certificate checking | Complete | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Verifier for full universe-stratified Rzk | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Direct CCTT restriction semantics and concrete bisimplicial soundness | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

Regenerate offline with `python scripts/sync_progress.py`. Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.
