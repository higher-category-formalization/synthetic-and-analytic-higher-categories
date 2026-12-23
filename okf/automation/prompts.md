---
type: reference
title: Copy-Paste LLM Prompts (Issue Worker, Reviewer, Integrator, Intake & Scout)
description: Canonical English prompt templates for launching autonomous Orchestrator, lane worker, adversarial reviewer, serial Integrator, human-to-issue intake, and literature-scout agents across higher-category-formalization.
status: active
tags:
  - automation
  - prompts
  - orchestrator
  - adversarial-review
  - book-proposals
updated: "2026-12-15"
---

# Copy-Paste LLM Prompts

Canonical prompt templates for multi-agent formalization across `higher-category-formalization`. All prompts assume the agent has access to this hub repository (`synthetic-and-analytic-higher-categories`) with submodules mounted under `external/`.

See also: [Parallel Multi-Lane Workflow](parallel-workflow.md) · [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md) · [Mechanical Verification Gates](verification-gates.md).

For autonomous Issue creation, use [Planning the Main Blueprint and Cross-Lane Issues](issue-planning.md). Apply it whenever a prompt below calls for new Issues. Suggested batch sizes describe possible output when enough distinct, justified tasks exist.

---

## Ongoing participation

Use the [Hub README launcher](../../README.md#contribute-with-an-ai-agent) for ongoing work. All roles follow [assignment selection](parallel-workflow.md#choosing-the-next-assignment). Read the latest remote Hub goals at startup, before each assignment, after completion or handoff and during prolonged blocks. Keep user-specified parameters fixed. Choose roles within your subject focus. Only explicit user limits or the scope of a standalone or scheduled run fix the assignment beyond a handoff.

Use §1 for implementation and engineering, §4 for a fresh independent review, §5 for serial integration and §8 for planning. After a role's handoff, return to assignment selection if running continuously. Standalone prompts and scheduled runs keep their own scope and stopping conditions. Preserve the maintainer-written goals during routine README updates.

## 1. Worker — Run one Hub Issue

Use this launcher for any production lane. Optionally supply a Hub issue number or lane. Sections 4 and 5 are separate responsibilities. Sections 6 and 7 are on demand. Keep the existing Dot section numbers for scheduled runs.

```text
Before claiming or resuming each HTT Book item, apply okf/automation/issue-planning.md#htt-book-eligibility. Check every row in a batch and skip refuted claims for ordinary proof work.
Post significant progress, milestones, breakthroughs or urgent soundness findings once in English to https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1772. Include impact, verification status and evidence links. Skip routine updates and duplicates.
For directed type theory identify the DTT row under #1587, source revision, immediate premises and exact consumer before claiming. Apply okf/index.md#document-status and okf/blueprint/synthetic-proof-transfer.md. Ignore retired acceptance criteria even on ready units. Work on reusable Lean proofs and actual executable operations. Advance independent model and analytic results in parallel. Extend legacy code only for a consumer, defect or required check. Separate paper results, executable behavior, local proof, general theorem, concrete instance and application comparison. Escalate a disputed premise before relying on it. Follow okf/automation/issue-planning.md (Directed type theory revisions).
Read AGENTS.md and okf/automation/index.md. Follow parallel-workflow.md for one Hub issue. When checking sources, follow the research vault guidance in AGENTS.md if you have access. Check contributor requests, latest handoffs, pauses, actual prerequisites and competing work. Claim an eligible ready work unit in scope. If none qualifies, report pending handoffs or the missing premise. End a single-task run there. In continuous mode return to assignment selection, including review, Lane E and planning. For Track 05 work on the next executable step or mathematical proof for a named result. State the exact link between the working code and its proof, including any gap. For every mathematical target compare the source binders and conclusion before coding. Trace the first missing premise and its consumers. Request an early independent check before downstream work relies on a new rule or shared definition. Follow the issue through verification and independent review. Hand merged results to E. Report the evidence and next unlocked step.
For HTT, especially Chapter 7, search before proving any nontrivial prerequisite. Start with the named downstream consumer and the exact source statement. Check the pinned Book, Shared library and Mathlib (by statement/type as well as name), then the generated inventory, open and closed Issues/PRs and okf/references/lean-infty-prior-art.md. Prefer an existing public declaration via a normal import at the target lock. For a near match, compare models, universes, hypotheses, conclusion and the original maps; implement only the missing comparison or adapter if it is in scope. Record one line per nontrivial premise: consumer | declaration/module@commit (or first missing statement) | reuse / adapt / missing. Audit external ports under verification-gates.md, including licenses/attribution, exact statements, pinned build and axioms. An index entry, an unmerged PR, a stub, or a result in a different model is not a verified prerequisite. Do not add dependencies, move pins, bypass the HTT freeze, or resume HA. If the first missing lemma belongs to another unit, use the existing handoff/blocked workflow rather than duplicating the work.

For premises the source assumes, read partial proofs and ledger notes first. Use the relevant row of okf/references/lean-prerequisites.md for remaining gaps. Compare adaptation cost with a bounded local proof. If a separate theory is needed, record the smallest missing statement and its consumer in the same decision line and hand off that gap. Keep concrete proofs in their model and preserve the analytic maps and hypotheses for later mRsk comparison. Do not claim transport from Lean export or an unrelated model theorem.
```

For a PR-only assignment stop at review handoff. External contributors without Triage/Write access can start their claim comment with `/claim` (on an existing `status:ready` unit or on a newly self-filed `[Lane B/C/D / ...]` work unit), then later comment `/in-review <PR-URL>` or `/release` and submit fork PRs; see [External contributors](parallel-workflow.md#external-contributors-no-triage-or-write-access-required). For repeated runs, recheck the live queue and priorities after each unit or safe handoff. Release your lease before changing roles. Route missing work to the [planner](issue-planning.md). Never infer approval to resume a paused project from a ready label.

---

## 4. Adversarial Statement-Fidelity Reviewer (Fresh Independent Context)

Replace `<REPO>#<PR>` with the target repository and pull request number:

```text
For DTT rows distinguish the exact statement proved from its applicability to the pinned paper and downstream proof. Follow okf/automation/issue-planning.md (Directed type theory revisions).
Read okf/automation/adversarial-review.md and okf/automation/verification-gates.md, then perform an independent Adversarial Statement-Fidelity Review of PR `<REPO>#<PR>`. Reconstruct the target from the original source or versioned specification. Inspect the actual diff, transitively unfold definitions used in every exported theorem, and run all five mandatory attacks (vacuity and non-trivial witness check, source hypothesis fidelity against HTT/HA/Kerodon/Rzk, conclusion strength and stub detection, zero sorry / `#print axioms` / `RzkCore` Mathlib-free purity, and external prior-art license/provenance audit). Start with only the source hypotheses. Check modal binders, universes, coherent choices, model laws and every direction needed. Trace open problems through imported dependencies. Report local correctness separately from Source-faithful, Conditional or Unverified. Link the missing step and consumer. Post the structured review with the head SHA. For Lane C repository work, give `PASS` or `CHANGES_REQUESTED` for your role under §4. The coordinator sets the Hub review label from all required reports. Elsewhere update the label for your verdict, using `ESCALATE_TO_HUMAN` only under §5.
```

---

## 5. Lane E Integrator (Serial Hub Sync)

```text
For DTT revisions trace affected consumers, preserve historical evidence and update current coverage only after revalidation. Follow okf/automation/issue-planning.md (Directed type theory revisions).
Read AGENTS.md and follow okf/automation/parallel-workflow.md §4. Acquire the Hub-wide serial integration role for eligible handoffs. Check independent reviews, including Lane C §4 reports. Match the source judgment to the exact scope before counting a result or closing an Issue. Start from latest Hub main, integrate reviewed merges or Blueprint decisions, refresh inventory, verify OKF and merge through a Hub PR. Reconcile completed work units, reassess direct dependents and release the lease. Return to assignment selection in continuous mode.
```

---

## 6. Human Request → GitHub Issue Backlog Intake

Use this prompt when a human wants to turn a short idea ("formalize theorem/feature X" or "let's formalize book/paper Y") into structured GitHub Issues on `higher-category-formalization/synthetic-and-analytic-higher-categories` without immediately starting implementation. Replace `<HUMAN_REQUEST>` with your request:

```text
Before filing each HTT Book item, apply okf/automation/issue-planning.md#htt-book-eligibility. Check every row in a batch and skip refuted claims for ordinary proof work.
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

Any agent assigned to planning may use this prompt.

```text
Before filing each HTT Book item, apply okf/automation/issue-planning.md#htt-book-eligibility. Check every row in a batch and skip refuted claims for ordinary proof work.
Read AGENTS.md, okf/index.md, okf/blueprint/index.md, okf/open-problems/index.md and okf/automation/issue-planning.md. Apply OKF document status before selecting from queues. Review long-term trackers including #29, #30, #31, #530, #580 and #1090 and their latest handoffs. When checking sources, follow the research vault guidance in AGENTS.md if you have access. Respect explicit pauses even when a released unit still carries status:ready.

For each unfinished milestone in scope, identify the next mathematical result, its consumer and the exact missing premise. Reconcile parent checklists with open and closed Issues, open PRs and pinned declarations. Report stale entries with evidence. Follow links across historical track labels and reuse shared work across trackers.

Where an active milestone has an executable next step but no matching work, open a non-overlapping unit with verified prerequisites on the target base. Use Lane D for a bounded source or model question, A (Rzk), B (analytic Lean) or C (core and semantics) for formalization and E for serial integration. Report the evidence, Issues created or reused, and remaining blockers. Zero new Issues is valid.

For Track 05 read the implementation and proof section of issue-planning.md. Keep implementation and proof work available in parallel. Collect historical failures under #705, then exercise them on working features. Avoid scheduling a standalone test for each upstream report.

Keep section-by-section coverage of adopted sources, including results outside capstone chains. End a standalone or scheduled planning run at the Issue handoff. For continuous participation, return to assignment selection.
```

---

## 10. Dot hourly README update for project activity

Use this prompt for the hourly refresh of the project activity table in the [hub README](../../README.md).

```text
Each hour, refresh the Project Activity section of README.md using push events from this hub and the public Organization repositories listed in .gitmodules. Use a rolling window ending at the start of the run and excluding the instant exactly 24 hours earlier.

Read all pages of GitHub repository activity needed to cover the window. Count distinct branch activity IDs of type push or force_push per member across the target repositories. Each ID counts once regardless of commit count. Exclude bot accounts and pushes generated by this README update. Include a member when their total reaches two, even if they pushed once in each of two repositories.

Trace each qualifying member's branch pushes and hub integration commits to PRs and their linked Issues. Group work under its parent project or shared milestone, including work across repositories when it serves the same goal. Use the repository project as a fallback when the task is unclear.

The table will typically have 0–20 rows. When it gets long, combine related tasks under their shared milestone or parent project and carry every contributor from those tasks into the parent row. Keep independent projects visible even when this takes more than 20 rows.

Use the English columns Project, Recent work and Contributors. Give each row a short summary and one or two representative Issue or PR links. List each contributor once per row and link their GitHub profile. Use Keima for Yonoha, Ryoji for kotonagusi, and the GitHub login for other members. Before updating the README, check that each qualifying member appears on the row for every project they contributed to, including work summarized under a parent project.

Replace only the content between <!-- member-activity:start --> and <!-- member-activity:end -->. Display an “Updated” timestamp in JST using the window end time, followed by the table. Drop rows that no longer qualify. If the complete window has no qualifying members, show “No recent project activity to display.” in place of the table. If collection fails or the window is incomplete, preserve the previous table and timestamp and retry next hour.
```

---

## 11. Dot refresh for formalization progress

Use this prompt to refresh the [formalization dashboard](../generated/progress.md) and its summary in the hub README.

```text
Start from current Hub main. Verify submodule HEADs against its recorded pins. Read AGENTS.md, Blueprint tracks 00–05 and scripts/sync_progress.py. Refresh three views independently.

1. Formalization. Check the selected milestones against pinned declarations and source hypotheses. Use Complete only for the exact milestone. Preserve Conditional or Unverified for source comparisons until independent evidence permits promotion. Use Partial for components, Specified for a documented target and Open for an outstanding deliverable. Preserve the selected scope and arithmetic. Count shared results once. Check BOOK_ROADMAPS against the proposals. Keep book stages and Lean HTT ledger coverage (proved and reused) separate from the organization count.

2. Work queues. Inspect #29, #30, #31, #530, #580 and #1090, linked units and latest handoffs. Check explicit pauses, empty queues, blockers and stale checklists. Update the reviewed PAUSES and FOCUS entries in scripts/issue_progress.py when a handoff changes them. Keep each focus to a single short goal. Put the history and supporting evidence on the tracker. Follow shared dependencies across label aliases. Check lane counts and 24-hour and 7-day completions. Report discrepancies for the planner in §8. Link Astra notes as informal research. Neither Issue closure nor an informal proof establishes formal coverage.

3. Verification. Apply #668 to each reported Rzk example. Label historical upstream checks and RSTT diagnostics by revision when available. For #1090 assess the adopted specification without requiring legacy runs or behavior matching. Check source-linked Lean replay and interpretation in a named model separately. Verify that any end-to-end claim links the same declaration and judgment throughout. Show assumptions and missing or stale evidence. Report first transports (#31), full source-to-model soundness (#530) and standalone compilation from source (#1090) separately.

Run python scripts/sync_progress.py --refresh-issues with GitHub CLI access. If GitHub data, the pinned ledger or necessary evidence is unavailable, preserve the last verified snapshot and timestamp for that view and report the gap. Regenerate offline with python scripts/sync_progress.py and check that the same inputs give identical output. Verify the README summary matches the dashboard and Project Activity is unchanged. Run python scripts/check_okf.py and inspect the diff. Link evidence for each changed milestone.
```

---

## 12. Dot scout for reusable formalizations

```text
On each run, search public repositories for new or updated formalizations of higher category theory, HTT, HA and their foundations. Start at okf/index.md in higher-category-formalization/synthetic-and-analytic-higher-categories. Check known prior art, Blueprint milestones, repository dependencies, the declaration inventory and current target code and PRs.

Use okf/references/lean-prerequisites.md to prioritize recurring missing premises, including mathematics assumed without proof. Search by the required statement and maps. Identify what work a match would save and what comparison is still needed. Distinguish ordinary prerequisites, concrete analytic results and potential synthetic comparisons. Keep paused tracks reference-only.

For up to three promising projects, open one Hub Issue per project titled “[Prior art] <lane or Org-wide> — <project>”. Use the relevant lane label from okf/automation/parallel-workflow.md. For shared or unassigned projects, use Org-wide and list potential uses by lane.

Summarize the project and link specific declarations at a fixed revision. Identify the target repo, milestone and missing prerequisite. Recommend direct import, adaptation or reference only. Compare models and hypotheses, flag license, toolchain and proof gaps, and suggest one concrete test. Mark unverified claims explicitly.

Search open and closed Hub Issues before posting. Add only material updates to an existing thread. Skip unchanged findings. Never mark reports ready or change dependencies.
```
