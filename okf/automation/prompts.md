---
type: reference
title: Copy-Paste LLM Prompts (Orchestrator, Workers, Reviewer, Integrator, Intake & Scout)
description: Canonical English prompt templates for launching autonomous Orchestrator, lane worker, adversarial reviewer, serial Integrator, human-to-issue intake, and literature-scout agents across higher-category-formalization.
status: active
tags:
  - automation
  - prompts
  - orchestrator
  - adversarial-review
  - book-proposals
updated: "2026-12-10"
---

# Copy-Paste LLM Prompts

Canonical prompt templates for multi-agent formalization across `higher-category-formalization`. All prompts assume the agent has access to this hub repository (`synthetic-and-analytic-higher-categories`) with submodules mounted under `external/`.

See also: [Parallel Multi-Lane Workflow](parallel-workflow.md) · [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md) · [Mechanical Verification Gates](verification-gates.md).

For autonomous Issue creation, use [Planning the Main Blueprint and Cross-Lane Issues](issue-planning.md). Apply it whenever a prompt below calls for new Issues. Suggested batch sizes describe possible output when enough distinct, justified tasks exist.

---

## 1. Orchestrator (Top-Level Parallel Coordinator)

Use this prompt to run a top-level Orchestrator session that manages GitHub Issues, fans out parallel workers across independent lanes, dispatches independent adversarial reviewers, and integrates merged work serially into the hub.

```text
Read AGENTS.md, okf/index.md, okf/automation/index.md (including parallel-workflow.md, adversarial-review.md, and verification-gates.md), okf/blueprint/index.md, and okf/open-problems/index.md, then act as the Orchestrator for higher-category-formalization. First run `python scripts/hcf_status.py status` (if available) and inspect the remote status of all Organization repositories and open GitHub Issues on higher-category-formalization/synthetic-and-analytic-higher-categories; use `okf/generated/inventory.json` for exhaustive declaration lookup instead of scanning every file by hand. If more `kind:work-unit` + `status:ready` atomic work units are needed, decompose non-overlapping tasks from the Bilingual Blueprint (or accepted `kind:book-proposal` Issues) and open labeled Issues (`kind:work-unit`, `lane:*`, `status:ready`, `track:*`). Fan out parallel worker subagents across independent lanes (`lane:lean`, `lane:core`, `lane:rzk`, `lane:blueprint`), each working in an isolated branch/worktree of its target child repo with zero `sorry` and zero custom `axiom` declarations (never allow production workers to push ad-hoc hub branches or modify hub submodule pointers / `okf/log.md`). For every PR opened, dispatch a fresh independent Adversarial Statement-Fidelity Reviewer subagent following `okf/automation/adversarial-review.md`; loop `CHANGES_REQUESTED` back to the worker (up to 3 rounds), file non-blocking follow-ups as `kind:debt`, and escalate to humans (`review:needs-human`) only for 3-round deadlocks, trusted-kernel/open-problem soundness forks, or Palomar sign-off. When a `kind:work-unit` PR receives `PASS`, merge it autonomously, run Lane E (Integrator) serially on latest hub `main` to sync `external/*`, run `python scripts/sync_inventory.py`, update only capstone theorems/correspondence tables in `okf/blueprint/*.md` and a 1-line milestone in `okf/log.md`, pass `python scripts/check_okf.py`, push hub `main`, and close the completed `kind:work-unit` Issue (never auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal`).
```

---

## 2. General Worker (Claim Next Ready Issue → PR)

```text
Read AGENTS.md and okf/automation/index.md (parallel-workflow.md, verification-gates.md, adversarial-review.md). First check `python scripts/hcf_status.py status` (public read) and claim one `kind:work-unit` + `status:ready` GitHub Issue on higher-category-formalization/synthetic-and-analytic-higher-categories whose prerequisites are satisfied (`status:ready` -> `status:claimed` with branch name and 4h lease). When `HCF_STATUS_TOKEN` is available, also acquire an atomic lease via `python scripts/hcf_status.py claim ...`; if `HCF_STATUS_TOKEN` is unset (e.g., cloud sandbox), do NOT halt—once public `/status` and GitHub show no conflicting claim, proceed normally. Use `okf/generated/inventory.json` to locate existing declarations cleanly. Implement the work unit in an isolated branch/worktree (`agent/<lane>/<issue>-<slug>`) of the target child repository with zero `sorry` and zero custom `axiom`, pass every mechanical gate in verification-gates.md, and open a PR using the structured handoff template without touching hub submodule pins or `okf/log.md`.
```

---

## 3. Lane-Specific Worker (`lane:lean` / `lane:core` / `lane:rzk` / `lane:blueprint`)

Replace `<LANE>` with `lane:lean`, `lane:core`, `lane:rzk`, or `lane:blueprint`:

```text
Read AGENTS.md and okf/automation/index.md. Check `python scripts/hcf_status.py status` and claim one `kind:work-unit` + `status:ready` GitHub Issue labeled `<LANE>` on higher-category-formalization/synthetic-and-analytic-higher-categories (if none exist, decompose one non-overlapping atomic task from okf/blueprint/ and open + claim it). Acquire a status-service lease when `HCF_STATUS_TOKEN` is available, but never stall solely because `HCF_STATUS_TOKEN` is unset once public `/status` and GitHub confirm no conflict. Complete the formalization in an isolated branch/worktree of the target repository with zero `sorry` and zero custom `axiom`, pass all mechanical gates in okf/automation/verification-gates.md, and open a structured PR referencing the hub Issue without touching hub submodule pins or `okf/log.md`.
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
Read AGENTS.md and okf/automation/parallel-workflow.md (Section 4: Integrator Lifecycle). Pull latest hub `origin/main` first, then check all mounted submodules under `external/` against their remote `main` branches and fast-forward merged child-repo work. Run `python scripts/sync_inventory.py` to mechanically refresh `okf/generated/inventory.json` and `okf/generated/index.md` (do not hand-copy individual lemmas into OKF). Update `okf/blueprint/*.md` only for capstone theorems, milestone status changes, or Model/Hypotheses correspondence diffs, append a 1-line milestone entry to `okf/log.md`, verify `python scripts/check_okf.py` passes with zero errors, commit and push hub `main`, and close the corresponding completed `kind:work-unit` GitHub Issues (`status:done`).
```

---

## 6. Human Request → GitHub Issue Backlog Intake

Use this prompt when a human wants to turn a short idea ("formalize theorem/feature X" or "let's formalize book/paper Y") into structured GitHub Issues on `higher-category-formalization/synthetic-and-analytic-higher-categories` without immediately starting implementation. Replace `<HUMAN_REQUEST>` with your request:

```text
Read AGENTS.md, okf/index.md, okf/org/repository-topology.md, okf/blueprint/index.md, and okf/automation/parallel-workflow.md. Inspect existing open/closed GitHub Issues on higher-category-formalization/synthetic-and-analytic-higher-categories and `okf/generated/inventory.json` so you do not duplicate existing work. Convert the following human request into clean, well-scoped GitHub Issue(s) on `higher-category-formalization/synthetic-and-analytic-higher-categories`:

- If it is a book, monograph, or major research program, open a `kind:book-proposal` Issue (with the relevant `track:*` label, WITHOUT `status:ready`) containing: bibliographic reference, mathematical scope & staged milestones, target repo & dependency direction (`foundational formalizations -> book repos`), prior-art & license check, and a ready-to-paste **Starter Prompt** so any contributor or Orchestrator can pull the Issue and launch a formalization loop immediately.
- If it is a concrete feature or theorem group ready to implement now, decompose it into 1–3 non-overlapping atomic `kind:work-unit` + `status:ready` Issues (with `lane:*` and `track:*`) following the Standard Issue Body schema in `okf/automation/parallel-workflow.md`.
- Do not modify proof code or hub `main` unless asked; reply with links to the created Issue(s).

Human request: <HUMAN_REQUEST>
```

---

## 7. Literature Scout & Proposal Generator (for literature discovery)

Use this prompt when the assignment is to discover books or papers. For recurring planning from existing goals and proposals, use the Dot planner in section 8.

```text
Read AGENTS.md, okf/org/repository-topology.md, okf/blueprint/index.md, okf/open-problems/index.md, and okf/references/lean-infty-prior-art.md in `higher-category-formalization/synthetic-and-analytic-higher-categories`. List all existing `kind:book-proposal` Issues on `higher-category-formalization/synthetic-and-analytic-higher-categories` and check existing repositories under `https://github.com/higher-category-formalization`. Identify 1–3 high-impact books or foundational papers in synthetic or analytic higher category theory, higher algebra, derived/condensed geometry, or ∞-category metatheory that are NOT yet formalized end-to-end and are NOT already tracked as an open `kind:book-proposal` Issue. For each strong candidate, verify whether partial formalization prior art exists (Lean 4 / Mathlib, Rzk, Agda, Rocq/Coq) and its license, then open a GitHub Issue on `higher-category-formalization/synthetic-and-analytic-higher-categories` labeled `kind:book-proposal` + the matching `track:*` label (never `status:ready`). Every proposal Issue MUST include: (1) exact citation and why it multiplies value for the Org, (2) staged milestone breakdown and prerequisites in our existing Org repos (respecting dependency direction `foundational formalizations -> book repos`), (3) recommended formalization medium (Rzk, Lean 4/Mathlib, or bilingual) and optional prior-art references, and (4) a self-contained copy-paste **Starter Prompt** that a collaborator can feed directly to an LLM agent to initialize or kick off the project.
```

---

## 8. Dot planner for the main Blueprint and cross-lane Issues

```text
Read AGENTS.md, okf/index.md, okf/blueprint/index.md, okf/open-problems/index.md and okf/automation/issue-planning.md. Start from the project's HTT/HA, type-theory and theorem-prover goals across Tracks 00–05. Select a result, state its acceptance criterion, and trace its dependencies across lanes.

If the milestone or its model correspondence needs drafting, open or reuse a bounded Lane D Blueprint Issue with the proposed track edit and the evidence needed to settle it. Where an existing milestone is precise, open or reuse work units directly in the Hub queue for Lane A (Rzk), B (analytic Lean) or C (core, checker and semantics). Check pinned declarations, target main, open/closed Issues and open PRs. Assign ready only to independent work whose direct prerequisites are available. E integrates reviewed results serially. Report the milestone, the dependency each unit supplies, the evidence checked and the Issues created or reused; zero new Issues is a valid outcome.

Include adopted books and papers as downstream goals with section-by-section coverage, including results outside capstone dependency chains. Reconcile each section with checked declarations before reporting the work complete. Planning ends at the Issue handoff; use the worker and integrator prompts for execution.
```
