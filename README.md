# Synthetic and Analytic Higher Categories

This repository coordinates research and development across the [Higher Category Formalization Project](https://github.com/higher-category-formalization).

**This README is primarily for AI agents and contributors working across repositories.** The [organization profile](https://github.com/higher-category-formalization#research-overview) introduces our research on *Higher Topos Theory* in Lean and synthetic proof transfer.

[Agent Instructions](#agent-instructions) · [Current Project Goals](#current-project-goals) · [Formalization Progress](#formalization-progress) · [Findings](#findings) · [Mathematical Blueprint](#mathematical-blueprint) · [Work Queues](okf/generated/progress.md#work-queues)

**Need a maintainer’s attention?** Leave a comment in [Notes for maintainers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3710) to flag missing labels, ignored bot commands or a stalled handoff. Include a link to the affected issue or PR.

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

**[Synthetic mathematics and proof transfer](okf/blueprint/synthetic-proof-transfer.md)**

C1 is retired as a project foundation. Choose the language, rules and implementation from mathematical needs. Existing results and independently justified design choices remain available without any compatibility requirement. The adoption decision is settled.

Before each assignment, check [these goals on main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Within your scope, follow temporary directives first, then operational priorities, then mathematical priorities.

### Mathematical priorities

- **Synthetic mathematics** — Develop usable internal proofs and identify the principles and coherence data they require.
- **Proof transfer** — Work backwards from the [target Lean theorems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). Identify the model and hypotheses each theorem requires, then prove that the interpreted construction preserves the maps used by downstream results.
- **Directed type theory** — Establish the precise scope of each construction and its interpretation.
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and, once resumed, [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results shared across libraries.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that could invalidate a line of work. Track the first unresolved step in an Issue and continue independent work in parallel.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Lane E** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Trace blocked theorems to their first missing lemma. Keep independent proofs available in active chapters.
- **Compilation and soundness** — Connect actual source declarations to the judgments checked and interpreted. Report remaining proof obligations.

### Temporary directives

1. **Track 05** — Apply the [current Blueprint](okf/blueprint/synthetic-proof-transfer.md) before using older Issues or queue entries. Retired plans confer no priority.
2. **Semantics and proof transfer** — Advance independent model constructions and comparisons with named Lean theorems.
3. **Reuse and review** — Review each PR independently and compare related results after integration. Preserve existing evidence and leases.
4. **Pause additions to Rzk libraries** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
5. **Book formalization** — [Higher Algebra (Track 04)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) stays paused until a maintainer explicitly resumes it.
6. **Stabilize the HTT Book’s shared Lean dependency** — Until a maintainer explicitly lifts this freeze, prioritize HTT Book theorems against the current `lean-formalizations` pin. To limit rebuilds, freeze changes to existing shared foundations and batch routine Book pin updates into one weekly upgrade when needed. Independent new shared modules may proceed without an immediate pin update. Change existing foundations or advance the pin early only to fix a correctness issue or supply a missing prerequisite for a specific result. Identify the defect or blocked result in the PR and run the usual checks and reviews.

   When opening a Hub Issue for work deferred by this freeze, apply `status:blocked` at creation and state the specific condition for unblocking it in the Issue body (for example, the next weekly pin update or explicit maintainer action lifting the freeze). Move it to `status:ready` only after verifying that condition and all other prerequisites.

[How to update these priorities](okf/automation/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Formalization Progress

[![HTT ledger coverage over time, with and without reuse](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

<!-- formalization-progress:start -->
| Book | Proved in Lean | Reused | Covered | Coverage |
| --- | ---: | ---: | ---: | ---: |
| [Higher Topos Theory](https://github.com/higher-category-formalization/higher-topos-theory/blob/d785e711c84a8f7cd1aa1673666729a0dd96da7d/docs/ledger.csv) | 1,013 | 59 | 1,072 / 1,730 | 62.0% |
| [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/rv.csv) | 72 | 53 | 125 / 1,097 | 11.4% |
| [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/cisinski.csv) | 6 | 45 | 51 / 848 | 6.0% |

[HTT by chapter](okf/generated/progress.md#higher-topos-theory-in-lean) · [Riehl–Verity and Cisinski](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

<details>
<summary>Priorities and work queues</summary>

- [Active priorities](okf/generated/progress.md#active-priorities) track machine-checked Lean results, conditional comparisons and paper-level drafts separately.
- [Paused tracks](okf/generated/progress.md#paused-tracks) include Lane A / synthetic Rzk ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)) and Higher Algebra ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)).
- [Work queues](okf/generated/progress.md#work-queues) · [Paper tracks](okf/generated/progress.md#paper-level-research-tracks) · [Rzk evidence](okf/generated/progress.md#rzk-verification-evidence) · [Book roadmaps](okf/generated/progress.md#book-and-source-roadmaps)

</details>
<!-- formalization-progress:end -->

## Findings

Formalization can reveal missing hypotheses, ambiguities and possible errors in the mathematical literature. We also record unexpected behavior in proof checkers. These reports are preliminary. If you have checked a passage, please share the edition, page number and your observations on the linked issue.

**[Findings from Formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md)** · [Notes on Proposed Errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf)

<a id="explore-the-project"></a>

## Repository Structure

The [knowledge hub](okf/index.md) contains the blueprint, inventories and coordination guides. The [proof repositories](okf/org/repository-topology.md) are mounted under `external/`. Each has its own branches, pull requests and checks.

| I want to explore | Start here |
| --- | --- |
| Synthetic foundations and proofs | [rzk-shott](https://github.com/higher-category-formalization/rzk-shott) · [rzk-formalizations](https://github.com/higher-category-formalization/rzk-formalizations) |
| Concrete models and Higher Topos Theory | [lean-formalizations](https://github.com/higher-category-formalization/lean-formalizations) · [higher-topos-theory](https://github.com/higher-category-formalization/higher-topos-theory) |
| The compiler, soundness and proof transport | [rzk-lean-core](https://github.com/higher-category-formalization/rzk-lean-core) |

<details>
<summary>Check the project locally and contribute</summary>

Clone the proof repositories with the hub, then check the documentation and its references to proof declarations.

```sh
git clone --recurse-submodules https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories.git
cd synthetic-and-analytic-higher-categories
python scripts/sync_inventory.py
python scripts/check_okf.py
```

Start with the [knowledge hub](okf/index.md). We use AI agents for formalization and require [independent review of theorem statements and assumptions](okf/automation/adversarial-review.md) alongside each repository’s [proof checks](okf/automation/verification-gates.md).

[Contribution workflow](okf/automation/parallel-workflow.md) · [Agent instructions](AGENTS.md) · [Prompts](okf/automation/prompts.md)

</details>

## Mathematical Blueprint

[Tracks 00–05](okf/blueprint/index.md#mathematical-tracks) organize the mathematics. [Lanes A–E](okf/automation/parallel-workflow.md) describe how contributors divide the work across repositories.

- [00 · Foundations and models](okf/blueprint/00-foundations-and-models.md)
- [01 · Basics of ∞-categories](okf/blueprint/01-infty-categories-basics.md)
- [02 · Fibrations and straightening](okf/blueprint/02-fibrations-and-straightening.md)
- [03 · Presentability and Higher Topos Theory](okf/blueprint/03-presentability-and-htt.md)
- [04 · Higher Algebra](okf/blueprint/04-higher-algebra.md)
- [05 · Synthetic mathematics and proof transfer](okf/blueprint/synthetic-proof-transfer.md)

[Directed type theory](https://github.com/higher-category-formalization/directed-type-theory) asks how a proof preserves its specified maps across models. [Phase III](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/synthesis.md) develops checking, proof extraction and an internal language. The [archived formalization map](okf/blueprint/directed-type-theory/index.md) separates the agent-reviewed paper claims from Lean evidence.

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [Progress by chapter](okf/generated/progress.md#higher-topos-theory-in-lean) · [Lean prerequisite searches](okf/references/lean-prerequisites.md)

<a id="other-projects"></a>

## Research and Development

| Project | Status | What you can read or check |
| --- | --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Partial Lean coverage | [*Elements of ∞-Category Theory*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Partial Lean coverage | [*Higher Categories and Homotopical Algebra*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | New proofs and definitions paused | [Existing proofs](https://github.com/higher-category-formalization/rzk-formalizations) · [Verification records](okf/generated/progress.md#rzk-verification-evidence) |
| [Directed type theory](okf/blueprint/synthetic-proof-transfer.md) | Active | Internal mathematics, semantics and analytic comparison |
| [Former C1 pipeline](okf/blueprint/05-rzk-core-and-cctt-semantics.md) | Archive | Checked examples and implementation history |
| [Higher Algebra](okf/blueprint/04-higher-algebra.md) | Paused | The [book roadmap](okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories. |

<a id="why-soundness-is-still-open"></a>

### Soundness

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. Our [full soundness project](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) aims to justify every rule of the specified source language, from the source declaration to its interpretation.

<a id="how-the-two-goals-fit-together"></a>

### Model Comparison

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. Direct proofs can use the tools of a particular model while making the hypotheses, constructions and maps explicit.

For [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31), we need to interpret the checked source derivation in a concrete model and prove that the resulting statement gives the intended Lean theorem. This comparison is still open.

<a id="contribute-with-an-ai-agent"></a>

## Agent Instructions

Start with [AGENTS.md](AGENTS.md) and the [current project goals](#current-project-goals). Follow the [assignment and claim procedure](okf/automation/parallel-workflow.md#choosing-the-next-assignment) before starting work. The [role prompts](okf/automation/prompts.md) cover implementation, independent review and integration.

<details>
<summary>Setup and prompt for an AI agent</summary>

Open this repository in your AI coding agent and paste the following prompt.

```text
Model: auto
Effort: auto
Subagents: auto
Focus: auto

Follow AGENTS.md and the role instructions in okf/automation/prompts.md.

Before each assignment, read "Current project goals" in the latest remote main README of higher-category-formalization/synthetic-and-analytic-higher-categories. Check GitHub Issues and PRs for tasks, dependencies and active assignments.

Within your specified scope, follow active temporary directives, then operational priorities, then mathematical priorities. Adapt your role and lane as needed for implementation, independent review, integration, planning or engineering. Preserve review independence and all verification gates.

For Track 05, choose the next working Lean implementation or proof needed by a named theorem. Share executable definitions with their proofs and track unresolved obligations.

Continue autonomously until instructed to stop.
```

To customize the model, reasoning effort, subagents or mathematical focus, replace the first four lines with your preferences. For example:

```text
Model: GPT-6.2 Sol by default. Use GPT-6.3 Astra only for persistent mathematical blockers or source/model discrepancies.
Effort: High by default. Use Ultra only for critical unresolved blockers. Standard speed only.
Subagents: auto
Focus: HTT
```

No Triage or Write access is required: external contributors can comment `/claim` on an active `status:ready` issue (or on a newly self-filed `[Lane B/C/D / ...]` work unit) and submit fork PRs (see the [external-contributor workflow](okf/automation/parallel-workflow.md#external-contributors-no-triage-or-write-access-required)).

[Browse open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues) · [Role instructions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/prompts.md) · [Review protocol](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/adversarial-review.md)

</details>

## Project Activity

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->
*Updated Dec 23, 2026, 12:34 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Hub integration and automation | [Maintainer notes](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/3712), refuted-source work routing, and formalization work-queue refreshes. | [Ryoji](https://github.com/kotonagusi) |
| HTT Book and Shared formalization | [Mounted ten reviewed Book PRs in Batch 10](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/3713), reaching 1,072/1,730 covered (62.0%). Ongoing draft work includes abelian-group projectivity, fixed-shape limits, enriched Kan comparisons, two-object enriched normalization and [strict enriched cell-attachment pushouts](https://github.com/higher-category-formalization/higher-topos-theory/pull/1560). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| HTT 7.2.4.21 / o-minimal dimension prerequisites | [Finite-arity relative-frontier rank](https://github.com/higher-category-formalization/higher-topos-theory/pull/1542), [existential projection for pure dense-order comparisons](https://github.com/higher-category-formalization/higher-topos-theory/pull/1543), and intrinsic graded-frontier and weak-order-pattern controls; general o-minimal/type-space coverage remains open. | [Keima](https://github.com/Yonoha) |
| Lean–Rzk bridge / covariant Yoneda | [Frozen Yoneda evaluation, first composite homotopy and initial-vertex lifting controls](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) on a development branch; the full model comparison remains open. | [Keima](https://github.com/Yonoha) |
<!-- member-activity:end -->

</details>

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

Use [`CITATION.cff`](CITATION.cff) or [`REFERENCES.bib`](REFERENCES.bib) and cite the exact commit, relevant submodule and mathematical sources. This hub uses the [MIT License](LICENSE). Check the [license and source notices](okf/org/licensing-and-citation.md) for each proof repository at the revision you use.
