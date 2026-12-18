---
type: progress-dashboard
title: Formalization Progress
description: Active priorities, book coverage, project queues, proof advice and Rzk verification evidence.
---

# Formalization Progress

[Active priorities](#active-priorities) · [Paused tracks](#paused-tracks) · [Paper tracks](#paper-level-research-tracks) · [HTT ledger](#higher-topos-theory-in-lean) · [Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · [Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)

## Active priorities

See the [current project goals](../../README.md#current-project-goals). Machine-checked Lean results cover the stated scope. [Conditional comparisons](../blueprint/index.md#source-applicability) depend on extra premises or unresolved source matches. Paper-only claims await formalization.

| Priority | Evidence | Next steps |
| --- | --- | --- |
| **Standalone C1 compiler (Lean 4)** ([#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587)) | Machine-checked Lean kernel slices ([#1662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1662)–[#1670](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1670), [#1733](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1733), [#1737](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1737)), C1v1 CLI ([#1671](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1671)), dependent display sharpening ([#1746](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1746)), dependent-sum projection replay ([#1769](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1769)) and literal based J replay for one directed root ([#1777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1777)) | General dependent replacement and congruence ([#1738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1738)); [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798) → [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799) |
| **Source-to-model soundness & first transfers** ([#530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530), [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)) | Machine-checked Lean components include the ordinal Reedy hierarchy ([#1262](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1262)), bounded direct soundness ([#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560)) and C1 guards, substitution and moving union ([#1672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1672)–[#1674](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1674), [#1731](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1731)). End-to-end comparisons remain conditional. | [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) → [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742) / [#1743](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1743) → [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) → [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707) (finality), then [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) (Yoneda). Direct classifier [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835) |
| **[Higher Topos Theory in Lean](#higher-topos-theory-in-lean)** ([#580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580)) | Machine-checked Lean ledger, 185 proved · 51 reused / 1,730 at [`4352acb`](https://github.com/higher-category-formalization/higher-topos-theory/blob/4352acb3983bd621decbcfadc8f19547c809cbec/docs/ledger.csv) | Reuse the foundational quasicategory and CSS library in [`lean-formalizations`](../../external/lean-formalizations) |
| **Directed type theory & transfer audits** ([#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587), [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) | Paper-only C1 specification frozen at `8c97f8ab`. Scoped Lean comparisons include native identity insertion ([#1860](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1860)) and prescribed-extension spaces ([#1882](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1882), [#1892](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1892), [#1895](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1895)); these do not establish the general theorem. | Independent Lane D audits of companion papers ([#1834](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1834), [#1883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883), [#1884](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1884)) → [#1885](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1885), [#1887](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1887)–[#1889](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1889) |

## Paused tracks

**Lane A · Synthetic Rzk** (`rzk-formalizations`, `rzk-shott`, [#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)) stays paused until a maintainer explicitly lifts or narrows the pause. Read-only audits ([#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) and minimal C1 compiler examples remain in scope. Lean HTT ([#580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580)) continues.

The [pause rationale](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1772#issuecomment-7748468982) prioritizes the stratified C1 compiler ([#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090)), soundness ([#530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530)) and first transfers ([#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)) while source-fidelity gaps ([#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) are resolved. The [narrow pilot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30#issuecomment-7747821431) for [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088) was retracted. It neither claims the issue nor restarts Lane A.

**Paper-level dependencies** vary by result. The [`okf/tiny/`](https://github.com/higher-category-formalization/directed-type-theory/tree/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) draft at `e22dd61e` needs audit ([#1834](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1834)). Related work covers the erratum ([#1833](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1833)), non-tiny direct classifier ([#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835)), cubical `rar` comparison ([#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709)) and post-C1 powered locks ([#1836](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1836)). These carry no Lean completion credit and impose no blanket prerequisite for restarting Lane A.

**Track 04 · Higher Algebra** ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)) [remains paused](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011). The staged paper gateways ([#1885](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1885) / [#1886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1886) and [#1890](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1890)) do not resume implementation.

## Paper-level research tracks

These drafts are paper-only. Lean verification of their full claims remains open.

| Draft | Revision | Specification | Tracker, audit and follow-ups |
| --- | --- | --- | --- |
| [Phase III C1](https://github.com/higher-category-formalization/directed-type-theory/tree/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3) | `d63a8df` | `8c97f8ab716bc372` | [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) |
| [`okf/tiny/`](https://github.com/higher-category-formalization/directed-type-theory/tree/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) | `e22dd61` | `23b28d8e6b81d5cc` | Audit [#1834](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1834) → [#1833](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1833), [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#1836](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1836) |
| [`okf/algorithms/`](https://github.com/higher-category-formalization/directed-type-theory/tree/e29d3a2445c8544dc0c0e83cde4cfe0422611ade/okf/algorithms) | `e29d3a2` | `6b5ad07df004fc34` | Audit [#1883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883) → [#1740](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1740), [#1741](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1741), [#1751](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1751) |
| [`okf/transfer/`](https://github.com/higher-category-formalization/directed-type-theory/tree/7a0ae24627fe0f15a52fc45ab6db8d088fce571f/okf/transfer) | `7a0ae24` | `416eeb2270439cfe` | Audit [#1883](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1883) → [#1885](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1885), [#1887](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1887), [#1886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1886), [#1752](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1752), [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) |
| [`okf/cat-universe/`](https://github.com/higher-category-formalization/directed-type-theory/tree/1aad1b5e5a3e143eae257990fb7673c70acecc49/okf/cat-universe) | `1aad1b5` | `d0a4379b7c9c3d7f` | Audit [#1884](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1884) → [#1888](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1888), [#1889](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1889), [#1890](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1890) (paused under [#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)) |

## Higher Topos Theory in Lean

`██▋░░░░░░░░░░░░░░░░░` **13.6%** (236 / 1,730)

![HTT ledger coverage over time, with and without reuse](htt.svg)

185 proved · 51 reused · [HTT ledger at `4352acb`](https://github.com/higher-category-formalization/higher-topos-theory/blob/4352acb3983bd621decbcfadc8f19547c809cbec/docs/ledger.csv)

<details>
<summary>Coverage by chapter and appendix</summary>

| Scope | Covered | Proved | Reused |
| --- | ---: | ---: | ---: |
| Chapter 1 | 62/110 (56.4%) | 48 | 14 |
| Chapter 2 | 107/177 (60.5%) | 88 | 19 |
| Chapter 3 | 20/128 (15.6%) | 20 | 0 |
| Chapter 4 | 30/162 (18.5%) | 21 | 9 |
| Chapter 5 | 17/427 (4.0%) | 8 | 9 |
| Chapter 6 | 0/297 (0.0%) | 0 | 0 |
| Chapter 7 | 0/203 (0.0%) | 0 | 0 |
| Appendix A | 0/226 (0.0%) | 0 | 0 |

</details>

## Riehl–Verity and Cisinski in Lean

![Source coverage in shared Lean](shared-books.svg)

Each numbered item counts once per book. Partial results are excluded. The initial search may have missed reusable results.

- [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/docs/ledgers/rv.csv) — 72 proved · 52 reused / 1,097 (11.30%)
- [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/docs/ledgers/cisinski.csv) — 2 proved · 42 reused / 848 (5.19%)

[Baseline at `05b4a78`](https://github.com/higher-category-formalization/lean-formalizations/tree/05b4a782f43c75a47ae8a27453577f41edb3960a) · [Ledger methodology and initial review](https://github.com/higher-category-formalization/lean-formalizations/pull/807)

The December 10–18, 2026 baseline estimates when the required declarations became available. Mathlib reuse starts at the dependency pin. Daily ledger snapshots replace these estimates from the first recorded ledger revision onward.

## Work queues

**2026-12-19 00:54 JST** · Issue labels by lane. Done counts use rolling windows. Ready can include paused work. Lane E can integrate without a separate Issue.

| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Arzk+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 1 | 0 | 16 |
| [B · Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Alean+label%3Akind%3Awork-unit) | 0 | 9 | 57 | 14 | 57 | 655 |
| [C · Core](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Acore+label%3Akind%3Awork-unit) | 2 | 0 | 2 | 53 | 0 | 166 |
| [D · Blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Ablueprint+label%3Akind%3Awork-unit) | 4 | 0 | 9 | 4 | 0 | 37 |
| [E · Integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Aintegrator+label%3Akind%3Awork-unit) | 0 | 1 | 0 | 0 | 7 | 20 |

**Outside the tracked projects** [#2063](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2063), [#2147](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2147), [#2148](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2148), [#2181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2181), [#2182](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2182), [#2244](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2244)

### Long-term projects

Checked = top-level tracker boxes. Projects can share open units. See the [integration log](../log.md) for milestones.

| Tracker | Checked | Open units | Focus |
| --- | ---: | ---: | --- |
| [Higher Algebra #29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) | 3/6 | 2 | [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) |
| [Synthetic HTT #30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | 0/4 | 1 | Library [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) · Read-only comparisons ([#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)) |
| [First transports #31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | 1/5 | 22 | First transfers on C1; constant-finality root ([#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)) |
| [Full Rzk verification #530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) | 0/6 | 27 | Guarded C1 interpretation ([#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732), [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)) |
| [HTT library reuse #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) | 4/6 | 74 | Compare the fibrant slice for HTT Lemma 2.2.3.9 |
| [Standalone Rzk compiler in Lean 4 #1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) | 0/5 | 8 | Ordered C1 imports ([#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798)) and finality root ([#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799)) |
| [Directed type theory #1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) | 0/6 | 50 | C1 kernel, typed patches and analytic comparisons |

<details>
<summary>Checklists and linked work units by project</summary>

**Higher Algebra** · HA-W1, HA-W3, HA-W5 checked (3/6)

- In review [#1884](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1884)
- Blocked [#1890](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1890)

**Synthetic HTT** · No stage checked (0/4)

- Blocked [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088)

**First transports** · BR-1 checked (1/5)

- Ready [#2175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2175)
- In review [#1795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1795), [#2176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2176)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131), [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799), [#2179](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2179), [#2183](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2183), [#2186](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2186)

**Full Rzk verification** · 0/6 acceptance criteria checked · 59/74 child boxes checked

- In review [#1795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1795), [#1834](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1834), [#1884](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1884), [#2176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2176)
- Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703), [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704), [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), [#708](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/708), [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709), [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710), [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711), [#712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712), [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714), [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715), [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131), [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835), [#1836](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1836), [#1886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1886), [#1887](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1887), [#1888](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1888), [#2180](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2180), [#2184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2184), [#2186](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2186)

**HTT library reuse** · 4/6 migration steps checked

- Claimed [#1807](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1807), [#2051](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2051), [#2054](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2054), [#2253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2253), [#2254](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2254)
- In review [#1936](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1936), [#2052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2052), [#2068](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2068), [#2167](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2167), [#2170](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2170), [#2171](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2171), [#2174](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2174), [#2189](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2189), [#2190](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2190), [#2191](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2191), [#2192](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2192), [#2194](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2194), [#2195](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2195), [#2196](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2196), [#2198](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2198), [#2199](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2199), [#2200](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2200), [#2201](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2201), [#2203](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2203), [#2204](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2204), [#2205](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2205), [#2206](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2206), [#2207](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2207), [#2208](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2208), [#2210](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2210), [#2214](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2214), [#2216](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2216), [#2217](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2217), [#2218](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2218), [#2219](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2219), [#2220](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2220), [#2221](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2221), [#2222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2222), [#2223](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2223), [#2225](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2225), [#2226](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2226), [#2227](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2227), [#2228](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2228), [#2229](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2229), [#2230](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2230), [#2231](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2231), [#2232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2232), [#2233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2233), [#2234](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2234), [#2235](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2235), [#2236](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2236), [#2237](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2237), [#2238](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2238), [#2239](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2239), [#2240](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2240), [#2241](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2241), [#2242](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2242), [#2243](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2243), [#2245](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2245), [#2246](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2246), [#2247](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2247), [#2248](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2248), [#2251](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2251), [#2252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2252)
- Blocked [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725), [#1642](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1642), [#1889](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1889), [#1939](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1939), [#2003](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2003), [#2162](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2162), [#2193](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2193), [#2197](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2197), [#2202](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2202), [#2211](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2211)

**Standalone Rzk compiler in Lean 4** · 0/5 acceptance criteria checked · 12/14 child boxes checked

- Ready [#1993](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1993), [#2175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2175), [#2177](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2177), [#2178](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2178)
- Blocked [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799), [#2179](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2179), [#2183](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2183), [#2185](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2185)

**Directed type theory** · 0/6 areas checked

- Ready [#1937](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1937)
- Claimed [#2011](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2011)
- In review [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732), [#1884](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1884), [#1936](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1936), [#1996](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1996), [#1997](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1997), [#1998](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1998), [#2001](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2001)
- Blocked [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563), [#1600](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1600), [#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602), [#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603), [#1738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1738), [#1739](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1739), [#1740](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1740), [#1741](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1741), [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742), [#1743](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1743), [#1744](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1744), [#1747](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1747), [#1748](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1748), [#1749](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1749), [#1750](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1750), [#1751](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1751), [#1752](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1752), [#1753](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1753), [#1754](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1754), [#1755](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1755), [#1756](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1756), [#1757](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1757), [#1758](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1758), [#1759](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1759), [#1763](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1763), [#1764](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1764), [#1765](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1765), [#1766](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1766), [#1767](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1767), [#1768](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1768), [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799), [#1835](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1835), [#1885](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1885), [#1886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1886), [#1887](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1887), [#1888](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1888), [#1889](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1889), [#1890](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1890), [#1939](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1939), [#2000](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2000), [#2005](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2005)

[Full snapshot](issue-progress.json)

</details>

<details>
<summary>C1 development milestones · open units</summary>

The six milestones group active implementation work. For paper scope, executable behavior, local proofs, general results, instances and independent comparison see the [evidence map](../blueprint/directed-type-theory/index.md).

| Milestone | Ready | Claimed | In review | Blocked |
| --- | --- | --- | --- | --- |
| M1 · Explicit kernel | – | – | – | – |
| M2 · Certified checker | – | – | – | – |
| M3 · Source and CLI | – | – | – | [#1799](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1799) |
| M4 · Model and comparisons | – | – | – | – |
| M5 · Extraction | – | – | – | – |
| M6 · Internal language | – | – | – | – |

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

Regenerate offline with `python scripts/sync_progress.py`. Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.
