---
type: reference
title: Work selection
description: Group related changes and resolve shared prerequisites before claiming.
status: active
tags: [automation, work]
updated: "2026-12-31"
---

# Work selection

[Launch prompt](../prompts/worker.txt)

A tracker describes a goal. One work Issue owns an independently acceptable outcome, its public declarations, source IDs, consumers and acceptance tests. Keep private helpers, import fixes and regressions together. Group reusable prerequisites by independently acceptable outcome. A second consumer or separate review can justify a separate unit. Do not create one Issue per file, lemma or CI attempt.

Keep one Issue open through verification and mounting. Record corrections, all PR heads and remaining conditions there. Closing one PR never completes a larger Issue automatically.

## Distributing source work

Use a stable source edition and identifiers. For provisional triage, seed each item from its printed kind, then read the passage before relying on the classification. Keep the kind, provisional classification, basis (kind or source), page and short rationale separate from truth, corrections, proof status and claims. In particular, a remark can contain an assertion and a definition can include an existence claim. Split mixed passages into their obligations when planning. A printed question need not still be open. Check the original text even for an unflagged item.

Divide inspection by disjoint sections. Start with milestone inputs, disputed sources, cycles and suspect citations. A contributor may revise a reading with a page and reason under the project's path and review rules. Keep prior evidence in version history and preserve source readings on regeneration. Reconcile changed editions explicitly. Neither a provisional label nor a complete catalog grants eligibility. Continue independent eligible work while other sections await inspection.

For a CSV catalog with unique `ref` and `kind` columns, the [standalone classifier and instructions](https://github.com/higher-category-formalization/higher-algebra/blob/9a0257cb54873a3ba825fbb73deadbce3a306ff8/docs/triage.md#reuse-in-other-projects) support separate output directories for other projects. Use a scratch directory for a preview. Leave generated catalogs and existing verdicts untouched.

For implementation, identify one owner of each shared interface, its public names, pinned providers and consumers. Reserve overlapping paths once and distribute unrelated statements, proofs and reviews under existing leases. Prefer a separate consuming module for extensions to stable definitions. Keep local helpers private when useful. Coordinate consolidation when duplication or a specific consumer warrants it. For an incorrect or inadequate foundation, fix the owning definition, identify affected consumers and plan their checks before a coordinated update. Keep the accepted dependency lock stable until a concrete need justifies a tested replacement. Protect the working baseline and its cache while verifying the candidate.

## Measuring integration time

Run `python scripts/integration_latency.py --repo OWNER/REPO --base main --limit 30` from the Hub with read access. It reports the median and nearest-rank p90 in hours from the first listed commit's author date, PR opening and latest ready-for-review event to merge. A PR opened for review without a draft transition uses its opening time. Use `--raw` to save the response and `--input FILE` to replay it. Compare like branches and batch sizes. Inspect the sample size and omitted observations.

The sample takes recently opened PRs that already merged. Check outstanding PRs separately. A long interval can include author work, review, CI or a queue. Offer review, integration assistance or consolidation when delays rise. Avoid global stops based on these timings. Hold only the affected work when prerequisites or resources are unavailable.

## Partial results

Apply these rules across projects. Preserve project-specific pauses, ownership, review requirements and verification gates. For a non-code deliverable, identify the downstream use and check the cited evidence against the original claim.

Keep helpers, tests and the application for one outcome in one editable draft, including across sessions and retries. Split only for another concrete consumer, a separately acceptable result with its own review or rollback needs, a distinct repository or owner, or to preserve an already reviewed revision. Record the reason, parent heads and acceptance boundary. A file, session or context limit alone never justifies a split. Keep frozen inputs unchanged.

For each partial result, link the original conclusion, first unmet premise, provider PR or declaration, consuming declaration or application and the contributor who will test it when the provider reaches the consumer's target base. The active consumer claimant follows through within their lease or records an agreed handoff. If nobody has accepted, mark the check unassigned and route it through the existing claim process. Never assign someone by inference. Once available, test under the original hypotheses at the mounted revision and record the SHA and discharged premise or first mismatch. Keep the original claim open until its acceptance conditions hold.

## Selecting and verifying work

1. Check the [eligibility rules](issue-planning.md#htt-book-eligibility) for Book work. Search the ledger, mounted inventory, active Issues, branches, open PRs and current batch by source ID, aliases and statement. Compare hypotheses and conclusion, even across different names.
2. Record stable provider IDs and required IDs. If two owners offer the same result, pause the overlap, link both and ask the maintainer to select a provider. Preserve existing claims. If X and Y both need P, choose one owner for P and record two edges. Do not implement P twice.
3. A mounted provider permits normal work. An unmerged provider permits explicit stacked exploration at a pinned head only when allowed by the project. For HTT and HA follow the [two-PR limit](staging.md#book-stack-handoff). Keep blocked units blocked. A cycle needs a joint outcome or a weaker interface. Recheck every consumer when a provider changes.
4. Follow [claim and lease rules](parallel-workflow.md#claim--lease-rules-via-gh-issue). One PR should have one review and rollback boundary. Combine adjacent rows with the same proof idea and tests, list each Issue and acceptance mapping. Split unrelated changes, ownership boundaries and independent API upgrades. Push fixes to the existing PR. Retire superseded heads explicitly.
5. Iterate on narrow targets. Run all [required checks](../policies/verification-gates.md) on the final head and obtain [independent review](adversarial-review.md). Attach the head, dependencies, tests and unresolved premises. Hand off to [Staging](staging.md).

For full texts and missing editions, agents with access may use the [private research vault guide](https://github.com/higher-category-formalization/research-vault/blob/main/AGENTS.md). Keep public citations usable without vault access.

Use the [candidate checks](staging.md#provider-checks) for a local preflight. The snapshot is manually assembled. It cannot establish mathematical equivalence, GitHub ownership or approval.

For HTT use [Book checks](../policies/verification-gates.md#book-builds) and the [shared build thread](builds.md#one-shared-book-thread). Keep edits, review and acceptance on the work unit. Link its PR and the latest applicable result. A failed check is an attempt on the same outcome.

For HA, [#29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) is active in Lean. Use the [HA gates](../policies/verification-gates.md#higher-algebra). Search the HA lock, existing Shared results, errata and open providers by type and source number. Check the source edition, hypotheses, implicit dependencies and consumers. A citation edge is a lead. An empty list of edges gives no readiness decision.

## Expository passages

Before assigning, claiming or resuming an HTT or HA example or remark, read the surrounding argument. What does the passage help the reader understand? Does a later proof actually use the result, or does the author mention it to illustrate a definition, give motivation or point to the literature? A precise mathematical statement can serve a purely expository purpose.

If a result serves only as an illustration, pause before undertaking its formalization. This matters especially when the author cites outside work. Check existing scope decisions and available formalizations. If the scope is unsettled, use the [Book scope handoff](#book-scope) to explain the passage’s purpose, the work a full proof would entail and which part, if any, the project needs. Ask for a human scope decision before starting that development. Preserve any partial results and leave the ledger unchanged pending a decision.

For example, a remark might illustrate a new definition by citing a deep classification theorem. If a later proof uses only one example, look for a direct construction of that example or an existing result that supplies it. Proving the entire classification requires separate justification. If the later proof really uses the classification, identify the application and follow the [prerequisite rules](#book-scope).

## Results that rest on a refuted statement

A refuted citation does not show that the citing result is false. It may use only a case that still holds. Before proof work on an item that depends on a `refuted` row or a known counterexample, directly or through another item, check whether the item itself survives. Do not claim its proof or set it aside as false until then.

1. **Find the use.** Read the source argument. State which case of the refuted statement it needs, with models, sizes and hypotheses. Compare that case with the counterexample and with any corrected theorem.
2. **Test the result.** Spend a bounded effort, about one session, without starting a new development. Look for a repair or another argument, and for a counterexample to the result. Check any strengthening in the accepted formal statement separately.
3. **Get a second reading.** Give an independent reviewer the statement and sources without the verdict. Ask for an attempt to refute it.
4. **Report on the Hub.** Post on the item's Issue and link it from the original erratum. Give one verdict: survives with the corrected input, survives by another argument, needs a changed statement, or undecided. Add the revisions, the argument, what is checked in Lean and what only on paper, the affected consumers, the options and a recommendation. File a new `source:erratum` if the item itself fails.
5. **Ask for a human decision.** A maintainer chooses whether to prove the item with the corrected input, change the statement, defer it or investigate further. Use the [handoff](#book-scope) and continue with independent work.

The report supports the decision. It gives no proof credit and changes no ledger status. A checked proof that never uses the refuted statement needs no further decision.

For example, HA 4.7.4.18 depends on HTT 4.2.4.4, which fails for some proper chunks of a model category. HA uses only the whole model category, where the corrected theorem applies. The [report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5696#issuecomment-8247298321) records the comparison, the remaining gaps and the choices for maintainers.

## Book scope

**When to ask.** Start with the exact source claim, its hypotheses and the result that will use it. Before adding a prerequisite, ask what the smallest missing step is and what else proving it would commit the project to.

- **Proceed within the claim** when an existing result, a local comparison or a bounded chain of lemmas closes that gap. A difficult proof, a useful generalization or a different dependency alone needs no scope decision.
- **Request a maintainer decision before expanding** if the next step would start an independent development. Signs include having to build a cited theorem's supporting theory from scratch, successive prerequisites opening new lines of work beyond the original goal, or an optional argument or generalization in a remark requiring its own body of theory. Check existing decisions first. If an optional branch can be omitted, continue the original proof.
- **Example.** For HTT Warning 7.2.2.31, applying an available Sullivan result to the required mapping space is ordinary work. Starting a development of the Sullivan conjecture to supply that input calls for a decision. This example makes no decision about the item.

HTT and HA items remain in scope by default. Leave unmarked items unmarked. Check the book’s `docs/scope-decisions.csv` and live Hub decisions before planning or claiming. Record only explicit maintainer exceptions in the owning book with edition, reference, clause, reason and a link to the decision. Reconcile reversals there before resuming. Keep pending requests on the Hub. Use `deferred` for postponed work, `external` for an explicit outside premise or `excluded` for an agreed omission. None grants proof credit. Keep conditional results and unaffected clauses separate.

**Handoff.** Reuse or open one Hub policy Issue with the consumer, gap, alternatives and recommendation. Link it from the affected unit, save the revision, checks and restart conditions, block only dependent work and release the lease. Do not wait or poll. Continuous workers immediately choose eligible independent work within scope. Single assignments end at handoff. After a decision, recheck prerequisites and use normal claims.

## Worker preflight

For HTT and HA, follow the source's main argument where practical. Use a known proof or generalization that recovers the original claim without ranking alternatives. Briefly note materially different arguments or dependencies on the Issue or PR. Check [when to ask](#book-scope) before developing new prerequisites.

Across projects, check for reuse before each nontrivial proof and each new prerequisite. Record the source statement, consumer and upstream main SHA. Search by type and alternate names on main, in pinned dependencies and in pending work. Test the closest declaration against the original hypotheses with the project’s pinned checker. Link the result or the first concrete mismatch. If the test cannot run, mark it unverified.

For HA, [search HTT for reusable declarations](https://github.com/higher-category-formalization/higher-algebra/blob/main/docs/dependencies.md#find-reusable-htt-results), including partial results from planned, paused, deferred or excluded work. Test the exact HA application at the locked HTT revision and record the remaining premise. Respect holds and coordinate newer results without changing the lock.

For HTT, especially Chapter 7, use the following search order. Check the pinned Book, Shared library and Mathlib (by statement/type as well as name), then the generated inventory, open and closed Issues/PRs and okf/references/lean-infty-prior-art.md. Prefer an existing public declaration via a normal import at the target lock. For a near match, compare models, universes, hypotheses, conclusion and the original maps; implement only the missing comparison or adapter if it is in scope. Record one line per nontrivial premise: consumer | declaration/module@commit (or first missing statement) | reuse / adapt / missing. Audit external ports under verification-gates.md, including licenses/attribution, exact statements, pinned build and axioms. An index entry, an unmerged PR, a stub, or a result in a different model is not a verified prerequisite. Do not add dependencies or move pins during worker preflight. Coordinate necessary changes under the current Hub goals. If the first missing lemma belongs to another unit, use the existing handoff/blocked workflow rather than duplicating the work.

For premises the source assumes, read partial proofs and ledger notes first. Use the relevant row of okf/references/lean-prerequisites.md for remaining gaps. Compare adaptation cost with a bounded local proof. If a separate theory is needed, record the smallest missing statement and its consumer in the same decision line and hand off that gap. Keep concrete proofs in their model and preserve the analytic maps and hypotheses for later mRsk comparison. Do not claim transport from Lean export or an unrelated model theorem.

For directed type theory identify the mathematical question and relevant premises before claiming. Apply okf/index.md#document-status and okf/blueprint/synthetic-proof-transfer.md. Ignore retired acceptance criteria even on ready units. Work on reusable Lean proofs and actual executable operations. Advance independent model and analytic results in parallel. Extend legacy code only for a consumer, defect or required check. Separate paper results, executable behavior, local proof, general theorem, concrete instance and application comparison. Escalate a disputed premise before relying on it. Follow okf/automation/workflows/issue-planning.md (Directed type theory revisions).

**Draft Statement First (Before Heavy Proof Search)**: Write the exact theorem signature(s) and helper definitions first, verify they compile with placeholder structure or isolated type-check, and compare the inputs and conclusion with the original source. Identify the first missing premise and its consumer before proof search. For a shared definition or a new rule, have an independent reviewer challenge the signature and the intended use before downstream proofs depend on it. The final report still covers the merged candidate.

Work in an isolated child branch. Use the [PR template](../../../.github/PULL_REQUEST_TEMPLATE.md) and link the Hub Issue. Stop at review handoff for a PR-only assignment. Resolve findings and repeat the applicable checks and independent reviews on changed heads. After three unsuccessful rounds in core, seek an independent dispute review under the [review protocol](adversarial-review.md).

When authorized, post significant progress, milestones, breakthroughs or urgent soundness findings once in English to https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1772. Include impact, verification status and evidence links. Skip routine updates and duplicates.
