---
type: reference
title: Staging
description: Assemble related outcomes when their prerequisites and reviews are ready.
status: active
tags: [automation, staging]
updated: "2026-12-24"
---

# Staging

[Launch prompt](../prompts/staging.txt)

Use an existing lead Issue for one coherent outcome and its necessary providers. Record the coordinator, lease expiry, official base SHA and candidate revision there. The lease limits ownership only. It never determines batch size or release timing. Reuse an existing reservation. Contributors may propose a fork candidate. Maintainers record the canonical selection. Other repositories can hand off one reviewed head directly.

- Intake is read-only. Link each outcome, provider and reviewed head. Mark superseded versions and exclude drafts, failed gates, duplicates, stale approvals, unresolved dependencies and disputed scope. Do not execute submitted code during intake.
- For HTT compare overlapping heads against actual parents and the [split criteria](work.md#htt-partial-results). Ask authors to nominate a successor for redundant heads. Preserve attribution, tests, downstream branches and review history. Require fresh checks and independent review on a combined head. Route unassigned follow-ups through claims without changing leases or holding unrelated outcomes.
- Until freeze, update the same candidate. Check affected modules and consumers in an isolated environment. Coalesce successive changes before scheduling. Follow the current rules for coordinating shared dependencies. Preserve active freezes and pauses.
- Freeze one ordered manifest with exact heads, exclusions, conflict resolutions, base, candidate commit, tree, lock and verification links. Include ledger and public import checks. Record deferred work with a reason and next owner. Freeze as soon as each included outcome has reviewed heads, complete acceptance evidence and every prerequisite mounted or included in order. Keep unrelated outcomes independent. A missing provider blocks only its dependent chain.
- Route late additions to a subsequent candidate when ready. A maintainer may reopen for correctness or a blocking prerequisite with a recorded reason. Supersede the old manifest, invalidate affected evidence and review the new heads. Never silently append work.
- Submit the frozen candidate to [Integration](integration.md). Staging grants no merge rights, pin changes, release credentials or independent review credit.

For HA after explicit resumption, follow the [HA gates](../policies/verification-gates.md#higher-algebra). Compare the live assignments and reviewed heads before combining. Hold overlapping paths, declarations or item records and any consumers of a changed provider until reviewed. Keep independent outcomes eligible. Record which references are promised as complete separately from statements awaiting proof.

## Book stack handoff

Before restacking, check the [Book handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2737) and the current reservation. For each PR record the exact base, ordered parents, current head, independently reviewed SHA, report URL and both judgments. A pushed head needs a recheck. Hold descendants whose parents moved until their evidence matches. Keep deliberate exclusions distinct from failed checks.

Use the [Book candidate check](integration.md#book-candidate-check) on the proposed tree. Staging supplies the manifest. The Integration maintainer owns the single notice and updates it when inputs change. Freeze the reviewed input list first. Hand existing [build results](builds.md#from-request-to-result) to Integration for the combined candidate. Do not request a separate full run per parent.

## Optional HTT reports

Before freezing a Book candidate, reuse any report for the same pair of revisions. After intake, run these read-only checks only from a trusted Book checkout containing the tools. Use the mounted Book SHA as BASE and the exact candidate SHA as CANDIDATE. Both commits must be available locally. If a tool is absent, compare the relevant rows or headers manually. Never run a submitted script during intake.

| When | Command from the Book root | How to interpret the report |
|---|---|---|
| Checking a ledger handoff ([Book #1903](https://github.com/higher-category-formalization/higher-topos-theory/pull/1903)) | `python3 -m tools.ledger_handoffs --ref BASE --compare CANDIDATE` | Inspect planned rows with declarations and potentially stale notes. Optionally add `--live` for explicit PR references with authenticated GitHub CLI. A failed lookup leaves that PR unknown. Verify merge ancestry, the actual declaration and remaining premises before suggesting a correction. Only proved and reused rows count toward coverage. |
| Evaluating maintenance ([Book #1906](https://github.com/higher-category-formalization/higher-topos-theory/pull/1906)) | `python3 tools/maintenance.py --before BASE --ref CANDIDATE` | Inspect module lengths, repeated imports and possible direct importers. Comments can produce false positives. Confirm import flags and order with Lean’s `Parser.parseHeader`. Identify a concrete consumer or measurable benefit before proposing a split. |

Link actionable findings to the existing handoff with both SHAs and the affected owner. Neither report changes files, creates Issues, scores quality or gates a merge. Keep cleanup separate from the frozen candidate. Any later code change requires normal build, audit and review.

## Issue group record

Keep this record on the lead Issue in a maintainer-controlled comment. Do not add a release role label to a working Issue or change its claim. Revise the top entry and append a dated decision when the frozen inputs change.

```text
Lead Issue / outcome / owner / lease expiry
Base SHA / repository / superseded candidate
Included Issue → parent PRs → current head → reviewed SHA and report → provides → requires
Partial HTT result → provider → consuming declaration → agreed owner or unassigned → target revision or trigger → evidence or remaining premise
Deferred Issue → reason → owner → next check
Exclusions / resolution diffs / reviewers
Frozen inputs / candidate tree / toolchain / lock digest / platform
Final integration SHA after root generation / tree
Book build request and result permalinks / tested SHA / root / targets / audit / first failure / verdict
Child merge / Hub merge / mounted pin / artifact receipt
```

## Provider checks

Read the lead Issue and linked PRs directly. Use a unique Issue ID per outcome, a nonempty list of stable IDs it provides and the list it requires. Use nonempty IDs without surrounding whitespace, list mounted IDs separately, and allow an empty requirements list. Compare each full lowercase 40-digit hexadecimal head to its independently reviewed head. A missing or stale review blocks that entry. Reject duplicate Issue IDs, empty identifiers and repeated providers, including a result already mounted. Resolve aliases by comparing statements.

Start with the mounted IDs. Select only entries whose requirements are available, then add their provided IDs for ordering the remaining entries. If no entry is selectable, identify a missing provider or trace a dependency cycle, including self-dependencies. Record the blocked chain. An empty group schedules no work.

For example, with `foundation` mounted, P requires it and provides a lemma needed by both X and Y. Stage P once, then X and Y in either order. If X also claims P, reconcile ownership. Removing P blocks both consumers. Making P require Y creates a cycle. Changing X after review invalidates its approval. These checks guide ordering only. They never establish mathematical equivalence or authorize a merge.
