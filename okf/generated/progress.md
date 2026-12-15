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

`█▋░░░░░░░░░░░░░░░░░░` **8.5%** (147 / 1,730)

105 proved · 42 reused · [HTT ledger at `dba03f7`](https://github.com/higher-category-formalization/higher-topos-theory/blob/dba03f7be25b85b4c41fd042e93578582c7fe367/docs/ledger.csv)

<details>
<summary>Coverage by chapter and appendix</summary>

| Scope | Covered | Proved | Reused |
| --- | ---: | ---: | ---: |
| Chapter 1 | 50/110 (45.5%) | 37 | 13 |
| Chapter 2 | 74/177 (41.8%) | 59 | 15 |
| Chapter 3 | 0/128 (0.0%) | 0 | 0 |
| Chapter 4 | 17/162 (10.5%) | 9 | 8 |
| Chapter 5 | 6/427 (1.4%) | 0 | 6 |
| Chapter 6 | 0/297 (0.0%) | 0 | 0 |
| Chapter 7 | 0/203 (0.0%) | 0 | 0 |
| Appendix A | 0/226 (0.0%) | 0 | 0 |

</details>

## Work queues

**2026-12-16 06:50 JST** · Issue labels by lane. Done counts use rolling windows. Ready can include paused work. Lane E can integrate without a separate Issue.

| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Arzk+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 1 | 0 | 120 |
| [B · Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Alean+label%3Akind%3Awork-unit) | 2 | 2 | 17 | 4 | 40 | 905 |
| [C · Core](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Acore+label%3Akind%3Awork-unit) | 2 | 0 | 3 | 42 | 33 | 158 |
| [D · Blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Ablueprint+label%3Akind%3Awork-unit) | 0 | 0 | 2 | 7 | 4 | 36 |
| [E · Integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Aintegrator+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 0 | 0 | 5 |

**Outside the tracked projects** [#1814](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1814), [#1819](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1819)

### Long-term projects

Checked = top-level tracker boxes. Projects can share open units. See the [integration log](../log.md) for milestones.

| Tracker | Checked | Open units | Focus |
| --- | ---: | ---: | --- |
| [Higher Algebra #29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) | 3/6 | 0 | [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) |
| [Synthetic HTT #30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | 0/4 | 1 | Library [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) · Read-only comparisons ([#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) |
| [First transports #31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | 1/5 | 26 | First transfers on C1; constant-finality root ([#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)) |
| [Full Rzk verification #530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) | 0/6 | 20 | Guarded C1 interpretation ([#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732), [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)) |
| [HTT library reuse #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) | 4/6 | 12 | Compare the fibrant slice for HTT Lemma 2.2.3.9 |
| [Standalone Rzk compiler in Lean 4 #1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) | 0/5 | 3 | Ordered C1 imports ([#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798)) and finality root ([#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)) |
| [Directed type theory #1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) | 0/6 | 52 | C1 kernel, typed patches and analytic comparisons |

<details>
<summary>Checklists and linked work units by project</summary>

**Higher Algebra** · HA-W1, HA-W3, HA-W5 checked (3/6)

- No open units

**Synthetic HTT** · No stage checked (0/4)

- Blocked [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088)

**First transports** · BR-1 checked (1/5)

- Ready [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560), [#1610](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1610)
- In review [#1608](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1608), [#1609](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1609), [#1611](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1611), [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676), [#1677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1677), [#1678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1678), [#1679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1679), [#1795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1795)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131), [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)

**Full Rzk verification** · 0/6 acceptance criteria checked · 59/74 child boxes checked

- Ready [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560)
- In review [#1795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1795), [#1834](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1834)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131), [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835), [#1836](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1836)

**HTT library reuse** · 4/6 migration steps checked

- Ready [#1704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1704)
- Claimed [#1807](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1807), [#1844](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1844)
- In review [#1608](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1608), [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676), [#1826](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1826), [#1829](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1829), [#1838](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1838), [#1840](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1840), [#1842](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1842)
- Blocked [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725), [#1642](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1642)

**Standalone Rzk compiler in Lean 4** · 0/5 acceptance criteria checked · 11/13 child boxes checked

- Ready [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798)
- In review [#1809](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1809)
- Blocked [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)

**Directed type theory** · 0/6 areas checked

- Ready [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560), [#1610](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1610), [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798)
- In review [#1608](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1608), [#1609](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1609), [#1611](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1611), [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676), [#1677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1677), [#1678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1678), [#1679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1679), [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732), [#1735](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1735), [#1736](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1736), [#1769](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1769), [#1809](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1809), [#1813](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1813)
- Blocked [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598), [#1599](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1599), [#1600](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1600), [#1601](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601), [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602), [#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603), [#1738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1738), [#1739](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1739), [#1740](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1740), [#1741](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1741), [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742), [#1743](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1743), [#1744](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1744), [#1747](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1747), [#1748](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1748), [#1749](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1749), [#1750](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1750), [#1751](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1751), [#1752](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1752), [#1753](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1753), [#1754](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1754), [#1755](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1755), [#1756](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1756), [#1757](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1757), [#1758](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1758), [#1759](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1759), [#1763](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1763), [#1764](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1764), [#1765](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1765), [#1766](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1766), [#1767](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1767), [#1768](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1768), [#1777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1777), [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799), [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835)

[Full snapshot](issue-progress.json)

</details>

<details>
<summary>C1 development milestones · open units</summary>

The six milestones group active implementation work. For paper scope, executable behavior, local proofs, general results, instances and independent comparison see the [evidence map](../blueprint/directed-type-theory/index.md).

| Milestone | Ready | Claimed | In review | Blocked |
| --- | --- | --- | --- | --- |
| M1 · Explicit kernel | – | – | – | – |
| M2 · Certified checker | – | – | – | – |
| M3 · Source and CLI | [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798) | – | – | [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799) |
| M4 · Model and comparisons | – | – | [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676) [#1677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1677) | – |
| M5 · Extraction | – | – | – | – |
| M6 · Internal language | – | – | [#1678](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1678) [#1679](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1679) | – |

Only open work units with a milestone in the title are listed. An empty cell confers no mathematical credit. [Implementation order](../blueprint/directed-type-theory/implementation-roadmap.md)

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
