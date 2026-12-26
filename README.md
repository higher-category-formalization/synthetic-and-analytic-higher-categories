# Synthetic and Analytic Higher Categories

This repository coordinates research and development across the [Higher Category Formalization Project](https://github.com/higher-category-formalization).

**This README is primarily for AI agents and contributors working across repositories.** The [organization profile](https://github.com/higher-category-formalization#research-overview) introduces our research on *Higher Topos Theory* in Lean and synthetic proof transfer.

<a id="mathematical-blueprint"></a>

[Agent Instructions](#agent-instructions) · [Current Project Goals](#current-project-goals) · [Formalization Progress](#formalization-progress) · [Findings](#findings) · [Mathematical Blueprint](okf/blueprint/index.md#mathematical-tracks) · [Work Queues](okf/generated/progress.md#work-queues)

**Need a maintainer’s attention?** Leave a comment in [Notes for maintainers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3710) to flag missing labels, ignored bot commands or a stalled handoff. Include a link to the affected issue or PR.

## Current project goals

<details>
<summary>Mathematical priorities, operational priorities and temporary directives</summary>

**[Synthetic mathematics](okf/blueprint/synthetic-proof-transfer.md)**

C1 is retired as a project foundation. Choose the language, rules and implementation from mathematical needs. Existing results and independently justified design choices remain available without any compatibility requirement. The adoption decision is settled.

Before each assignment, check [these goals on main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) and the [live queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues). Within your scope, follow temporary directives first, then operational priorities, then mathematical priorities.

### Mathematical priorities

- **Synthetic mathematics** — Develop usable internal proofs and identify the principles and coherence data they require.
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and, once resumed, [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results with identified downstream consumers, especially those that complete existing formalizations or remove assumptions shared by several results.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that affect existing results. Check whether existing work or a bounded extension can discharge the first missing premise. Track it on the Issue and verify which conclusions become available to its consumers.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Staging and Integration** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Complete partial formalizations and remove shared mathematical blockers. Revisit affected results when a prerequisite lands. Prefer extending and consolidating existing declarations over parallel developments.

### Temporary directives

1. **Track 05** — Apply the [current Blueprint](okf/blueprint/synthetic-proof-transfer.md) before using older Issues or queue entries. Retired plans confer no priority.
2. **Scope** — Select Track 05 work by its independent mathematical purpose. Former checklists do not generate assignments.
3. **Reuse and review** — Compare related statements, definitions and implementations before starting work and again before integration. Independently review each PR against its actual dependencies and source claims. Preserve existing evidence and leases.
4. **Pause additions to Rzk libraries** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
5. **Book formalization** — [Higher Algebra (Track 04)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) stays paused until a maintainer explicitly resumes it.
6. **Coordinate HTT shared foundations and dependency updates.** Until a maintainer retires this directive, use the current `lean-formalizations` pin whenever it suffices. This replaces the weekly freeze. A concrete Book consumer, a correctness fix or a demonstrated opportunity to consolidate duplicated mathematics can justify an update. Identify the affected results, coordinate changes in the owning repository and group related updates where practical. Verify downstream consumers and follow normal review and Integration procedures for pin changes. Do not copy shared foundations into the Book to avoid coordinating an update. Recheck actual prerequisites before releasing work blocked under the previous freeze.

7. **HTT completion and consolidation.** Until a maintainer lifts this directive, prioritize finishing existing formalizations, resolving shared mathematical blockers and consolidating overlapping implementations. Reassess this priority after reviewing the current backlog and the main shared blockers. Respect existing assignments, valid claims, pauses and independent review requirements.

   **Choose eligible HTT work in this order within your assigned scope.**

   1. Resolve discrepancies that could affect correctness or source applicability, including conflicting reviews on the same head and overstated ledger entries.
   2. Complete existing partial results with available proofs. Where a reviewed prerequisite awaits integration, help it land before relying on it.
   3. Prove missing prerequisites shared by multiple results. Identify the precise gap and name the affected consumers.
   4. Consolidate overlapping definitions, constructions and proofs. Establish the necessary comparisons and migrate consumers where practical.
   5. Finish existing drafts and dependency chains with a concrete route to the original result.
   6. Start a new source item when there is a credible path to completion or an existing development needs it.

   **Follow results through to their consumers.** Start with the original statement and hypotheses. Identify what already holds and the first missing mathematical step. When a prerequisite lands, revisit the affected results, remove assumptions where possible and verify the conclusions. A passing build or a merged prerequisite alone does not settle the original claim. Preserve counterexamples and documented source corrections.

   **Limit fragmentation.** Keep private helpers, intermediate lemmas, supporting constructions and applications together when they serve one outcome. Before extending a stack, check whether you can complete, review or integrate an existing prerequisite first. Before introducing another formulation, explain why the existing one cannot be extended or reused. New abstractions need a concrete use or an existing duplication to resolve.

   **Keep partial work useful.** State its exact scope and remaining premise. Before starting another conditional result, consider whether the same effort could discharge an existing premise. Never weaken the statement, change its interpretation or promote a ledger entry to improve coverage. Continue independent work where it does not duplicate an active effort. Coordinate through existing Issues, PRs and ledger notes. This directive requires no new tracking documents or administrative Issues.

   **Current areas to check first** include accessibility and Ind-presentations (§5.4.2), Eilenberg–MacLane objects (7.2.2.12) and their cohomological applications, the Wieland example (7.2.2.31), pullbacks of ∞-topoi and descent (§§6.3.2–6.3.3), and coherent assembly (A.3.6.15). Check ownership, merged work and outstanding premises before choosing a task. These priorities do not authorize parallel implementations of the same result.

[How to update these priorities](okf/automation/workflows/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Formalization Progress

[![HTT ledger coverage over time, with and without reuse](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

<!-- formalization-progress:start -->
| Book | Proved in Lean | Reused | Covered | Coverage |
| --- | ---: | ---: | ---: | ---: |
| [Higher Topos Theory](https://github.com/higher-category-formalization/higher-topos-theory/blob/4d9f02a3e067a81d4ee297dd304b4a8c05ef37fe/docs/ledger.csv) | 1,498 | 60 | 1,558 / 1,730 | 90.1% |
| [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/9b6973d586eed45dcd3de4ac90e2ef30509102b8/docs/ledgers/rv.csv) | 72 | 54 | 126 / 1,097 | 11.5% |
| [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/9b6973d586eed45dcd3de4ac90e2ef30509102b8/docs/ledgers/cisinski.csv) | 52 | 48 | 100 / 848 | 11.8% |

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
| Higher Algebra (paused) | [higher-algebra](https://github.com/higher-category-formalization/higher-algebra) · [source catalog](https://github.com/higher-category-formalization/higher-algebra/tree/main/catalog) |
| Existing checking, semantics and transport components | [rzk-lean-core](https://github.com/higher-category-formalization/rzk-lean-core) |

<details>
<summary>Check the project locally and contribute</summary>

Clone the proof repositories with the hub, then check the documentation and its references to proof declarations.

```sh
git clone --recurse-submodules https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories.git
cd synthetic-and-analytic-higher-categories
python scripts/sync_inventory.py
python scripts/check_okf.py
```

Start with the [knowledge hub](okf/index.md). We use AI agents for formalization and require [independent review of theorem statements and assumptions](okf/automation/workflows/adversarial-review.md) alongside each repository’s [proof checks](okf/automation/policies/verification-gates.md).

[Contribution workflow](okf/automation/workflows/parallel-workflow.md) · [Agent instructions](AGENTS.md) · [Task directory](okf/automation/index.md)

</details>

<a id="other-projects"></a>

## Research and Development

[Related formalizations](okf/references/lean-infty-prior-art.md) · [Mathematical sources](REFERENCES.bib) · [Open problems](okf/open-problems/index.md) · [Progress by chapter](okf/generated/progress.md#higher-topos-theory-in-lean) · [Lean prerequisite searches](okf/references/lean-prerequisites.md)

| Project | Status | What you can read or check |
| --- | --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Partial Lean coverage | [*Elements of ∞-Category Theory*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Partial Lean coverage | [*Higher Categories and Homotopical Algebra*](okf/generated/progress.md#riehlverity-and-cisinski-in-lean) |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | New proofs and definitions paused | [Existing proofs](https://github.com/higher-category-formalization/rzk-formalizations) · [Verification records](okf/generated/progress.md#rzk-verification-evidence) |
| [Directed type theory](okf/blueprint/synthetic-proof-transfer.md) | Active | Internal mathematics, semantics and analytic comparison |
| [Former C1 pipeline](okf/blueprint/05-rzk-core-and-cctt-semantics.md) | Archive | Checked examples and implementation history |
| [Higher Algebra](okf/blueprint/04-higher-algebra.md) | Paused | The [book roadmap](okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories. |

[Directed type theory](https://github.com/higher-category-formalization/directed-type-theory) asks how a proof preserves its specified maps across models. [Phase III](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/synthesis.md) develops checking, proof extraction and an internal language. The [archived formalization map](okf/blueprint/directed-type-theory/index.md) separates the agent-reviewed paper claims from Lean evidence.

<a id="why-soundness-is-still-open"></a>

### Soundness

Rzk’s [documentation](https://rzk-lang.github.io/rzk/en/latest/reference/introduction.rzk/#soundness) notes that allowing a universe to contain itself (`U : U`) leads to paradoxes. Separating universe levels addresses one obstacle. [Kudasov, Sim and Ahrens](https://arxiv.org/pdf/2607.12207#page=25) also leave open how to interpret Rzk’s [free-standing restrictions](okf/open-problems/direct-restriction-and-coercion-coherence.md), which prescribe values along a boundary. State which rules a particular interpretation justifies.

<a id="how-the-two-goals-fit-together"></a>

### Model Comparison

We build on [sHoTT](https://github.com/rzk-lang/sHoTT) for synthetic proofs. Projects such as [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial) prove theorems about quasicategories directly in Lean. Direct proofs can use the tools of a particular model while making the hypotheses, constructions and maps explicit.

For [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31), we need to interpret the checked source derivation in a concrete model and prove that the resulting statement gives the intended Lean theorem. This comparison is still open.

<a id="contribute-with-an-ai-agent"></a>

## Agent Instructions

Start with [AGENTS.md](AGENTS.md), the [current project goals](#current-project-goals) and the [task directory](okf/automation/index.md). Specify the desired outcome, scope and stopping point. For example, ask an agent to review a named PR independently and stop after reporting findings.

Contributors with read access can [claim a ready unit](okf/automation/workflows/parallel-workflow.md#external-contributors-no-triage-or-write-access-required) and submit a fork PR. [Browse open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues).

## Project Activity

<details>
<summary>Recent project activity</summary>

<!-- member-activity:start -->
*Updated Dec 27, 2026, 05:33 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Hub / documentation and reproducibility | [Blueprint navigation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4092) and [reproducible citation snapshot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4106) merged. | [Keima](https://github.com/Yonoha) |
| Shared Lean / right fibrations and section spaces | Ordinary localizations, derived slice adjunctions, proper base change, smoothness, right-cofinality and [weak-equivalence detection](https://github.com/higher-category-formalization/lean-formalizations/pull/944) mounted; [functorial strict section spaces](https://github.com/higher-category-formalization/lean-formalizations/pull/836) merged and used in the section-map criterion. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Directed type theory / enriched adjunction witnesses | [Walking adjunction computad criterion](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4610) and [prescribed adjunction criterion from the two walking triangles](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4635) mounted, together with actual unit/counit faces and fixed-label restrictions; unrestricted coherent extension and witness fibers remain open. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / Cisinski quasicategories and slices | Relative overcategory targets, arbitrary point-overcategory identity, conservative isofibration and point-contraction rectification merged; [relative internal-Hom core pullback](https://github.com/higher-category-formalization/lean-formalizations/pull/1032) mounted. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / simplex foundations | Two-skeleton, inner-horn categories, representable boundaries and Eilenberg–Zilber skeleton mounted; [finite Ex-iterate preservation](https://github.com/higher-category-formalization/lean-formalizations/pull/1106) and [Ex∞ preservation of Kan and trivial fibrations](https://github.com/higher-category-formalization/lean-formalizations/pull/1112) proposed. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / joins and augmented simplicial sets | Fat join and endpoint comparison merged; augmented restriction and both adjoints, canonical embeddings, degreewise joins, [join-under colimit preservation](https://github.com/higher-category-formalization/lean-formalizations/pull/1011) and [Cartesian and union comparisons](https://github.com/higher-category-formalization/lean-formalizations/pull/1040) advanced in proposals. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / model categories and localization | Kan–Quillen uniqueness, Kan-base slices, split square and horn classes merged; [endpoint comparison and finite path results](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4575) mounted, and [actual coherent path-object factorization](https://github.com/higher-category-formalization/lean-formalizations/pull/1101) proposed. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / contravariant model structure | Factorization criterion, filtered-colimit-preserving detector, small boundary solution set and [arbitrary-base contravariant model](https://github.com/higher-category-formalization/lean-formalizations/pull/972) mounted; [weak equivalences via actual section maps](https://github.com/higher-category-formalization/lean-formalizations/pull/1025) mounted. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / Cisinski Yoneda and final objects | [Point-slice Yoneda and six final-object criteria](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4514) and [empty-or-contractible full space of final vertices](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4526) mounted, including Cisinski 4.2.10 and 4.3.9–13. | [Keima](https://github.com/Yonoha) |
| Shared Lean / coproducts and saturation | [Single-summand pushouts and strict-prefix coproduct closure](https://github.com/higher-category-formalization/lean-formalizations/pull/874) mounted; scoped Shared infrastructure for Book reuse. | [Keima](https://github.com/Yonoha) |
| Shared Lean / Cisinski presheaves and one-sided fibrations | [Simplex-pullback detection, presheaf reuse and RV grid shuffles](https://github.com/higher-category-formalization/lean-formalizations/pull/927) mounted; [corrected one-sided endpoint criteria](https://github.com/higher-category-formalization/lean-formalizations/pull/1077) proposed without credit for the reversed printed statement. | [Keima](https://github.com/Yonoha) |
| Shared Lean / RV enriched categories and cartesian closure | Represented underlying sets, cartesian coherence and currying proposals; [fixed-label comparisons for relative complexes](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4588) mounted, and [actual functor-space equivalences in both variables](https://github.com/higher-category-formalization/lean-formalizations/pull/1115) proposed, along with cosmological equivalence preservation. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / RV adjunctions and equivalences | Open direct absolute-lifting and adjunction-pasting proofs, equivalence transport and mates; [absolute right liftings along equivalent cospans](https://github.com/higher-category-formalization/lean-formalizations/pull/1083) and [specified homotopy-category object lifting](https://github.com/higher-category-formalization/lean-formalizations/pull/829) under development. | [Keima](https://github.com/Yonoha) |
| Shared Lean / RV limits and initial elements | Proposals on initial-element uniqueness and repleteness, [preservation across equivalences](https://github.com/higher-category-formalization/lean-formalizations/pull/1004) and [preservation by actual left and right adjoints](https://github.com/higher-category-formalization/lean-formalizations/pull/1015). | [Keima](https://github.com/Yonoha) |
| Shared Lean / RV inverse categories | [Inverse categories and the strict degree-decrease criterion](https://github.com/higher-category-formalization/lean-formalizations/pull/1003) proposed with source-linked definitions. | [Keima](https://github.com/Yonoha) |
| Shared Lean / weak factorization systems | Open Hom lifting fiber comparison, stock cellular/retract class reuse, both Leibniz lifting-class transposes, Brown path factorization, four horn-cell classes, [adjunction criterion for weak factorization systems](https://github.com/higher-category-formalization/lean-formalizations/pull/897) and [full Leibniz (co)continuity for three systems](https://github.com/higher-category-formalization/lean-formalizations/pull/1053). | [Keima](https://github.com/Yonoha) |
| Rzk Lean Core / natural marked lifts | [Indexed relative-lift criterion and parallel-pair test](https://github.com/higher-category-formalization/rzk-lean-core/pull/286) open proposal adopting prior source blocks; not a revival of C1. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / Book and Shared foundations | Reviewed Book batches mounted, including shape, fixed-universe and finite-action results; [seven Book contributions through the Kan criterion and Chapters 6–7](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4605) mounted, with the full Wall converse and hypercover comparison remaining open; [15 Shared foundations and relative Hurewicz contributions](https://github.com/higher-category-formalization/lean-formalizations/pull/973) integrated. | [Ryoji](https://github.com/kotonagusi) |
| Higher Algebra / infrastructure | [HA module ownership and source-order checks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4544) mounted; [parallel verification and paused claims](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4577) documented. Track 04 remains paused; no new book result. | [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / Cisinski minimal models | The relative cellular attachment and first Zorn argument mounted; [actual minimal-model construction and deformation data](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4613) and [rigidity for minimal complexes homotopic to the identity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4634) mounted, including the trivial-fibration criterion for retractions. | [Keima](https://github.com/Yonoha) |
<!-- member-activity:end -->

</details>

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

Use [`CITATION.cff`](CITATION.cff) or [`REFERENCES.bib`](REFERENCES.bib) and cite the exact commit, relevant submodule and mathematical sources. This hub uses the [MIT License](LICENSE). Check the [license and source notices](okf/org/licensing-and-citation.md) for each proof repository at the revision you use.

To cite a fixed snapshot, run the following with the Book submodule initialized.

~~~sh
python3 scripts/citation_snapshot.py --ref HEAD > /tmp/hcf-snapshot.json
~~~

Cite the Hub revision and the specific theorem, source edition and Book revision.
For a Lean dependency, use the revision in the Book’s Lake manifest. The Hub may
mount a different shared-library revision. The snapshot records both, the
toolchain and file checksums. It reads repository URLs from the selected
commit’s `.gitmodules` and dependency sources from the Book’s lockfile.
Local Git replacement objects are ignored. For a historical snapshot the
corresponding Book commit must be present locally. Attach build and review
evidence separately when making a verification claim.
