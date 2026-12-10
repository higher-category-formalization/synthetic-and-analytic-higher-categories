---
type: reference
title: Copy-Paste LLM Prompts (Orchestrator, Workers, Reviewer, Integrator)
description: Canonical English prompt templates for launching autonomous Orchestrator, lane worker, adversarial reviewer, and serial Integrator agents across higher-category-formalization.
status: active
tags:
  - automation
  - prompts
  - orchestrator
  - adversarial-review
updated: "2026-12-10"
---

# Copy-Paste LLM Prompts

Canonical prompt templates for multi-agent formalization across `higher-category-formalization`. All prompts assume the agent has access to this hub repository (`synthetic-and-analytic-higher-categories`) with submodules mounted under `external/`.

See also: [Parallel Multi-Lane Workflow](parallel-workflow.md) · [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md) · [Mechanical Verification Gates](verification-gates.md).

---

## 1. Orchestrator (Top-Level Parallel Coordinator)

Use this prompt to run a top-level Orchestrator session that manages GitHub Issues, fans out parallel workers across independent lanes, dispatches independent adversarial reviewers, and integrates merged work serially into the hub.

```text
Read AGENTS.md, okf/index.md, okf/automation/index.md (including parallel-workflow.md, adversarial-review.md, and verification-gates.md), okf/blueprint/index.md, and okf/open-problems/index.md, then act as the Orchestrator for higher-category-formalization. First inspect the remote status of all Organization repositories and open GitHub Issues on higher-category-formalization/synthetic-and-analytic-higher-categories; if more `kind:work-unit` + `status:ready` atomic work units are needed, decompose non-overlapping tasks from the Bilingual Blueprint and open labeled Issues (`kind:work-unit`, `lane:*`, `status:ready`, `track:*`). Fan out parallel worker subagents across independent lanes (`lane:lean`, `lane:core`, `lane:rzk`, `lane:blueprint`), each working in an isolated branch/worktree of its target child repo with zero `sorry` and zero custom `axiom` declarations (never allow production workers to push ad-hoc hub branches or modify hub submodule pointers / `okf/log.md`). For every PR opened, dispatch a fresh independent Adversarial Statement-Fidelity Reviewer subagent following `okf/automation/adversarial-review.md`; loop `CHANGES_REQUESTED` back to the worker (up to 3 rounds), file non-blocking follow-ups as `kind:debt`, and escalate to humans (`review:needs-human`) only for 3-round deadlocks, trusted-kernel/open-problem soundness forks, or Palomar sign-off. When a `kind:work-unit` PR receives `PASS`, merge it autonomously, run Lane E (Integrator) serially on latest hub `main` to sync `external/*`, update `okf/blueprint/*.md` and `okf/log.md`, pass `python scripts/check_okf.py`, push hub `main`, and close the completed `kind:work-unit` Issue (never auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal`).
```

---

## 2. General Worker (Claim Next Ready Issue → PR)

```text
Read AGENTS.md and okf/automation/index.md (parallel-workflow.md, verification-gates.md, adversarial-review.md). Claim one `status:ready` GitHub Issue on higher-category-formalization/synthetic-and-analytic-higher-categories whose prerequisites are satisfied (`status:ready` -> `status:claimed` with branch name and 4h lease). Implement the work unit in an isolated branch/worktree (`agent/<lane>/<issue>-<slug>`) of the target child repository with zero `sorry` and zero custom `axiom`, pass every mechanical gate in verification-gates.md, and open a PR using the structured handoff template without touching hub submodule pins or `okf/log.md`.
```

---

## 3. Lane-Specific Worker (`lane:lean` / `lane:core` / `lane:rzk` / `lane:blueprint`)

Replace `<LANE>` with `lane:lean`, `lane:core`, `lane:rzk`, or `lane:blueprint`:

```text
Read AGENTS.md and okf/automation/index.md. Claim one `status:ready` GitHub Issue labeled `<LANE>` on higher-category-formalization/synthetic-and-analytic-higher-categories (if none exist, decompose one non-overlapping atomic task from okf/blueprint/ and open + claim it). Complete the formalization in an isolated branch/worktree of the target repository with zero `sorry` and zero custom `axiom`, pass all mechanical gates in okf/automation/verification-gates.md, and open a structured PR referencing the hub Issue.
```

---

## 4. Adversarial Statement-Fidelity Reviewer (Fresh Independent Context)

Replace `<REPO>#<PR>` with the target repository and pull request number:

```text
Read okf/automation/adversarial-review.md and okf/automation/verification-gates.md, then perform an independent Adversarial Statement-Fidelity Review of PR `<REPO>#<PR>`. Do not trust PR prose alone: inspect the actual diff, transitively unfold definitions used in every exported theorem, and run all five mandatory attacks (vacuity and non-trivial witness check, source hypothesis fidelity against HTT/HA/Kerodon/Rzk, conclusion strength and stub detection, zero sorry / `#print axioms` / `RzkCore` Mathlib-free purity, and external prior-art license/provenance audit). Post your structured review comment and issue a verdict of `PASS`, `CHANGES_REQUESTED`, or `ESCALATE_TO_HUMAN`, updating the corresponding hub Issue `review:*` label.
```

---

## 5. Lane E Integrator (Serial Hub Sync)

```text
Read AGENTS.md and okf/automation/parallel-workflow.md (Section 4: Integrator Lifecycle). Check all mounted submodules under `external/` against their remote `main` branches, fast-forward merged child-repo work, update `rzk_refs` / `lean_refs`, correspondence tables, and status in `okf/blueprint/*.md`, append a concise milestone entry to `okf/log.md`, verify `python scripts/check_okf.py` passes with zero errors, commit and push hub `main`, and close the corresponding completed GitHub Issues (`status:done`).
```
