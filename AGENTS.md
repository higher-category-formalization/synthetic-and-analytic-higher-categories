# Hub agent entry

1. Open [OKF](okf/index.md) and choose **one task** in the [task directory](okf/automation/index.md). Read the current goals on [remote main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) before selection, on handoff and during prolonged blocks. Check live ownership and pauses. Explicit user scope controls what you take on.
2. Apply the relevant [scope safeguards](okf/automation/policies/scope.md) and child AGENTS.md. Keep proofs in their owning repositories. Never put Lean or Rzk sources in OKF. Preserve Mathlib-free boundaries, source fidelity, leases and independent reviews. No sorry or custom axioms.
3. Before coding, identify the outcome and providers, then claim an eligible Hub work unit. Use an isolated child worktree. Contributors without write access use forks. Hand reviewed work to Staging. Only authorized Integration maintainers merge and advance Hub pins or the log.
4. For Hub changes run `python scripts/sync_inventory.py` and `python scripts/check_okf.py` with all pinned children mounted. Inspect generated changes. For child work follow its applicable [gates](okf/automation/policies/verification-gates.md).

Never treat a historical snapshot, draft, cached build or open PR as proof of current acceptance.

The [quality audit proposal](okf/automation/workflows/quality-assurance.md) is for discussion only. It assigns no work and adds no merge requirements.
