# Synthetic and Analytic Higher Categories

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](okf/blueprint/04-higher-algebra.md).

**We also want to prove in Lean that a version of Rzk with a hierarchy of universes is sound.** Every theorem our [independent verifier](https://github.com/higher-category-formalization/rzk-lean-core) accepts should hold in a concrete mathematical model under its stated assumptions, including those inherited from imports. We aim to build a [standalone Rzk compiler in Lean 4](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) and prove that every source declaration it accepts has a valid derivation.

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

Before each assignment, check [these goals on main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Within your scope, follow temporary directives first, then operational priorities, then mathematical priorities.

### Mathematical priorities

- **New Rzk compiler** — Build the [standalone Lean compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) and prove [soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) for the same executable functions and judgments.
- **Proof transfer** — Work backwards from the [target Lean theorems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) for [constant finality](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), then [covariant Yoneda evaluation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706).
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and, once resumed, [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results shared across libraries.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that could invalidate a line of work. Track the first unresolved step in an Issue and continue independent work in parallel.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Lane E** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Trace blocked theorems to their first missing lemma. Keep independent proofs available in active chapters.
- **New Rzk compiler** — Develop code and proofs together. Record remaining proof obligations when a working fragment lands. Replay [known cases](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705) once the feature works. Fix or isolate unsound acceptance immediately.

### Temporary directives

1. **Direct-section Reedy model soundness (Route A)** — With `Focus: auto`, alongside active [#1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) compiler work, advance Lane C’s concrete Reedy model and direct compatible-section soundness path ([#1530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530), [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)): [#1558](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1558) (unit & vertical identity displays), [#1566](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1566) (strictly stable based `J` via generic triple, after `#1558`), [#1559](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1559) (guarded horizontal shape products), and [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560) (direct-section soundness skeleton). Keep `#1090` (`RzkSource`) decoupled. Continue until all four units are merged on `rzk-lean-core` `main` and mounted on Hub `main`.
2. **Audit `directed-type-theory` §§4–8 before formalization** — In parallel, Lane D should complete [#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561) (independent mathematical audit of `S_i`, `R_C`, and `Export` Step 11) and [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563) (Lane B vs Lane C repository boundary mapping). Do not open Lean implementation units for `directed-type-theory` §§4–8 (`S_i`, flat mode `F_K`, `R_C`, or `Export`) until `#1561` passes independent review and is integrated on Hub `main`.
3. **Pause new Rzk library work** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
4. **Book formalization** — [Higher Algebra (Track 04)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) stays paused until a maintainer explicitly resumes it.

[How to update these priorities](okf/automation/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Contribute with an AI agent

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

[Browse open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues) · [Role instructions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/prompts.md) · [Review protocol](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/adversarial-review.md)

## One theorem, two proofs

Every set has exactly one map to a one-point set. These maps commute with every arrow in a diagram, so every diagram of sets has a unique map to the constant one-point diagram.

In higher categories, an object is *final* if the space of maps to it from each object is contractible. This generalizes uniqueness. We have two independent proofs that **the constant functor at a final object is final**.

- [The synthetic proof in Rzk](https://github.com/higher-category-formalization/rzk-formalizations/blob/d171b847b3e968dcc04bd3b42903b78b03f4ca1d/src/categories/01-final-objects.rzk.md#L8) uses function extensionality and contractibility at each object of the diagram.
- [The analytic proof in Lean 4](https://github.com/higher-category-formalization/lean-formalizations/blob/34ea5784bbd6d211c042c241c427693824027715/LeanFormalizations/Quasicategories/FinalObjects.lean#L347-L422) fills boundaries of simplices in a concrete model of higher categories.

The [source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) distinguishes theorems proved under the cited hypotheses from conditional results and comparisons still to check. For example, the [Kan extension proofs](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/FORMALIZATIONS.md) start with a family of chosen limits or colimits. Constructing the adjunction from flat pointwise inputs remains open in this library.

## Why soundness is still open

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. Our [full soundness project](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) aims to justify every rule of the revised language, from the source declaration to its interpretation.

## How the two goals fit together

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. To reuse the Rzk proof above, we also need to show that its definition of “final” gives the intended condition in the model.

Our [first tests of proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) are final objects and the [Yoneda lemma in complete Segal spaces](okf/blueprint/05-rzk-core-and-cctt-semantics.md#covariant-yoneda-evaluation-in-complete-segal-spaces). Both transfers are still open.

## Explore the project

[Directed type theory](https://github.com/higher-category-formalization/directed-type-theory) is a public research draft on how proofs transfer between synthetic and analytic models. Start with the [paper](https://github.com/higher-category-formalization/directed-type-theory/blob/d36f28c4e744366afa0c44ad5587cbf463645d75/okf/research/00-program/integrated.md) or its [proof dependencies](https://github.com/higher-category-formalization/directed-type-theory/blob/d36f28c4e744366afa0c44ad5587cbf463645d75/okf/research/00-program/integration-map.md). Independent mathematical review and formal verification remain open.

This repository [pairs statements and assumptions](okf/blueprint/index.md) across the two approaches. The [proof repositories](okf/org/repository-topology.md) are mounted under `external/`.

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [Progress by chapter](okf/generated/progress.md#higher-topos-theory-in-lean)

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->

*Updated Dec 15, 2026 at 05:25 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Right mapping spaces and straightening | [Proved that two maps in the marked straightening triangle are geometric weak equivalences](https://github.com/higher-category-formalization/higher-topos-theory/pull/175). | [Keima](https://github.com/Yonoha) |
| Rzk–Lean model comparison | [Mounted relative Reedy fibrancy for dependent products](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1444) and [proved gluing for ordinary branches with compatible covers and given cellwise assignments](https://github.com/higher-category-formalization/rzk-lean-core/pull/188). | [Keima](https://github.com/Yonoha) |
| Limits and comma objects in ∞-cosmoi | [Proved that the comparison for an absolute right lift is a fibered equivalence](https://github.com/higher-category-formalization/lean-formalizations/pull/676) and [characterized full faithfulness by the interval-to-comma comparison](https://github.com/higher-category-formalization/lean-formalizations/pull/679). | [Keima](https://github.com/Yonoha) |
| Rzk Core and semantics | [Mounted checking of the fourth method argument under a local `ind-path` type](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1526) and [checked the written return identity in Core](https://github.com/higher-category-formalization/rzk-lean-core/pull/170). | [Keima](https://github.com/Yonoha) |
| Hub integration and automation | [Separated local proof correctness from applicability to the cited source statements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1409) and refreshed the formalization dashboard. | [Ryoji](https://github.com/kotonagusi) |
| Source and model audits | [Identified the ordered section comparison required for the constant-finality transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1544); the interpreted transfer remains open. | [Keima](https://github.com/Yonoha) |
| Finite-chain coherent Homs in HTT | [Proved the finite-chain comparison for coherent Homs of poset nerves](https://github.com/higher-category-formalization/higher-topos-theory/pull/180). The Hub now includes the result; the unrestricted HTT example remains planned. | [Ryoji](https://github.com/kotonagusi) |
| Directed type theory | Added and reorganized the Phase II research draft on internal topos semantics, cosmos transfer, and proof extraction ([research tracker](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530#issuecomment-7711815296)). | [Ryoji](https://github.com/kotonagusi) |

<!-- member-activity:end -->

</details>

<details>
<summary>Progress on selected milestones</summary>

<!-- formalization-progress:start -->
**Organization roadmap** `█████▉░░░░░░░░░░░░░░` **29.6%** (8 / 27) of selected Blueprint milestones. [Conditional and unverified claims](okf/blueprint/index.md#source-applicability) are excluded.

[Project milestones, book roadmaps, and Lean HTT chapter coverage](okf/generated/progress.md) · [Work queues and research](okf/generated/progress.md#work-queues) · [Rzk evidence and example](okf/generated/progress.md#rzk-verification-evidence)
<!-- formalization-progress:end -->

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

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

Use [`CITATION.cff`](CITATION.cff) or [`REFERENCES.bib`](REFERENCES.bib) and cite the exact commit, relevant submodule and mathematical sources. This hub uses the [MIT License](LICENSE). Check the [license and source notices](okf/org/licensing-and-citation.md) for each proof repository at the revision you use.
