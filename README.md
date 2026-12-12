# Synthetic and Analytic Higher Categories

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](okf/blueprint/04-higher-algebra.md).

**We also want to prove in Lean that a version of Rzk with a hierarchy of universes is sound.** Every theorem our [independent verifier](https://github.com/higher-category-formalization/rzk-lean-core) accepts should hold in a concrete mathematical model under its stated assumptions, including those inherited from imports.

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

*Updated Dec 12, 2026 at 20:34 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Higher Topos Theory in Lean | [Identified realization of products of standard simplices with the topological product](https://github.com/higher-category-formalization/higher-topos-theory/pull/123) and [proved unique lifts of locally compact probes for arbitrary simplicial products](https://github.com/higher-category-formalization/higher-topos-theory/pull/124). | [Keima](https://github.com/Yonoha) |
| Shared Lean foundations for HTT | [Transferred the strong finality criterion to the Book’s actual right mapping spaces](https://github.com/higher-category-formalization/higher-topos-theory/pull/115) and [proved Brown’s lemma for arbitrary simplicial diagrams](https://github.com/higher-category-formalization/lean-formalizations/pull/524). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Right mapping spaces and coherent realization | [Proved the identity-point straightening triangle for a slice](https://github.com/higher-category-formalization/lean-formalizations/pull/565) and [computed Homs in the strict pushout used for point straightening](https://github.com/higher-category-formalization/lean-formalizations/pull/568). | [Keima](https://github.com/Yonoha) |
| Enriched equivalences in Lean and Rzk | [Characterized enriched equivalences by full faithfulness and essential surjectivity](https://github.com/higher-category-formalization/lean-formalizations/pull/545) and [proved the corresponding criterion for Rezk maps](https://github.com/higher-category-formalization/rzk-formalizations/pull/116). | [Keima](https://github.com/Yonoha) |
| Slices, cones and cocones | [Identified the ordinary slice using diagrams on a literal join with a point](https://github.com/higher-category-formalization/higher-topos-theory/pull/111) and [constructed the nerve comparison for the strict topological slice](https://github.com/higher-category-formalization/higher-topos-theory/pull/110). | [Keima](https://github.com/Yonoha) |
| Cisinski’s quasicategory foundations | [Detected categorical equivalences on homotopy categories of functor spaces](https://github.com/higher-category-formalization/lean-formalizations/pull/479) and [proved localization at anodyne extensions via Kan replacement](https://github.com/higher-category-formalization/lean-formalizations/pull/473). | [Keima](https://github.com/Yonoha) |
| Joins of ∞-categories | [Compared coherent realization with joins and exhibited failure of strict commutation](https://github.com/higher-category-formalization/higher-topos-theory/pull/107) and [computed arrows at the two endpoint inclusions](https://github.com/higher-category-formalization/rzk-formalizations/pull/112). | [Keima](https://github.com/Yonoha) |
| Filtered colimits and presentability | [Ported the small simplicial-set presentability proof to both Mathlib pins via Yoneda density](https://github.com/higher-category-formalization/lean-formalizations/pull/557) and [proved fixed-shape diagonal cofinality](https://github.com/higher-category-formalization/rzk-formalizations/pull/107). | [Keima](https://github.com/Yonoha) |
| Stable categories and Higher Algebra | [Recovered the supplied pullback completion from the normalized loop square](https://github.com/higher-category-formalization/rzk-formalizations/pull/113) and [constructed the right fibration of zero-based mapping loops](https://github.com/higher-category-formalization/lean-formalizations/pull/385). | [Keima](https://github.com/Yonoha) |
| Rzk–Lean model comparison | [Lifted adjunctions along smothering 2-functors with a specified unit or counit](https://github.com/higher-category-formalization/lean-formalizations/pull/552) and [lifted adjoint equivalences and applied the result to slices](https://github.com/higher-category-formalization/lean-formalizations/pull/547). | [Keima](https://github.com/Yonoha) |
| Absolute liftings, adjunctions and limits | [Transported absolute liftings along compatible isomorphisms](https://github.com/higher-category-formalization/lean-formalizations/pull/567) and [proved that right adjoints preserve limits and left adjoints preserve colimits of specified families](https://github.com/higher-category-formalization/lean-formalizations/pull/566). | [Keima](https://github.com/Yonoha) |
| Rzk Core and semantics | [Checked dependent second projections at a common ascribed type](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1061) and [added instantiation of earlier ordinary definitions under modal locks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1063). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| sHoTT tooling | [Mounted the verified modal typechecking and formatting fixes](https://github.com/higher-category-formalization/rzk-shott/pull/1). | [Ryoji](https://github.com/kotonagusi) |
| Hub integration and automation | [Recorded a native postcomposition test for walking adjunctions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1035) and [expanded the dashboard’s work queues and verification evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/738). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |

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
