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
- **Book formalization** — Advance [Higher Topos Theory in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) and [Higher Algebra in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29). Favor results with identified downstream consumers, especially those that complete existing formalizations or remove assumptions shared by several results.

### Operational priorities

- **Mathematical assumptions** — Prioritize proving or refuting assumptions that affect existing results. Check whether existing work or a bounded extension can discharge the first missing premise. Track it on the Issue and verify which conclusions become available to its consumers.
- **All lanes** — Check PRs, handoffs and expired claims. Prioritize independent reviews blocking merges and fix recurring build, CI or API failures.
- **Staging and Integration** — Integrate reviewed merges and Blueprint handoffs. Close verified work already included in the Hub.
- **Book formalization** — Complete partial formalizations and remove shared mathematical blockers. Revisit affected results when a prerequisite lands. Prefer extending and consolidating existing declarations over parallel developments.

### Temporary directives

1. **Track 05** — Apply the [current Blueprint](okf/blueprint/synthetic-proof-transfer.md) before using older Issues or queue entries. Retired plans confer no priority.
2. **Scope** — Select Track 05 work by its independent mathematical purpose. Former checklists do not generate assignments.
3. **Reuse and review** — Compare related statements, definitions and implementations before starting work and again before integration. Independently review each PR against its actual dependencies and source claims. Preserve existing evidence and leases.
   - **Proof search across projects** — Run the [worker preflight](okf/automation/workflows/work.md#worker-preflight) before each nontrivial proof and repeat it before adding a prerequisite. Record the exact goal and upstream main SHA. Search main, pinned dependencies and open PRs by type and alternate names. Use the project’s pinned checker to test the closest declaration on the actual goal. For Lean, use a small Lean file. Link the result, flag overlapping PRs for coordination and show the first concrete mismatch before starting new work.
   - **Follow results through to their consumers.** Start with the original statement and hypotheses. Identify what already holds and the first missing mathematical step. For each partial result, record the consuming declaration or application, prerequisite and agreed follow-up owner on the existing Issue. When the prerequisite reaches the target base, that owner checks the original goal and records the revision and premise removed or first mismatch. Route unassigned checks through the claim process. A passing build or a merged prerequisite alone does not settle the original claim. Preserve counterexamples and documented source corrections.
   - **Limit fragmentation.** Keep helpers and applications for one outcome in one editable draft across sessions. [Explain any split](okf/automation/workflows/work.md#partial-results) on the existing Issue. Separate PRs need another concrete consumer, an independent review or rollback boundary, different ownership or repositories, or a reviewed revision to protect. Check existing prerequisites before extending a stack. Justify new formulations by a concrete use or duplication that existing work cannot address.
4. **Pause additions to Rzk libraries** — Until a maintainer explicitly resumes it, do not plan, claim, write or merge new definitions or proofs in `rzk-formalizations` or `rzk-shott` ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)). Read-only statement audits and minimal compiler examples in `rzk-lean-core` remain in scope.
5. **Higher Algebra in Lean** — [Track 04 has resumed](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-8136716961). Check each unit’s current role, prerequisites and ownership before claiming it. Follow the [HA verification procedure](okf/automation/policies/verification-gates.md#higher-algebra).
6. **Coordinate HTT shared foundations and dependency updates.** Until a maintainer retires this directive, use the current `lean-formalizations` pin whenever it suffices. This replaces the weekly freeze. A concrete Book consumer, a correctness fix or a demonstrated opportunity to consolidate duplicated mathematics can justify an update. Identify the affected results, coordinate changes in the owning repository and group related updates where practical. Verify downstream consumers and follow normal review and Integration procedures for pin changes. Do not copy shared foundations into the Book to avoid coordinating an update. Recheck actual prerequisites before releasing work blocked under the previous freeze.

7. **HTT completion and consolidation.** Until a maintainer lifts this directive, prioritize finishing existing formalizations, resolving shared mathematical blockers and consolidating overlapping implementations. Reassess this priority after reviewing the current backlog and the main shared blockers. Respect existing assignments, valid claims, pauses and independent review requirements.

   **Choose eligible HTT work in this order within your assigned scope.**

   1. Resolve discrepancies that could affect correctness or source applicability, including conflicting reviews on the same head and overstated ledger entries.
   2. Complete existing partial results with available proofs. Where a reviewed prerequisite awaits integration, help it land before relying on it.
   3. Prove missing prerequisites shared by multiple results. Identify the precise gap and name the affected consumers.
   4. Consolidate overlapping definitions, constructions and proofs. Establish the necessary comparisons and migrate consumers where practical.
   5. Finish existing drafts and dependency chains with a concrete route to the original result.
   6. Start a new source item when there is a credible path to completion or an existing development needs it.

   **Keep partial work useful.** State its exact scope and remaining premise. Before starting another conditional result, consider whether the same effort could discharge an existing premise. Never weaken the statement, change its interpretation or promote a ledger entry to improve coverage. Continue independent work where it does not duplicate an active effort. Coordinate through existing Issues, PRs and ledger notes. This directive requires no new tracking documents or administrative Issues.

   **Current focus — HTT §6.3.5.** When choosing HTT formalization work, first look for remaining results in §6.3.5 and the prerequisites they need, including those in other sections. Check existing Issues, open PRs, merged declarations and ownership. Help complete, review and integrate existing work before starting a new implementation.

   Outside §6.3.5, prioritize correctness fixes, existing commitments, consolidation and scope review. Start substantial new work only when an existing result needs it or there is a clear path to completion.

   If no eligible §6.3.5 work is available, follow the other priorities above. This focus ends once every remaining §6.3.5 item has been integrated or explicitly resolved through the [Book scope process](okf/automation/workflows/work.md#book-scope).

[How to update these priorities](okf/automation/workflows/parallel-workflow.md#choosing-the-next-assignment)

</details>

## Formalization Progress

[![HTT proof coverage rises from below and refutations extend down from above](okf/generated/htt.svg)](okf/generated/progress.md#higher-topos-theory-in-lean)

<!-- formalization-progress:start -->
| Book | Proved in Lean | Reused | Covered | Coverage |
| --- | ---: | ---: | ---: | ---: |
| [Higher Topos Theory](https://github.com/higher-category-formalization/higher-topos-theory/blob/a686e3f8ad8f7aa765189f849f4fa2eba5ef3b1a/docs/ledger.csv) | 1,537 | 60 | 1,597 / 1,730 | 92.3% |
| [Riehl–Verity](https://github.com/higher-category-formalization/lean-formalizations/blob/aa293daf10e3c78de33e52ef00bb732fdbc34631/docs/ledgers/rv.csv) | 195 | 56 | 251 / 1,097 | 22.9% |
| [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/aa293daf10e3c78de33e52ef00bb732fdbc34631/docs/ledgers/cisinski.csv) | 93 | 48 | 141 / 848 | 16.6% |

**HTT source statements assessed** — 1,660 / 1,730 (96.0%) · 63 refuted · 70 unresolved. Refutations count toward assessment only, never proof coverage.

[HTT by chapter](okf/generated/progress.md#higher-topos-theory-in-lean) · [Riehl–Verity and Cisinski](okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

<details>
<summary>Priorities and work queues</summary>

- [Active priorities](okf/generated/progress.md#active-priorities) track machine-checked Lean results, conditional comparisons and paper-level drafts separately.
- Higher Algebra in Lean ([#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29)) is active. [New Rzk library work remains paused](okf/generated/progress.md#paused-tracks) ([#30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30)).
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
| Higher Algebra (Lean) | [higher-algebra](https://github.com/higher-category-formalization/higher-algebra) · [source catalog](https://github.com/higher-category-formalization/higher-algebra/tree/main/catalog) |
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
| [Higher Algebra](okf/blueprint/04-higher-algebra.md) | Active in Lean | The [book roadmap](okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories. |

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

*Updated Dec 29, 2026, 18:27 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Higher Algebra / Book formalization | Reviewed and mounted stable-category, complex and operad batches, including [HA 2.1.4.1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5523). 157 of 2,866 verified; [finite pointed sets with chosen subsets](https://github.com/higher-category-formalization/higher-algebra/pull/238) reviewed at statement level, not mounted. | [Ryoji](https://github.com/kotonagusi), [Keima](https://github.com/Yonoha), [ochachacha](https://github.com/ochachacha) |
| Higher Algebra / excision and stabilization | [Corrected statement of 1.4.2.15](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5501) and [pointed finite spaces, spectrum objects, and excision libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5539) verified and mounted, with no numbered proof credit. | [ochachacha](https://github.com/ochachacha) |
| Higher Algebra / scope and HTT reuse | [HA scope supplement](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5532) mounted: 44 editorial clauses excluded, 44 illustrations remain in scope at lower priority, and [existing HTT providers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5468) documented. No proof credit. | [Ryoji](https://github.com/kotonagusi), [ochachacha](https://github.com/ochachacha) |
| Higher Topos Theory / Book integration | [Reviewed Book contributions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5275) across relative homotopy, topoi, gerbes, Quillen comparisons and tensor products mounted; [HTT29b candidate](https://github.com/higher-category-formalization/higher-topos-theory/pull/2636) frozen for combined verification, not yet mounted. | [Ryoji](https://github.com/kotonagusi) |
| Higher Topos Theory / shape and local systems | [Coherent shape and local-systems adjunction (7.1.6.15)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5348) merged and mounted; the separate warning 7.1.6.16 remains planned. | [ochachacha](https://github.com/ochachacha) |
| Higher Topos Theory / Cartesian lift finality | [Strict overcategory fibre comparison (2.4.1.9)](https://github.com/higher-category-formalization/higher-topos-theory/pull/219) with non-Kan interval controls; scoped review reported, full build and integration pending. | [ochachacha](https://github.com/ochachacha) |
| Higher Topos Theory / endpoint-relative homotopy and chains | [Reuse pinned path reparametrizations](https://github.com/higher-category-formalization/higher-topos-theory/pull/2632), finite-chain images, and [twisted-chain finset pivots](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5540), preserving original comparisons with moving regressions. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / finite-product and cube comparisons | [Singleton-product comparison reuse](https://github.com/higher-category-formalization/higher-topos-theory/pull/2634) and [retained-product cube surjectivity](https://github.com/higher-category-formalization/higher-topos-theory/pull/2646) refactored with interior and boundary regressions; integration pending. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / horn and Reedy lifting | [Parametrized horn gluing](https://github.com/higher-category-formalization/higher-topos-theory/pull/2649), stock Kan horn dimension and nerve uniqueness, split-epi outer horn criteria, and [Reedy strict-closure reuse](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5514) preserve actual maps and moving controls. No new numbered credit. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / attachment homotopies | [Stock convex combination and homotopy composition](https://github.com/higher-category-formalization/higher-topos-theory/pull/2657) preserve actual slide and seam formulas, with moving regressions and scoped checks. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / ordinal straightening and marked colimits | [Finite ordered simplicial diagrams](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5505) reuse ordinal hom charts and order equivalences; initial-object cone and [dependent-family equivalences](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5491) preserve ordinal collapse and marked cofan relabel lifts. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / simplicial and categorical foundations | [Fundamental-component quotient equivalence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5490), interval endomorphisms, bar pullbacks, enriched tensor unit, nerve extensionality, strict arrow fibers and [collage adjunction via Yoneda and whiskering](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5542). Proof-quality work only. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / topology and descent | [Filtered-colimit criterion for tower products](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5496), subset descent, closed partial maps, topological monoid translations, subtype continuity and [singleton-basis orbit continuity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5537), with moving examples. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / model and quotient constructions | [Weak factorization lifting for model-category axioms](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5511) and [kernel-pair effective epi for ordinary equivalence-relation quotients](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5506), preserving the existing public statements and original maps. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / order and local algebra | Normalized real coarsening and finite order representatives, [binary order-pattern continuity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5531) and [Nisnevich residue-field retraction tests](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5515); preserve actual maps and moving values. No conclusion about the excluded external theorem. | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory / ledger and scope reconciliation | [Two stale scope notes](https://github.com/higher-category-formalization/higher-topos-theory/pull/2638) corrected; [44 approved clause-level scope decisions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5480) mounted with the proof statuses unchanged. | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / HTT provider compatibility | [InverseLimitMatching dual-lock warning fix](https://github.com/higher-category-formalization/lean-formalizations/pull/1322) independently reviewed and [mounted with HA #144](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5326). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / topology and simplicial homology | [Shared topology gluing and two-sphere results](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5276) mounted, including open-cover simple connectivity and simplicial homology gluing. | [Ryoji](https://github.com/kotonagusi) |
| Shared Lean / derived-category foundations | [Reviewed unbounded K-injective resolution provider](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5122) integrated and mounted. | [Ryoji](https://github.com/kotonagusi) |
| Book scope and source correction inventory | [Clarified expository purpose and scope boundaries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5474); [source correction inventory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4996) and HTT proof-deviation checks recorded without implying new mathematical acceptance. | [Ryoji](https://github.com/kotonagusi) |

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
