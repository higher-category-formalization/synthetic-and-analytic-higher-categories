---
type: workflow
title: Parallel Multi-Lane Workflow & GitHub Issues Protocol
description: End-to-end operating protocol for parallel LLM formalization across Rzk, Analytic Lean, RzkCore/Semantics, Blueprint research, and serial Hub integration.
status: active
tags:
  - automation
  - workflow
  - github-issues
  - worktrees
updated: "2026-12-10"
---

# Parallel Multi-Lane Workflow & GitHub Issues Protocol

## 1. Five-Lane Architecture (Zero Hub Contention)

Parallelization succeeds when every worker owns a disjoint file/branch scope and only **one serial role (Integrator)** updates hub submodule pointers and `okf/log.md`.

| Lane | Target Repository | Atomic Work Unit | Parallelism | Mechanical Gate |
|---|---|---|---|---|
| **Lane A** (`lane:rzk`) | `external/rzk-formalizations` or `external/rzk-shott` | 1 mathematical topic / new numbered `.rzk.md` file | Many parallel worktrees | `rzk typecheck` |
| **Lane B** (`lane:lean`) | `external/lean-formalizations` | 1 independent Lean module / theorem group | Many parallel worktrees | `lake build` + `#print axioms` + 0 `sorry` |
| **Lane C** (`lane:core`) | `external/rzk-lean-core` | 1 `RzkCore` rule/checker or 1 `Semantics` component | Parallel (`RzkCore` vs `Semantics`) | `lake build` + Mathlib-free `RzkCore` + 0 axioms |
| **Lane D** (`lane:blueprint`) | `synthetic-and-analytic-higher-categories` (`okf/` only) | Theorem decomposition, prior-art survey, open-problem breakdown, issue creation | Parallel on disjoint OKF files | `python scripts/check_okf.py` |
| **Lane E** (`lane:integrator`) | `synthetic-and-analytic-higher-categories` (`.gitmodules`, `external/*` pins, `okf/blueprint/*`, `okf/log.md`) | Sync merged child-repo PRs into hub pointers & OKF refs | **Strictly serial (1 active at a time)** | `python scripts/check_okf.py` |

### Hard Ownership Rule
- Workers in **Lanes A, B, and C MUST NEVER edit hub files** (`.gitmodules`, `okf/log.md`, or submodule pointers in the parent repo). They work strictly inside their assigned child repository branch/worktree and deliver a PR with structured handoff metadata.
- Only **Lane E (Integrator)** bumps `external/*` commits in the hub and updates `rzk_refs` / `lean_refs` / `okf/log.md`.

---

## 2. GitHub Issues Task Queue Protocol

All claimable tasks live as **GitHub Issues** in `higher-category-formalization/synthetic-and-analytic-higher-categories`.

### Required Labels

- **Lane**: `lane:rzk`, `lane:lean`, `lane:core`, `lane:blueprint`, `lane:integrator`
- **Status**: `status:ready`, `status:claimed`, `status:in-review`, `status:blocked`, `status:done`
- **Review**: `review:adversarial-pending`, `review:adversarial-passed`, `review:changes-requested`, `review:needs-human`
- **Priority / Track**: `track:00-foundations`, `track:01-basics`, `track:02-fibrations`, `track:03-htt`, `track:04-ha`, `track:05-bridge`

### Standard Issue Body (Atomic Work Unit Schema)

Every `status:ready` issue must specify:
- **Target Repo & Expected File(s)**: exact child repo and new/edited module path (to guarantee disjoint file ownership).
- **Blueprint Topic**: link to `okf/blueprint/XX-*.md`.
- **Mathematical Source / Counterpart**: exact Lurie HTT/HA/Kerodon reference and/or Rzk/Lean counterpart declaration (`path::decl`).
- **Expected Statement & Hypotheses**: precise mathematical statement and permitted assumptions.
- **Prerequisites**: issue numbers or existing declarations that must already be on `main`.
- **Definition of Done**: required mechanical gates + adversarial review pass.

### Claim & Lease Rules (via `gh issue`)

1. Pick an issue with `status:ready` (and NOT `status:claimed` or `status:blocked`) whose prerequisites are merged on `main`.
2. Immediately claim it before coding:
   - Swap label `status:ready` → `status:claimed`.
   - Post a claim comment specifying: agent/session identifier, target branch name (`agent/<lane>/<issue-num>-<slug>`), and **lease expiry** (default: 4 hours; renew with a brief progress comment if still running).
3. If an agent gets blocked or hits an open mathematical problem:
   - Do **not** silently weaken the statement or leave `sorry`.
   - Post a diagnostic summary, open/update an entry in `okf/open-problems/` (if genuine math/metatheory blocker), and swap label `status:claimed` → `status:blocked` (or `status:ready` if abandoned cleanly).
4. Expired leases with no open PR or recent heartbeat may be reclaimed by another agent after checking `gh pr list`.

---

## 3. Six-Step Worker Lifecycle (Lanes A / B / C)

1. **Read OKF First**: Traverse `okf/index.md` → target `okf/blueprint/XX-*.md` → relevant `okf/open-problems/*.md` → optionally `okf/references/lean-infty-prior-art.md`.
2. **Claim & Isolate**: Claim the GitHub Issue. Create an isolated branch and git worktree in the target child repository (`agent/<lane>/<issue-num>-<slug>`). Never commit directly to `main`.
3. **Draft Statement First (Before Heavy Proof Search)**: Write the exact theorem signature(s) and helper definitions first, verify they compile with placeholder structure or isolated type-check, and check every hypothesis against the issue spec and original mathematical source.
4. **Prove & Run Mechanical Gates**: Complete the proof with zero `sorry`, zero custom `axiom`, and zero warnings. Run every required gate in [Verification Gates](verification-gates.md).
5. **Open Structured PR & Trigger Adversarial Review**: Open a PR in the child repository using the hub handoff block (`.github/PULL_REQUEST_TEMPLATE.md` format), link the hub issue (`Refs higher-category-formalization/synthetic-and-analytic-higher-categories#<N>`), and transition the issue to `status:in-review` + `review:adversarial-pending`.
6. **Respond to Adversarial Review**:
   - Launch a **fresh, independent reviewer agent** following [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md).
   - If verdict is `CHANGES_REQUESTED`, fix the statement/definitions/proof and re-run mechanical gates + re-review (max 3 rounds before escalating to `review:needs-human`).
   - If verdict is `PASS`, label `review:adversarial-passed`; once merged to child `main`, notify/queue **Lane E (Integrator)**.

---

## 4. Integrator Lifecycle (Lane E — Serial)

1. Pull latest `main` in each updated child submodule under `external/`.
2. Update `rzk_refs` / `lean_refs`, correspondence tables (including Model & Hypotheses columns), and `status` in the affected `okf/blueprint/*.md` files.
3. Append a concise milestone entry to `okf/log.md`.
4. Run `python scripts/check_okf.py` and verify **0 errors**.
5. Commit and push to hub `main` (or PR to hub `main`), and close the completed hub GitHub Issues (`status:done`).
