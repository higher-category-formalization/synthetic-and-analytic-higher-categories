---
type: workflow
title: Planning the Main Blueprint and Cross-Lane Issues
description: How a planner selects a mathematical goal, identifies missing prerequisites, and issues work across mathematics, type theory, and proof checking.
tags:
  - automation
  - blueprint
  - book-proposals
updated: "2026-12-27"
---

# Planning the Main Blueprint and Cross-Lane Issues

## From a project goal to a Blueprint draft and lane Issues

Apply [the current Hub priorities](parallel-workflow.md#choosing-the-next-assignment) before drafting or reprioritizing Issues. For a staffing shortage, first surface eligible unclaimed work in the affected lane. For a review or integration backlog, link the existing PRs and identify missing reports or handoffs. For a shared engineering blocker, identify affected consumers, the owning repository and a reproducible acceptance check. Reuse existing Issues and preserve pauses and dependencies. A temporary priority changes scheduling without changing the mathematical target.

Start each planning run at [Tracks 00–05](../../blueprint/index.md). Identify a missing milestone or prerequisite for HTT/HA, the type theory, or the theorem prover. Each is an independent source of work. A book or paper can supply a mathematical reference, another use of the result, or a book-specific downstream goal.

| What the planner finds | What the planner drafts on the Hub | Who carries it forward |
|---|---|---|
| A project goal lacks a milestone with a checkable conclusion, or a cross-track dependency is unclear | A `kind:work-unit` / `lane:blueprint` Issue under the relevant track. Name the target OKF section and include a draft conclusion, source, model and hypotheses, immediate dependencies, consuming tracks and evidence that would establish completion. Identify the specific question if a field is unresolved. | D checks the sources and declarations and drafts the capstone or model/hypotheses change. Integration applies the Hub update. |
| An existing milestone already specifies the result | One Issue per missing, independently reviewable result in its owning repository. Link the milestone, prerequisites and the downstream proof step. Mark a unit ready when its direct prerequisites are available. | A owns synthetic Rzk proofs, B owns analytic Lean mathematics, C owns core judgments, checking and semantics. Independent branches can proceed together. |
| A child PR has merged | Its handoff identifies the existing milestone and the declaration that now satisfies a prerequisite. | Hub integrations the pin and inventory, updates the relevant Blueprint and log, and runs the Hub checks. Dot then re-evaluates the dependent Issues. |

For example, transporting covariant Yoneda into complete Segal spaces spans Tracks 00, 02 and 05. D compares the source and target evaluation maps and their hypotheses. The existing synthetic proof in A supplies the source. B supplies the CSS definitions (see #3) and the analytic evaluation map. C supplies verification and a sound interpretation of the fragment used by that proof (see #5 for part of the core rules). The transport theorem needs these results **and** an identification of the interpreted map with the analytic one. Check the actual declarations before issuing any of these tasks. A lane whose contribution is already available can be cited directly.

## Source corrections across projects

Use [#4978](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4978) for the initial audit. Use each project's source edition, statement identifiers, proof system and verification gates. Record the project, source revision, item and affected clauses, pinned implementation, original verdict, evidence for the error, proposed wording, declarations, affected consumers and review links. Distinguish informal evidence from checked proofs. Keep proof-only errors separate when the statement holds. Reuse existing errata and work units.

Compare hypotheses, conclusion and intended applications. Record the impact of the repair independently of its verification stage.

| Code | Decision rule |
|---|---|
| C0 | A transcription, notation or index fix preserves the intended mathematical content. |
| C1 | A local clarification preserves the intended cases and uses. |
| C2 | An extra hypothesis, narrower domain or weaker conclusion excludes meaningful cases. Identify them. |
| C3 | A replacement changes the construction or central claim substantially. Explain what survives for consumers. |
| C4 | Investigation found no established repair. Record the obstacle and revisit when a candidate appears. |

Leave impact unclassified until assessed. A one-line hypothesis can be C2 or C3. For example, requiring a map to be invertible excludes applications to general maps. Check whether the new hypothesis assumes the very conclusion a consumer needs.

Track resolution as `unassessed`, `identified`, `proposed`, `formalized`, `verified` or `disputed`. A candidate inferred from notes needs inspection. For `verified`, require the native checks and an independent review of correctness and source applicability at the recorded revisions. Reopen review when a relevant statement, proof or dependency changes. Link disagreements and missing premises to existing owners or a bounded follow-up. Never assign a refuted claim as ordinary proof work.

For the coverage preview, keep the same source inventory and denominator. Count each item once. Printed coverage includes results established as printed, including verified reuse. Mathematical coverage adds only verified repairs that preserve the intended purpose and cover every affected clause, with the remaining clauses established. Require explicit reviewer justification for C2 and C3. Exclude C4, unresolved and disputed repairs. Show assessed items separately, and show eligible repaired items over refuted items for correction progress. Report an empty denominator as unavailable. Preserve the original verdict even after a successful repair. Keep published counts unchanged until the reviewed preview is approved.

## HTT Book eligibility

Before editing a ledger note, consult the [optional Book reports](staging.md#optional-htt-reports) for existing partial work and stale references. A missing declaration name does not establish that nobody is working on the result. Coordinate with pending edits and retain the checks below.

Check each Book reference before filing or marking work ready, including every row in a batch. Workers repeat the check before claiming or resuming proof work. A `planned` row tracks coverage of the printed statement. It does not establish that the statement is true or that work is available.

1. Read the full row in `external/higher-topos-theory/docs/ledger.csv` at the latest Hub main pin. Compare the edition and printed hypotheses and conclusion with `notes` and `lean_declarations`. Check newer Book main changes separately.
2. Search open and closed Hub Issues by exact reference and theorem name. Follow errata, linked PRs and handoffs. Compare acceptance criteria and outstanding premises even when status labels are stale.
3. Record the Book revision, reference, prior Issues or search result, and precise remaining claim in the Issue body or handoff. Reuse current evidence on recheck. If evidence is unavailable or conflicting, defer that row for investigation and continue with independent candidates.

| Finding | Action |
| --- | --- |
| Status is `refuted` or a counterexample refutes a printed clause | Exclude it from ordinary proof work. Link the counterexample and correction. Never credit a corrected theorem as proof of the printed statement. |
| A correction or partial proof exists | Reuse it. Scope any distinct missing result explicitly, including changed hypotheses and the intended consumer. Skip completed work. |
| An existing unit covers the same obligation | Use that unit. For blocked work, verify the named prerequisites before proposing release. Preserve active claims and coordinate any handoff with the owner. |
| A distinct printed obligation remains with prerequisites met | Apply the usual readiness, ownership and review rules. |

For automated candidate lists, select only `planned` rows for further review. A `refuted` row counts once toward assessment of the printed statements, alongside `proved` and `reused`. It stays in the proof coverage denominator and adds nothing to its numerator. Never close an Issue based on this count. Check its acceptance criteria, including any requested corrections or unaffected clauses. Keep its counterexample, any corrected theorem and unaffected clauses distinct. Identify which evidence is formalized. A typo or a gap in the printed proof alone cannot justify `refuted`.

For example, HTT 4.1.2.3 already has a fold-map counterexample and a correction requiring a monomorphism (Hub #2567). HTT 2.4.7.6 has partial evidence (Hub #2193). Check its remaining prerequisites separately.

## Trace the mathematical premise before parallel work

Write down the source statement with its edition, binders, model and sizes. Derive the inputs of the planned theorem from those assumptions and check the conclusion in the opposite direction. Follow the [review protocol](adversarial-review.md#two-independent-judgments) for variants and unavailable comparisons. For a new language rule give a versioned specification, an intended interpretation and the stability or coherence obligations.

Inspect the actual dependency chain, including closed Issues and the [open-problem catalog](../../open-problems/index.md). Identify the first missing implication, its owning unit and the claim it blocks. While one lane builds a working fragment, route an independently decidable mathematical question now. Recheck it at handoff and whenever a dependent claim is selected. Keep independent narrower work available. Never move a required proof to optional engineering debt or treat informal advice as a discharge.

## What counts as reaching the goal?

| Goal | Evidence of completion | Work backwards through |
|---|---|---|
| HTT, HA and other adopted books or papers | The default scope is the entire work. Every definition and construction has a formal counterpart, and every stated result (including lemmas, propositions and corollaries) has a machine-checked proof with its original hypotheses and size bounds. For bilingual milestones, identify both formulations and prove the promised correspondence. | For Giraud, relate descent conditions to left-exact accessible localization of a presheaf category. For relative tensor products, construct the two-sided bar object and establish its universal property under the required colimit hypotheses. Finite limits and colimits already support early stability results independently of Giraud. |
| Soundness claim for a fragment | For the fragment used by a target proof, each derivable judgment has its intended interpretation in a constructed model. For a surface rule with implicit coercions, the interpretation is independent of the elaboration choices it permits. | Identify the actual rules, universe levels and semantic assumptions of the proof. Establish substitution stability, boundary computation and coercion coherence for that fragment. A proof using directed univalence adds modal and interval requirements. See the [research questions](../../open-problems/index.md). |

Record major outcomes, models and hypotheses in the [Blueprint](../../blueprint/index.md). Keep a proposal's book-specific milestones on its Issue. Shared results live in their foundational library; book repositories import that library. A result in another model supplies a candidate comparison theorem until its hypotheses and interpretation have been matched.

Track coverage by edition and section in the book or paper project, linked from the proposal. Count an existing checked declaration when it matches the source. Keep unexamined sections and gaps visible, including results that no later theorem uses. A milestone sets the order of work. Only an explicit scope decision narrows the whole-work default; record its source range and rationale. Deferred work stays open for coverage purposes.

## Existing proposals as consumers of results

These are planning examples from the five proposal bodies. Re-read the live proposal, decisions and linked work on each run. Each row describes possible demand; acceptance and current implementation status are checked separately.

| Proposal and target | Shared prerequisites to look up | Additional work particular to the proposal |
|---|---|---|
| [#6 Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/6), HA-1 through HA-4 | Finite limits/colimits and adjunctions for stability. Cocartesian fibrations for operads. Geometric realizations for relative tensor products. Presentability for the universal property of spectra. | Verify the specific stabilization or operadic universal property. Treat algebras, modules, monadicity and higher commutative algebra as distinct milestones. |
| [#7 Condensed Mathematics](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/7), CM-1 through CM-3 | Audit the pinned Mathlib declarations for profinite/light profinite sites and condensed sets, abelian groups and modules. Space-valued sheaves enter for condensed anima. Derived algebra and tensor products enter later. | Identify the chosen site, size convention and an actual missing statement. For example, solidification needs a specified reflective subcategory; gaseous modules require the chosen analytic ring. Liquid is an explicitly deferred option. |
| [#8 Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8), RV-1 through RV-4 | Simplicial enrichment, isofibrations, cotensors and weighted limits for an ∞-cosmos; comma constructions for adjunctions and Yoneda. | Build the homotopy 2-category, then the relevant model instances and cosmological comparison. [#3](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3) supplies CSS definitions to the CSS branch. The abstract work has separate prerequisites. |
| [#9 Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9), CIS-1 through CIS-4 | Inner anodyne maps, joins/slices, cofinality, fibrations, Kan extensions and localization in quasicategories. | Route the common Theorem A statement through [#2](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2). Identify the precise extra result before issuing work on Cisinski's proof route or calculus of fractions. |
| [#10 Martini–Wolf / Weinberger](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10), MW-1 through MW-4 | Synthetic Yoneda, cartesian and two-sided fibrations, pointwise Kan extensions, universes and presentability. | Internal Yoneda requires a specified ambient ∞-topos and the appropriate change-of-base behavior. MW-4 requires an interpretation in that setting. A single external CSS model supplies a different conclusion. |

## Decision procedure for planners

Any participant working as a planner can use this procedure, including scheduled Dot runs. Check the current priorities again at handoff before selecting the next assignment.

1. **Select a consumer.** Start with an active Blueprint milestone, an explicitly requested target, or a milestone of an accepted proposal. Record its link, theorem or rule, model and intended use. Review other proposals for consumers of the same result. A starter prompt and an open proposal are evidence of interest; use a recorded decision or an explicit instruction as evidence of adoption. A shared dependency can already be justified by an active Blueprint milestone.
2. **Choose a proof route.** Work backwards from the intended conclusion. For each immediate prerequisite write “the proof uses X to establish Y” with a source section, theorem or declaration. Distinguish required premises, alternative proofs and optional applications. Split model-specific statements when they need different hypotheses. If the chain is circular, expose the missing independent basis or compare routes as a Lane D task.
3. **Resolve each prerequisite against evidence.** Search the generated inventory, read the declaration and its hypotheses at the pinned revision, then check the target repository's main, open PRs, and open **and closed** Hub Issues. Check Mathlib or external prior art where relevant, including version and license for code reuse. A stub, a structure field asking for the result, or a similarly named theorem in another model does not discharge the premise.
4. **Decide what to publish.** For a proved prerequisite, record its declaration and continue. For an existing Issue or PR, reuse its link. If the same obstacle repeatedly blocks reuse, link or open a Hub work unit for the smallest ready fix in the owning lane. Name the affected consumers and a check that demonstrates reuse. Record a scoped downstream result with known unmet prerequisites as `status:blocked` and list its direct dependencies. Keep unresolved questions on the milestone and descend to the first checkable premise. For an unresolved source, model or equivalence question, issue a bounded Lane D investigation if it has a concrete deliverable. Put an open mathematical question in the open-problem catalog through the existing workflow. For Lane C issues, link [agent review §4](adversarial-review.md) even for trusted-kernel and model decisions. Keep other governance decisions under the existing protocol.
5. **Issue the executable work.** Use one independently reviewable outcome per work unit. Check live Issues and PRs again immediately before creation. Before marking a unit ready, confirm that its prerequisite declarations are available on the target base. Use the [standard Issue body](../../../.github/ISSUE_TEMPLATE/work-unit.md) and its existing labels. Add the consumer milestone(s), direct prerequisite declarations/Issues, the proof step unlocked, and a witness or failure case where meaningful. Choose a child repo for proofs and Lane D for a scoped research deliverable. Leave unadopted book-specific work on its proposal.
6. **Choose among eligible results.** Honor an explicit project priority first. Otherwise prioritize a shared fix over another workaround for the same recurring obstacle. Prefer results that unblock several active milestones, then those that complete an end-to-end theorem, model or checker example. Break remaining ties by the earliest active consumer Issue, then source order. Count speculative applications separately. A run may yield only existing links, a focused mathematical question, or no new Issue. Re-evaluate affected consumers after a merge, a proposal decision or a changed hypothesis.

For a new book or paper, state its endpoint, source, staged prerequisites, target medium, evidence of reuse and starter prompt on a `kind:book-proposal` Issue. A single paper may supply a proof route for an existing goal; attach its citation there when the intended outcome is already tracked. Preserve [the established repository boundaries](../../org/repository-topology.md) and [review gates](adversarial-review.md).

## Maintaining the queue

Review active trackers and latest handoffs in scope. Respect explicit pauses even when a released unit is labeled `status:ready`. Former Track 05 checklists are reference material.

- For each unfinished milestone in scope, identify the next checkable statement and its consumers. Follow linked Issues and PRs across historical label variants. Reuse one unit for a shared prerequisite.
- When an active milestone has no matching work, issue the first independent result whose prerequisites are available. If blocked, record the missing premise and follow it upstream. Avoid splitting work to meet a queue quota.
- Reconcile parent checklists with actual merged declarations at the Hub pins. Report stale entries with evidence. Keep source corrections, informal Astra advice and formal proofs distinct. Issue counts measure activity only.

After integration, revisit direct dependents before opening another Issue. Check the target branch, actual statements, tests and remaining blockers. Promote a blocked unit to ready only when its prerequisites hold and its work is active. Preserve claims and reviews. If a result needs several PRs, keep one integration theorem and link the smaller proof obligations.

### mRsk ports

Apply the [current Track 05 Blueprint](../../blueprint/synthetic-proof-transfer.md). Older mRsk ports illustrate possible choices. Keep the following checks for any port.

1. **Fix the mathematical target.** Cite the edition or older theorem when available. Record hypotheses, variance, binder modes, universe range, choices and the specified maps. A new proof may use different lemmas or definitions. Show how it implies the target, including comparisons of constructions where needed. Extra assumptions, smaller universes and missing coherence limit the claim until discharged.
2. **Choose the simplest supported expression.** Prefer [familiar Rzk notation](../../blueprint/05-rzk-core-and-cctt-semantics.md#mrsk-notation) where useful. Allow explicit levels, changed imports, new proof terms and complete rewrites. Do not require old syntax, the old proof graph or a verified old-to-new translator. For example, a Markdown heading can replace a titled code fence. Check that the active declaration is actually read. Schedule compatibility work only for an identified consumer.
3. **Check the new declaration.** Record revision, spans, actual ordered dependencies, assumptions and executable result. Check elaboration against the stated specification. Prove soundness for the same judgment. A kernel fixture leaves surface correspondence open.
4. **Check the application.** Distinguish mathematical fidelity, executable coverage, model validity and the downstream Lean comparison. For Yoneda, identify evaluation at the marked identity even if the inverse proof changes. Keep CSS and quasicategory conclusions separate. Track library-wide coverage independently under [#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714).

### Track 05 implementation and proof

Use [Track 05](../../blueprint/synthetic-proof-transfer.md) to identify the question, expected mathematical result and assumptions. A construction, proof or counterexample may complete the assignment. Do not infer a second task from an omitted implementation or an unfilled historical checkbox.

For a specific executable claim, test the relevant input and a nearby failure. Prove the claimed behavior of the actual definition. For a transfer, compare the stated maps in the specified model. Apply only the checks relevant to the claim. Preserve the pause on #1993.

### Directed type theory revisions

Check [document status](../../index.md#document-status) first. Apply the following revision checks when relying on a paper or an existing implementation. Keep existing leases. Require a current mathematical or operational reason before extending older work.

For a revision of an archived result, distinguish the original statement, assumptions, proof status and current consumer. Apply the following steps only to affected source claims.


1. Identify the source revision and exact claim. Reuse matching declarations and work units. Include an archived row identifier only when comparing that row.
2. Start from an existing Lean definition and a named application. Check the exact hypotheses, binders, conclusion and consumer before coding. Prefer reusable proofs in B and C. A broader paper comparison is downstream of these proofs. Extend a superseded example or adapter only for an active consumer, a concrete defect or required verification. Preserve the runnable compiler and its soundness obligations.
3. If an ambiguity in a changed claim affects a live proof, a shared definition or a trusted rule, isolate that question immediately. Require independent review and Integration before relying on the disputed premise. Unrelated proofs can proceed. Retain the [#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561) hold on opening Phase I §§4–8 Lean units until its independent pass and integration. Use [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563) when a consumer needs the shared interface.
4. On each relevant integration Integration checks the triggers for foundations and substitution ([#1595](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1595)–[#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597)), categorical applications ([#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598)–[#1601](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601)) and extraction and models ([#1602](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1602)–[#1603](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1603)). Restore `status:ready` for unclaimed comparisons with sufficient mounted evidence. Lane D compares related mature rows in one shared report per group. Link a separate verdict to each covered Issue. Later rows can extend the report. Identify the model, sizes, quantifiers, strict or coherent laws, comparison maps, actual uses and first missing implication. File the repair if needed. Review the exact report independently and integrate the findings. No comparison substitutes for PR review.
5. When a specification changes, trace its consumers transitively. Recheck strict computation against conversion and normalization, checking against soundness, and interpretation against applications, extraction and model localization. A changed transfer signature need not invalidate an independent split construction. Track the exact dependency and reason. Uncheck affected coverage and mark revalidation required. Preserve prior pins, proofs, closed historical work and current leases. Reuse an open unit or create a bounded migration for a changed statement.
6. After independent review, Integration checks the mounted declaration and updates the affected evidence and direct consumers. Never auto-close a policy tracker.

## Worked routing decisions

- **CIS-2 asks for right cofinality.** Compare the slice orientation and colimit statement with #2. If they agree, #2 serves both consumers. A missing localization theorem would have a different statement and its own dependency chain.
- **MW-2 asks for internal Yoneda.** Read the existing covariant Yoneda declaration and identify the ambient base, reindexing and hypotheses of the internal theorem in the paper. If their correspondence is unknown, Lane D can deliver the two signatures and the exact missing comparison. That comparison can then justify a proof Issue.
- **A synthetic proof uses boundary conversion.** Trace the proof to the required core rule in [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5). A certificate-checker Issue can depend on that rule once available. A concrete interpretation of the rule is a separate semantic obligation. An end-to-end transport milestone depends on both.


[Request intake prompt](../prompts/intake.txt)

[Literature discovery prompt](../prompts/literature.txt)
