---
type: index
title: Parallel LLM Automation Playbook
description: Operational instructions for multi-agent parallel formalization across the higher-category-formalization Organization using GitHub Issues, isolated worktrees, adversarial statement review, and serial hub integration.
tags:
  - automation
  - llm
  - parallel-workflow
  - adversarial-review
  - index
updated: "2026-12-24"
---

# Parallel LLM Automation Playbook

This directory defines how multiple autonomous LLM agents (Codex, Antigravity, Claude, etc.) and human maintainers collaborate in parallel across all repositories in `higher-category-formalization` without merge contention, statement drift, or axiom leakage.

## Core Design

For [directed type theory](../blueprint/directed-type-theory/index.md), use [the revision procedure](issue-planning.md#directed-type-theory-revisions) from planning through integration.

1. **GitHub Issues as the shared task queue** on `higher-category-formalization/synthetic-and-analytic-higher-categories` (no Git-file contention for claiming tasks).
2. **4 parallel production lanes + 1 serial Integrator lane** so parallel workers never collide on hub submodule pointers or `okf/log.md`.
3. **Independent adversarial review** of statements, hypotheses and definitions. Check [local correctness and source applicability](adversarial-review.md#two-independent-judgments) separately. Agents handle all Lane C repository decisions under [§4 of the review protocol](adversarial-review.md). Other lanes and public Palomar submission follow §5.

## Documents

- [Planning the Main Blueprint and Cross-Lane Issues](issue-planning.md) — The planner’s rules for drafting milestones, assigning prerequisites across lanes, and tracking shared book and paper dependencies.
- [Copy-Paste LLM Prompts (Issue Worker, Reviewer, Integrator, Intake & Scout)](prompts.md) — Canonical English prompt templates for launching agents, human-to-issue intake, and literature scouting.
- [Parallel Multi-Lane Workflow & GitHub Issues Protocol](parallel-workflow.md) — Lanes A–E, issue labels, claim/lease rules, worktree isolation, and the 6-step Work Unit lifecycle.
- [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md) — Independent reviewer persona, 5 adversarial attack vectors, non-trivial witness checks, verdicts, and human escalation criteria.
- [Mechanical Verification Gates & Prior-Art Audit](verification-gates.md) — Per-lane automated checks (`rzk typecheck`, `lake build`, `#print axioms`, `check_okf.py`) and external reuse audit rules.

For ongoing work, [choose the next assignment](parallel-workflow.md#choosing-the-next-assignment) using the latest Hub priorities. For a single implementation task, start with [one Hub Issue](prompts.md#1-worker--run-one-hub-issue). Before dispatch, check the [contributor inbox](parallel-workflow.md#contributor-inbox) and outstanding integrations.

## Cycle Logs

- [Orchestrator Initial Cycle (2026-12-10)](initial-cycle-2026-12-10.md) — Initial queue audit, baseline OKF verification, and quasicategory cofinality proposal.

## HTT Book queue

Run `python3 scripts/htt_queue.py` with an authenticated GitHub CLI and a
current, full Hub and Book checkout. The read-only report splits drafts from
other open PRs and shows observed review, merge and mount intervals. Compare
the Hub work unit and handoff before interpreting missing GitHub review times.
