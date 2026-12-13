# Synthetic and Analytic Higher Categories

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](okf/blueprint/04-higher-algebra.md).

**We also want to prove in Lean that a version of Rzk with a hierarchy of universes is sound.** Every theorem our [independent verifier](https://github.com/higher-category-formalization/rzk-lean-core) accepts should hold in a concrete mathematical model under its stated assumptions, including those inherited from imports. We aim to build a [standalone Rzk compiler in Lean 4](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) and prove that every source declaration it accepts has a valid derivation.

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

Maintainers can redirect ongoing work by editing this section on the Hub’s `main` branch. Before taking another assignment, check [the latest priorities](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Active temporary directives take precedence, followed by operational and then mathematical priorities.

### Mathematical priorities

- Start with [constant finality](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707), then [covariant Yoneda evaluation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706). Work backwards from the theorem in Lean to the source declarations, checked judgments and model operations it needs. Track both [transfers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31).
- Build the [standalone Rzk compiler in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) alongside the [soundness proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530). Use the same executable functions and judgments in both. Report what runs, what is proved and which assumptions remain.
- Advance [Higher Topos Theory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) and, once Track 04 resumes, [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Prefer shared foundations that unlock results in several libraries.

### Operational priorities

- Keep a runnable example and a mathematical proof moving in parallel. For each missing step, name the source input or theorem it unlocks. A working fragment can land before its full proof if the remaining obligations are explicit.
- Keep historical counterexamples in the [shared inventory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705). Exercise them once the relevant feature accepts a real example. Fix or isolate known unsound acceptance in working code immediately.
- When Lane E is free, integrate reviewed child merges and completed Blueprint handoffs that unlock other work. Check earlier merges already included in the Hub and close verified work units.
- If missing independent reviews are holding up merges, cover those reviews before starting more implementation.
- Check recent handoffs, PRs and leases before assigning people. Follow up on expired claims and restore coverage where work has stalled.
- Fix recurring build, CI, verification and shared API problems that block multiple repositories.
- Keep independent work available for active projects. Trace blocked results back to the first missing prerequisite.

### Temporary directives

1. **Run the first real declaration.** Lane C should take the annotated identity from [file input](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1091) through [kernel checking](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1092), an [installed CLI](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1093) and [ordered imports](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1094). Continue until the CLI checks [a dependency of constant finality](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1373) directly from files. Lane D can settle levels ([#1101](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1101)) and grammar ([#1102](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1102)) in parallel. Use explicit annotations in the meantime. Prove [source correspondence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1374) against the running checker.
2. **Advance the first transfer in parallel.** Prioritize [dependent product sections](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1371) and [the section of the checked finality proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1372) in separate modules. Follow their remaining mathematical premises through [the concrete model](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) until the checked proof yields [constant finality in complete Segal spaces](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707). Keep FunExt and the source trust boundary visible.
3. **Keep Track 04 paused.** The [existing pause](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) on Higher Algebra development remains in effect until a maintainer explicitly resumes it.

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

- [The synthetic proof in Rzk](https://github.com/higher-category-formalization/rzk-formalizations/blob/d171b847b3e968dcc04bd3b42903b78b03f4ca1d/src/categories/01-final-objects.rzk.md#L8) uses contractibility at each object of the diagram.
- [The analytic proof in Lean 4](https://github.com/higher-category-formalization/lean-formalizations/blob/34ea5784bbd6d211c042c241c427693824027715/LeanFormalizations/Quasicategories/FinalObjects.lean#L347-L422) fills boundaries of simplices in a concrete model of higher categories.

## Why soundness is still open

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. Our [full soundness project](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) aims to justify every rule of the revised language, from the source declaration to its interpretation.

## How the two goals fit together

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. To reuse the Rzk proof above, we also need to show that its definition of “final” gives the intended condition in the model.

Our [first tests of proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) are final objects and the [Yoneda lemma in complete Segal spaces](okf/blueprint/05-rzk-core-and-cctt-semantics.md#covariant-yoneda-evaluation-in-complete-segal-spaces). Both transfers are still open.

## Explore the project

This repository [pairs statements and assumptions](okf/blueprint/index.md) across the two approaches. The [proof repositories](okf/org/repository-topology.md) are mounted under `external/`.

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [Progress by chapter](okf/generated/progress.md#higher-topos-theory-in-lean)

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->

*Updated Dec 14, 2026 at 04:34 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Higher Topos Theory in Lean | [Proved the realization unit is a weak equivalence and that singular detects weak equivalences](https://github.com/higher-category-formalization/higher-topos-theory/pull/150), and [identified the full-subcategory nerve pullback by its vertices](https://github.com/higher-category-formalization/higher-topos-theory/pull/149). | [Keima](https://github.com/Yonoha) |
| Right mapping spaces and coherent realization | [Identified point-base straightening with actual Q-realization](https://github.com/higher-category-formalization/higher-topos-theory/pull/162) and [integrated composition preservation for the enriched Hom word evaluator](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1307). | [Keima](https://github.com/Yonoha) |
| Enriched equivalences in Rzk | [Characterized equivalences of Rezk types by hom maps and isomorphism fibers](https://github.com/higher-category-formalization/rzk-formalizations/pull/116). | [Keima](https://github.com/Yonoha) |
| Joins and inner-anodyne maps | [Mounted the inner-anodyne theorem for relative cone maps](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1117). | [Keima](https://github.com/Yonoha) |
| Colimits in Rzk | [Obtained a final binary diagonal from chosen coproducts](https://github.com/higher-category-formalization/rzk-formalizations/pull/121) and [derived finality for positive finite diagonals](https://github.com/higher-category-formalization/rzk-formalizations/pull/120). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Rzk–Lean model comparison | [Mounted cartesian base change for actual typed restrictions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1345) and [mounted finite ordinal Reedy classifiers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1262). | [Keima](https://github.com/Yonoha) |
| Absolute liftings, adjunctions and limits | [Proved pullback invariance under equivalences of cospans in an ∞-cosmos](https://github.com/higher-category-formalization/lean-formalizations/pull/642) and [constructed constant internal diagrams by restriction from the terminal index](https://github.com/higher-category-formalization/lean-formalizations/pull/608). | [Keima](https://github.com/Yonoha) |
| Rzk Core and semantics | [Replayed guarded comparisons at the checked ordinary prefix](https://github.com/higher-category-formalization/rzk-lean-core/pull/119) and [checked a guarded function at two locally equal cube points](https://github.com/higher-category-formalization/rzk-lean-core/pull/105). | [Keima](https://github.com/Yonoha) |
| Hub integration and automation | [Refreshed the work queues after diagonal-colimit integration and the Lane C split](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1137). | [Ryoji](https://github.com/kotonagusi) |

<!-- member-activity:end -->

</details>

<details>
<summary>Progress on selected milestones</summary>

<!-- formalization-progress:start -->
**Organization roadmap** `██████████▎░░░░░░░░░` **51.9%** (14 / 27) of selected Blueprint milestones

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
