# Synthetic and Analytic Higher Categories

**Can a proof about ∞-categories written in Rzk give us a theorem in Lean?** We have proved the same theorem about final objects independently in both systems. We are working to show that the synthetic proof carries over to a concrete model.

We also formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) directly in Lean. This gives us a way to compare the statements, hypotheses and proofs in the two approaches.

[Formalization progress](#formalization-progress) · [Other Projects](#other-projects) · [Mathematical roadmap](okf/blueprint/index.md) · [Findings](#findings) · [AI contributor guide](#contribute-with-an-ai-agent)

## Formalization progress

[![HTT ledger coverage over time, with and without reuse](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

[Book counts at Hub revision `c0d4299f`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/c0d4299ffcb5a310a5e302c57f9edca18f9299a1/okf/generated/progress.md#higher-topos-theory-in-lean) · [Latest chapter breakdown](okf/generated/progress.md#higher-topos-theory-in-lean)

| Higher Topos Theory | Proved in Lean | Reused | Covered | Coverage |
| --- | ---: | ---: | ---: | ---: |
| Chapters 1–7 and Appendix A | 686 | 60 | 746 / 1,730 | 43.1% |

## Other Projects

The two Lean book counts use the same [snapshot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/c0d4299ffcb5a310a5e302c57f9edca18f9299a1/okf/generated/progress.md#riehlverity-and-cisinski-in-lean) as the HTT table.

| Project | Status | What you can read or check |
| --- | --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Partial Lean coverage | [*Elements of ∞-Category Theory*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) covers 125 of 1,097 entries, including 53 reused results. |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Partial Lean coverage | [*Higher Categories and Homotopical Algebra*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) covers 51 of 848 entries, including 45 reused results. |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | New proofs and definitions paused | [Existing proofs](https://github.com/higher-category-formalization/rzk-formalizations) include the final-object example. [Verification records](okf/generated/progress.md#rzk-verification-evidence) track the checks. |
| [Directed type theory (DTT)](okf/blueprint/directed-type-theory/index.md) | Active | The [C1 implementation roadmap](okf/blueprint/directed-type-theory/implementation-roadmap.md) connects the rules of the theory to an independent verifier in Lean. |
| [mRsk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982) | Active | The [compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) targets C1. [Soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) and [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remain open. |
| [Higher Algebra](okf/blueprint/04-higher-algebra.md) | Paused | The [book roadmap](okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories. |

[![Riehl–Verity source coverage in Lean](okf/generated/rv.svg)](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

[![Cisinski source coverage in Lean](okf/generated/cisinski.svg)](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

## Findings

[Findings from formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md) lists **unverified reports** of possible source errors, missing assumptions and checker behavior. If you recognize a passage, please share your edition and page number on the linked issue.

## Final objects in sets

Every set has exactly one map to a one-point set. These maps commute with every arrow in a diagram, so every diagram of sets has a unique map to the constant one-point diagram.

## Why soundness is still open

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. Our [full soundness project](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) aims to justify every rule of mRsk, from the source declaration to its interpretation.

## How the two goals fit together

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. To reuse the Rzk proof about final objects, we also need to show that its definition of “final” gives the intended condition in the model.

Our [first tests of proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) are final objects and the [Yoneda lemma in complete Segal spaces](okf/blueprint/05-rzk-core-and-cctt-semantics.md#covariant-yoneda-evaluation-in-complete-segal-spaces). Both transfers are still open.

## Explore the project

| I want to explore | Start here |
| --- | --- |
| Synthetic foundations and proofs | [rzk-shott](https://github.com/higher-category-formalization/rzk-shott) · [rzk-formalizations](https://github.com/higher-category-formalization/rzk-formalizations) |
| Concrete models and Higher Topos Theory | [lean-formalizations](https://github.com/higher-category-formalization/lean-formalizations) · [higher-topos-theory](https://github.com/higher-category-formalization/higher-topos-theory) |
| The compiler, soundness and proof transport | [rzk-lean-core](https://github.com/higher-category-formalization/rzk-lean-core) |

[Tracks 00–05](okf/blueprint/index.md#mathematical-tracks) organize the mathematics. [Lanes A–E](okf/automation/parallel-workflow.md) describe how contributors divide the work across repositories.

[Directed type theory](https://github.com/higher-category-formalization/directed-type-theory) asks how a proof preserves its specified maps across models. [Phase III](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/synthesis.md) develops checking, proof extraction and an internal language. The [formalization map](okf/blueprint/directed-type-theory/index.md) separates the agent-reviewed paper claims from Lean evidence.

This repository [pairs statements and assumptions](okf/blueprint/index.md) across the two approaches. The [proof repositories](okf/org/repository-topology.md) are mounted under `external/`.

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [Progress by chapter](okf/generated/progress.md#higher-topos-theory-in-lean)

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->
*Updated Dec 21, 2026, 14:25 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Hub integration and automation | [Refreshed the verified formalization work queues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/commit/d6be5ca70895a97eac74a22469ee48a2abf23b99) and coordinated [reviewed Book handoffs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2737). | [Ryoji](https://github.com/kotonagusi) |
| HTT Book and Shared integration | [Mounted 13 reviewed Book PRs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/3249) and [merged seven more reviewed results in the Book repository](https://github.com/higher-category-formalization/higher-topos-theory/pull/1154). | [Ryoji](https://github.com/kotonagusi) |
| Cisinski quasicategory foundations | [Mounted the reviewed Shared foundations update](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/3027), bringing the Cisinski ledger to 6 proved and 45 reused. | [Ryoji](https://github.com/kotonagusi) |
<!-- member-activity:end -->

</details>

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

<details>
<summary>Coverage, priorities and work queues</summary>

<!-- formalization-progress:start -->
- [Active priorities](okf/generated/progress.md#active-priorities) track machine-checked Lean results, conditional comparisons and paper-level drafts separately.
- [HTT in Lean](okf/generated/progress.md#higher-topos-theory-in-lean) — 686 proved · 60 reused / 1,730 (43.1%) at [`7cafe91`](https://github.com/higher-category-formalization/higher-topos-theory/blob/7cafe91b1eb14a051eb7815952b417505051eb5f/docs/ledger.csv).
- [Paused tracks](okf/generated/progress.md#paused-tracks) include Lane A / synthetic Rzk ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)) and Higher Algebra ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)).
- [Work queues](okf/generated/progress.md#work-queues) · [Paper tracks](okf/generated/progress.md#paper-level-research-tracks) · [Rzk evidence](okf/generated/progress.md#rzk-verification-evidence) · [Book roadmaps](okf/generated/progress.md#book-and-source-roadmaps)
<!-- formalization-progress:end -->

</details>

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

**[mRsk · project policy and roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982)**

mRsk (from Japanese *murasaki*) is a variant of Rzk designed for synthetic higher category theory. It replaces Rzk’s single universe with a hierarchy of universes and distinguishes flat and directed contexts, with explicit rules for moving between them. It also adds fixed and moving marks to extension types. For a family of arrows, the fixed check tests each arrow separately. The moving check also tests edges along which the parameter varies.

We aim to keep [familiar Rzk notation](okf/blueprint/05-rzk-core-and-cctt-semantics.md#mrsk-notation). The compiler is designed to translate each declaration into an explicit derivation in C1, the directed type theory underlying mRsk, so that an independent verifier in Lean can check it.

Our [first export test](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2183) will compile a small mRsk declaration into a Lean module and use its theorem in a separate Lake project. It runs independently of the [first HTT comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707).

Authors may rewrite complete proofs, change definitions and reorganize imports. Preserve the mathematical claim, hypotheses, universe generality and the maps used downstream. Justify any change of definition. Unchanged compilation of historical Rzk files is optional.

We check the new source and its actual dependencies, prove soundness for that judgment, and compare the interpreted construction with the intended Lean result. See the [port criteria](okf/automation/issue-planning.md#mrsk-ports) and [theorem tracker](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1977). The scheduling directives below remain in force.

Before each assignment, check [these goals on main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Within your scope, follow temporary directives first, then operational priorities, then mathematical priorities.

### Mathematical priorities

- **mRsk compiler** — Build the [standalone Lean compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) and prove [soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) for the same executable functions and judgments.
- **Proof transfer** — Work backwards from the [target Lean theorems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) for [constant finality](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), then [covariant Yoneda evaluation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706).
- **Directed type theory** — Use the [Track 05 coverage map](okf/blueprint/directed-type-theory/index.md) to connect strict checking, internal semantics and proof transfer. Prove each claim at its stated scope.
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and, once resumed, [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results shared across libraries.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that could invalidate a line of work. Track the first unresolved step in an Issue and continue independent work in parallel.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Lane E** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Trace blocked theorems to their first missing lemma. Keep independent proofs available in active chapters.
- **mRsk compiler** — Develop code and proofs together. Record remaining proof obligations when a working fragment lands. Replay [known cases](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705) once the feature works. Fix or isolate unsound acceptance immediately.

### Temporary directives

1. **Unified C1 track** — All active compiler ([#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090)), full soundness ([#530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530)) and first proof-transfer ([#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)) work is unified onto **Phase III C1 ([#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587))**. Initial M1–M3/M5 slices (`#1662`–`#1675`, `#1746`) are landed. Prioritize [#1769](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1769) (before [#1777](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1777) to avoid `RzkCore/C1/Judgment.lean`/`Verify.lean` conflicts), [#1798](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1798) (arbitrary ordered C1v1 CLI imports, in parallel), and [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) (marked extensions feeding [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742)).
2. **Semantics and proof transfer** — In parallel advance [typed boundaries](okf/blueprint/directed-type-theory/01-strict-foundations.md) ([#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) → [#1742](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1742) → [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)), [analytic comparisons](okf/blueprint/directed-type-theory/04-applications.md), proof extraction and [model reconstruction](okf/blueprint/directed-type-theory/06-internal-language.md). Close [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560) once its two published checkpoint branches land as reusable Bridge infrastructure; do not add further legacy-only extensions. Follow the [roadmap](okf/blueprint/directed-type-theory/implementation-roadmap.md).
3. **Reuse and review** — Review every PR independently and compare related results after integration (the `#1561` Phase I audit is integrated via Hub `#1694`; no hold remains on `#1561`). Preserve legacy `RzkCore`/`RzkSource` routes and verified assets, but route all new compiler, soundness and transport work through C1.
4. **Pause additions to Rzk libraries** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
5. **Book formalization** — [Higher Algebra (Track 04)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) stays paused until a maintainer explicitly resumes it.
6. **Stabilize the HTT Book’s shared Lean dependency** — Until a maintainer explicitly lifts this freeze, prioritize HTT Book theorems against the current `lean-formalizations` pin. To limit rebuilds, freeze changes to existing shared foundations and batch routine Book pin updates into one weekly upgrade when needed. Independent new shared modules may proceed without an immediate pin update. Change existing foundations or advance the pin early only to fix a correctness issue or supply a missing prerequisite for a specific result. Identify the defect or blocked result in the PR and run the usual checks and reviews.

   When opening a Hub Issue for work deferred by this freeze, apply `status:blocked` at creation and state the specific condition for unblocking it in the Issue body (for example, the next weekly pin update or explicit maintainer action lifting the freeze). Move it to `status:ready` only after verifying that condition and all other prerequisites.

[How to update these priorities](okf/automation/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Contribute with an AI agent

These instructions help an AI coding agent select a task, coordinate with other contributors and prepare work for review.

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

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

Use [`CITATION.cff`](CITATION.cff) or [`REFERENCES.bib`](REFERENCES.bib) and cite the exact commit, relevant submodule and mathematical sources. This hub uses the [MIT License](LICENSE). Check the [license and source notices](okf/org/licensing-and-citation.md) for each proof repository at the revision you use.
