# Hub agent entry

1. Open [OKF](okf/index.md) and choose **one task** in the [task directory](okf/automation/index.md). Read the current goals on [remote main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) before selection, on handoff and during prolonged blocks. Check live ownership and pauses. Explicit user scope controls what you take on.
2. Apply the relevant [scope safeguards](okf/automation/policies/scope.md) and child AGENTS.md. Keep proofs in their owning repositories. Never put Lean or Rzk sources in OKF. Preserve Mathlib-free boundaries, source fidelity, leases and independent reviews. No sorry or custom axioms.
3. Before coding, identify the outcome and providers, then claim an eligible Hub work unit. Use an isolated child worktree. Contributors without write access use forks. Hand reviewed work to Staging. Only authorized Integration maintainers merge and advance Hub pins or the log.
4. For Hub changes run `python scripts/sync_inventory.py` and `python scripts/check_okf.py` with all pinned children mounted. Inspect generated changes. For child work follow its applicable [gates](okf/automation/policies/verification-gates.md).

**Search before proving.** Before each nontrivial formal proof and again before building any new prerequisite, follow the [worker preflight](okf/automation/workflows/work.md#worker-preflight). Record the exact goal and upstream main SHA. Search main, pinned dependencies and open PRs by type and alternate names. Test the closest declaration on the actual goal with the pinned checker. Use a small Lean file for Lean work. Link the evidence and report reuse, a possible PR overlap or the first concrete gap.

**HTT and HA.** Before building a new theory for a prerequisite, alternative proof or generalization, [check whether the work needs a scope decision](okf/automation/workflows/work.md#book-scope). If it does, request one, hand off and release the lease. Continuous workers immediately choose independent work.

**Long proofs in HTT and HA.** Check the [human review queue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+in%3Acomments+%22ProofCheckpointPending%22) and work Issue before resuming. [Pause an unfinished item after two hours of active proof work](okf/automation/workflows/work.md#human-checkpoint-for-long-proofs) across sessions and ask a human to check the direction.

**Partial results.** Keep one editable draft per outcome. [Split only](okf/automation/workflows/work.md#partial-results) for a separate consumer, independent review or rollback need, distinct ownership or repository, or to protect a reviewed revision. On the existing Issue name who will apply the prerequisite to which declaration or application when it lands and record the result.

**Distribute work by outcome.** [Classify and coordinate](okf/automation/workflows/work.md#distributing-source-work) against the pinned edition. Protect widely used definitions. Start [independent statement review](okf/automation/workflows/adversarial-review.md#early-reading-and-repeat-review) on a fixed draft while checks run. Only the verified revision can receive final approval.

Never treat a historical snapshot, draft, cached build or open PR as proof of current acceptance.
