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
- Until freeze, update the same candidate. Check affected modules and consumers in an isolated environment. Coalesce successive changes before scheduling. Follow the separate shared dependency freeze in the current goals. Preserve freezes and pause rules.
- Freeze one ordered manifest with exact heads, exclusions, conflict resolutions, base, candidate commit, tree, lock and verification links. Include ledger and public import checks. Record deferred work with a reason and next owner. Freeze as soon as each included outcome has reviewed heads, complete acceptance evidence and every prerequisite mounted or included in order. Keep unrelated outcomes independent. A missing provider blocks only its dependent chain.
- Route late additions to a subsequent candidate when ready. A maintainer may reopen for correctness or a blocking prerequisite with a recorded reason. Supersede the old manifest, invalidate affected evidence and review the new heads. Never silently append work.
- Submit the frozen candidate to [Integration](integration.md). Staging grants no merge rights, pin changes, release credentials or independent review credit.

## Issue group record

Keep this record on the lead Issue in a maintainer-controlled comment. Do not add a release role label to a working Issue or change its claim. Revise the top entry and append a dated decision when the frozen inputs change.

```text
Lead Issue / outcome / owner / lease expiry
Base SHA / repository / superseded candidate
Included Issue → PR head → review → provides → requires
Deferred Issue → reason → owner → next check
Exclusions / resolution diffs / reviewers
Frozen commit / tree / toolchain / lock digest / platform
Verification targets / job links / incident links / final verdict
Child merge / Hub merge / mounted pin / artifact receipt
```


## Provider checks

Read the lead Issue and linked PRs directly. Use a unique Issue ID per outcome, a nonempty list of stable IDs it provides and the list it requires. Use nonempty IDs without surrounding whitespace, list mounted IDs separately, and allow an empty requirements list. Compare each full lowercase 40-digit hexadecimal head to its independently reviewed head. A missing or stale review blocks that entry. Reject duplicate Issue IDs, empty identifiers and repeated providers, including a result already mounted. Resolve aliases by comparing statements.

Start with the mounted IDs. Select only entries whose requirements are available, then add their provided IDs for ordering the remaining entries. If no entry is selectable, identify a missing provider or trace a dependency cycle, including self-dependencies. Record the blocked chain. An empty group schedules no work.

For example, with `foundation` mounted, P requires it and provides a lemma needed by both X and Y. Stage P once, then X and Y in either order. If X also claims P, reconcile ownership. Removing P blocks both consumers. Making P require Y creates a cycle. Changing X after review invalidates its approval. These checks guide ordering only. They never establish mathematical equivalence or authorize a merge.
