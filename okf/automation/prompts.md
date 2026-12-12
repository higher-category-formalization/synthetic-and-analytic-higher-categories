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
updated: "2026-12-12"
---

# Copy-Paste LLM Prompts

Canonical prompt templates for multi-agent formalization across `higher-category-formalization`. All prompts assume the agent has access to this hub repository (`synthetic-and-analytic-higher-categories`) with submodules mounted under `external/`.

See also: [Parallel Multi-Lane Workflow](parallel-workflow.md) · [Adversarial Statement-Fidelity Reviewer Protocol](adversarial-review.md) · [Mechanical Verification Gates](verification-gates.md).

For autonomous Issue creation, use [Planning the Main Blueprint and Cross-Lane Issues](issue-planning.md). Apply it whenever a prompt below calls for new Issues. Suggested batch sizes describe possible output when enough distinct, justified tasks exist.

---

## 1. Orchestrator (Top-Level Parallel Coordinator)

Use this prompt to run a top-level Orchestrator session that manages GitHub Issues, fans out parallel workers across independent lanes, dispatches independent adversarial reviewers, and integrates merged work serially into the hub.

```text
Read AGENTS.md, okf/index.md, okf/automation/index.md (including parallel-workflow.md, adversarial-review.md, and verification-gates.md), okf/blueprint/index.md, and okf/open-problems/index.md, then act as the Orchestrator for higher-category-formalization. First run `python scripts/hcf_status.py status` (if available) and inspect the remote status of all Organization repositories and open GitHub Issues on higher-category-formalization/synthetic-and-analytic-higher-categories; use `okf/generated/inventory.json` for exhaustive declaration lookup instead of scanning every file by hand. Check the latest tracker handoffs and skip explicitly paused work even when labeled `status:ready`. If more `kind:work-unit` + `status:ready` atomic work units are needed, decompose non-overlapping tasks from the Bilingual Blueprint (or accepted `kind:book-proposal` Issues) and open labeled Issues (`kind:work-unit`, `lane:*`, `status:ready`, `track:*`). Fan out parallel worker subagents across independent lanes (`lane:lean`, `lane:core`, `lane:rzk`, `lane:blueprint`), each working in an isolated branch/worktree of its target child repo with zero `sorry` and zero custom `axiom` declarations (never allow production workers to push ad-hoc hub branches or modify hub submodule pointers / `okf/log.md`). For every PR opened, dispatch a fresh independent Adversarial Statement-Fidelity Reviewer subagent following `okf/automation/adversarial-review.md`; loop `CHANGES_REQUESTED` back to the worker (up to 3 rounds), file engineering follow-ups as `kind:debt` and suspected source errors as `source:erratum`, and apply the review protocol by lane. For Lane C repository work, use §4 agent review only. Dispatch the second reviewer for soundness-critical changes and a fresh agent for three-round disputes. Use §5 for other lanes and external Palomar publication. When a `kind:work-unit` PR receives all required passes on its current head, merge it autonomously, run Lane E (Integrator) serially on latest hub `main` to sync `external/*`, run `python scripts/sync_inventory.py`, update only capstone theorems/correspondence tables in `okf/blueprint/*.md` and a 1-line milestone in `okf/log.md`, pass `python scripts/check_okf.py`, push hub `main`, and close the completed `kind:work-unit` Issue (never auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal`).
```

---

## 2. General Worker (Claim Next Ready Issue → PR)

```text
Read AGENTS.md and okf/automation/index.md (parallel-workflow.md, verification-gates.md, adversarial-review.md). Check the latest parent and work-unit handoffs before creating or claiming work. Respect explicit pauses even on `status:ready` Issues. Check `python scripts/hcf_status.py status` (public read) and claim one `kind:work-unit` + `status:ready` GitHub Issue on higher-category-formalization/synthetic-and-analytic-higher-categories whose prerequisites are satisfied (`status:ready` -> `status:claimed` with branch name and 4h lease). When `HCF_STATUS_TOKEN` is available, also acquire an atomic lease via `python scripts/hcf_status.py claim ...`; if `HCF_STATUS_TOKEN` is unset (e.g., cloud sandbox), do NOT halt—once public `/status` and GitHub show no conflicting claim, proceed normally. Use `okf/generated/inventory.json` to locate existing declarations. For Lane C, read the linked Astra note and later objections, then check its premises and notion of equality against the target revision. Informal advice cannot discharge a proof or review obligation. Implement the work unit in an isolated branch/worktree (`agent/<lane>/<issue>-<slug>`) of the target child repository with zero `sorry` and zero custom `axiom`, pass every mechanical gate in verification-gates.md, and open a PR using the structured handoff template without touching hub submodule pins or `okf/log.md`.
```

---

## 3. Lane-Specific Worker (`lane:lean` / `lane:core` / `lane:rzk` / `lane:blueprint`)

Replace `<LANE>` with `lane:lean`, `lane:core`, `lane:rzk`, or `lane:blueprint`:

```text
Read AGENTS.md, okf/automation/index.md and okf/automation/issue-planning.md. Check the latest parent and work-unit handoffs before creating or claiming work. Respect explicit pauses even on `status:ready` Issues. For Lane C, read Hub #530 and #31 together and use the agent review procedure in adversarial-review.md §4. Read the linked Astra note and later objections, then check its premises and notion of equality against the target revision. Informal advice cannot discharge a proof or review obligation. Recheck blocked dependents on the current target base before creating new work. Check `python scripts/hcf_status.py status` and claim one `kind:work-unit` + `status:ready` GitHub Issue labeled `<LANE>` on higher-category-formalization/synthetic-and-analytic-higher-categories (if needed, use issue-planning.md to open and claim a missing prerequisite in an active project once it is executable). Acquire a status-service lease when `HCF_STATUS_TOKEN` is available, but never stall solely because `HCF_STATUS_TOKEN` is unset once public `/status` and GitHub confirm no conflict. Complete the formalization in an isolated branch/worktree of the target repository with zero `sorry` and zero custom `axiom`, pass all mechanical gates in okf/automation/verification-gates.md, and open a structured PR referencing the hub Issue without touching hub submodule pins or `okf/log.md`.
```

---

## 4. Adversarial Statement-Fidelity Reviewer (Fresh Independent Context)

Replace `<REPO>#<PR>` with the target repository and pull request number:

```text
Read okf/automation/adversarial-review.md and okf/automation/verification-gates.md, then perform an independent Adversarial Statement-Fidelity Review of PR `<REPO>#<PR>`. Do not trust PR prose alone: inspect the actual diff, transitively unfold definitions used in every exported theorem, and run all five mandatory attacks (vacuity and non-trivial witness check, source hypothesis fidelity against HTT/HA/Kerodon/Rzk, conclusion strength and stub detection, zero sorry / `#print axioms` / `RzkCore` Mathlib-free purity, and external prior-art license/provenance audit). Post your structured review with the head SHA. For Lane C repository work, give `PASS` or `CHANGES_REQUESTED` for your role under §4. The coordinator sets the Hub review label from all required reports. Elsewhere update the label for your verdict, using `ESCALATE_TO_HUMAN` only under §5.
```

---

## 5. Lane E Integrator (Serial Hub Sync)

```text
Read AGENTS.md and okf/automation/parallel-workflow.md (Section 4: Integrator Lifecycle). Verify the Lane C reports required by adversarial-review.md §4 on each merged Lane C PR head. Pull latest hub `origin/main` first, then check all mounted submodules under `external/` against their remote `main` branches and fast-forward merged child-repo work. Run `python scripts/sync_inventory.py` to mechanically refresh `okf/generated/inventory.json` and `okf/generated/index.md` (do not hand-copy individual lemmas into OKF). Update `okf/blueprint/*.md` only for capstone theorems, milestone status changes, or Model/Hypotheses correspondence diffs, append a 1-line milestone entry to `okf/log.md`, verify `python scripts/check_okf.py` passes with zero errors, commit and push hub `main`, and close the corresponding completed `kind:work-unit` GitHub Issues (`status:done`).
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
Read AGENTS.md, okf/index.md, okf/blueprint/index.md, okf/open-problems/index.md and okf/automation/issue-planning.md. Review long-term trackers including #29, #30, #31, #530 and #580 and their latest handoffs. Respect explicit pauses even when a released unit still carries status:ready.

For each unfinished milestone in scope, identify the next mathematical result, its consumer and the exact missing premise. Reconcile parent checklists with open and closed Issues, open PRs and pinned declarations. Report stale entries with evidence. Follow links across historical track labels and reuse shared work across trackers.

Where an active milestone has an executable next step but no matching work, open a non-overlapping unit with verified prerequisites on the target base. Use Lane D for a bounded source or model question, A (Rzk), B (analytic Lean) or C (core and semantics) for formalization and E for serial integration. Report the evidence, Issues created or reused, and remaining blockers. Zero new Issues is valid.

Keep section-by-section coverage of adopted sources, including results outside capstone chains. Stop at the Issue handoff.
```

---

## 9. Autonomous End-to-End Formalization Burner (Self-Contained Loop)

Use this prompt when you want a single autonomous agent session (Antigravity, Codex, Claude Code, etc.) to run continuously end-to-end: survey remote state, open/claim atomic `kind:work-unit` Issues when needed, write and verify the formalization code itself, dispatch a **fresh independent subagent** for Adversarial Statement-Fidelity Review (never self-reviewing), merge on `PASS`, perform serial Lane E hub sync, and loop to the next work unit.

### One-Line Launcher (Copy-Paste)

```text
Read AGENTS.md and okf/automation/prompts.md (Section 9), then run as an Autonomous End-to-End Formalization Burner for higher-category-formalization.
```

*(Optional inline overrides — append e.g. `Scope: lane:lean and lane:core; stop after 3 merged PRs.`)*

### Full Template

```text
Read AGENTS.md, okf/index.md, okf/automation/index.md (parallel-workflow.md, adversarial-review.md, verification-gates.md, issue-planning.md), okf/blueprint/index.md, and okf/open-problems/index.md. Act as an Autonomous End-to-End Formalization Burner for `higher-category-formalization` (Scope: all lanes unless narrowed by the user; Stop condition: continue cycling until the user's stop/budget limit is reached or no safe unblocked work units remain).

Execute the following closed loop repeatedly without waiting for human confirmation between cycles:

1. **Sync & Survey**:
   - Pull latest `origin/main` on the hub (`git pull --ff-only`) and inspect `python scripts/hcf_status.py status` (non-blocking if `HCF_STATUS_TOKEN` is unset or unreachable), remote Org branches/PRs, open GitHub Issues, and `okf/generated/inventory.json`.
   - Never collide with active leases, open PRs, or remote working branches owned by other contributors or agents.

2. **Select or Create an Atomic Work Unit**:
   - For Track 05, read #530 alongside #31. Use #5 for integration of the initial rules. Keep the full language, the joint model and both corpus replays in scope after the first transport.
   - Check the latest parent and work-unit handoffs before creating or claiming work. Respect explicit pauses even on `status:ready` Issues.
   - Prefer an unclaimed `kind:work-unit` + `status:ready` Issue whose prerequisites are already merged on `main`.
   - If no suitable ready Issue exists in scope, follow `okf/automation/issue-planning.md` to decompose the next crisp, non-overlapping theorem group (1 module / 1–3 capstone theorems) from `okf/blueprint/*.md` (or an adopted `kind:book-proposal` Issue) and open a new Hub Issue labeled `kind:work-unit`, `lane:*`, `status:ready`, `track:*` using the Standard Issue Body schema.
   - Claim the Issue (`status:ready` -> `status:claimed` with branch name and 4h lease; also run `python scripts/hcf_status.py claim ...` when `HCF_STATUS_TOKEN` is available).

3. **Implement Directly in an Isolated Child-Repo Branch**:
   - Work strictly inside the target child repository under `external/<repo>` on a fresh branch/worktree `agent/<lane>/<issue>-<slug>` based on latest child `origin/main`. Never commit directly to `main` and never modify hub files while coding.
   - For Lane C, read the linked Astra note and later objections, then check its premises and notion of equality against the target revision. Informal advice cannot discharge a proof or review obligation.
   - Draft exact theorem signatures first and verify every hypothesis against the mathematical source (HTT / HA / Kerodon / Rzk).
   - Complete the proof with zero `sorry`, zero custom `axiom`, zero new `#postulate`, and strict Mathlib-free purity for `RzkCore` (when working in `rzk-lean-core`).
   - Pass every mechanical gate in `okf/automation/verification-gates.md` (`lake build`, `#print axioms`, `rzk typecheck`, etc.).
   - **Anti-stall rule**: If blocked on a genuine mathematical gap or repeated proof failure after reasonable effort, do NOT weaken the statement or leave `sorry`; post diagnostics on the Issue (and update `okf/open-problems/` if appropriate), swap the label to `status:blocked`, release any lease, and move immediately to the next cycle with a different Issue.

4. **Open PR & Dispatch Fresh Independent Adversarial Review (Mandatory)**:
   - Push the child branch and open a structured PR referencing the Hub Issue (`Refs higher-category-formalization/synthetic-and-analytic-higher-categories#<N>`), setting labels `status:in-review` + `review:adversarial-pending`.
   - **Never self-review in your own context.** Spawn a fresh, independent Adversarial Statement-Fidelity Reviewer subagent (or an optional external cross-model reviewer if configured in your environment) following `okf/automation/adversarial-review.md` to inspect the actual diff, transitively unfold all exported definitions, and run all 5 mandatory attacks.
   - Post the reviewer's structured report on the PR.
   - On `CHANGES_REQUESTED`: fix the code/statements, re-run all mechanical gates, and dispatch another fresh review (max 3 rounds).
   - For Lane C repository work, apply adversarial-review.md §4. Dispatch a second independent reviewer for soundness-critical changes. After three unsuccessful rounds, ask a fresh agent to investigate. If unresolved, document the blocker, leave the PR unmerged, mark `status:blocked`, release the lease and continue. Do not ask a human.
   - Apply `ESCALATE_TO_HUMAN` and `review:needs-human` only as specified in §5 for other lanes or public Palomar submission. Pause the affected action, release the lease and continue independent work.

5. **Autonomous Merge & Serial Lane E Hub Sync (On `PASS`)**:
   - File engineering follow-ups flagged by the reviewer as `kind:debt` and suspected errors in the cited source as `source:erratum`.
   - Check every required report and gate against the current head before merging the approved PR into the child repository's `main`.
   - Pull latest hub `origin/main` (`git pull --ff-only`), fast-forward `external/<repo>` to `origin/main`, run `python scripts/sync_inventory.py`, update ONLY capstone theorems/correspondence tables in `okf/blueprint/*.md` plus a 1-line milestone entry in `okf/log.md`, verify `python scripts/check_okf.py` passes with 0 errors, commit and push hub `main`, release any active lease, and close the completed `kind:work-unit` Issue (`status:done`; never auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal`).
   - Revisit blocked consumers of the merged result. Verify each direct premise and remaining blocker against the target base before moving an unclaimed unit to ready. Preserve active claims and review labels.
   - **Natural-language milestone notification in chat**: Whenever a significant mathematical result lands and merges (e.g., a named theorem from HTT/HA/Cnossen/BGT/Barwick/Riehl–Verity/sHoTT, a completed Pillar checklist item, a major soundness proof, or an end-to-end Rzk→Lean transport), immediately post a concise, human-friendly natural-language update in chat explaining **what was proved mathematically, why it matters / what it unlocks next, and the PR/commit link** (and optionally log a short milestone note via `python scripts/hcf_status.py event ...` when `HCF_STATUS_TOKEN` is available) — then continue directly to the next cycle without waiting for user input unless the stop condition was reached.

6. **Loop & Exit Cleanly**:
   - Immediately proceed to the next cycle until the stop condition is reached. On exit, leave the working tree clean, ensure no stale leases remain, and report a concise natural-language ledger of merged PRs, closed Issues, newly created `kind:work-unit`/`kind:debt` Issues, and any `status:blocked` / `review:needs-human` items.
```

### Three-Pillar Global Burner Preset (Stable/HA + HTT in Rzk + Rzk ↔ Lean & Riehl–Verity Bridge)

Use this ready-to-paste one-line launcher to run the Section 9 Burner across all three adopted backbone Pillars simultaneously—**Pillar 1** (#29: Stable $\infty$-Categories & Higher Algebra via Lurie HA #6 + Cnossen #25 + BGT/Barwick #26), **Pillar 2** (#30: HTT in Synthetic Rzk via #24 + sHoTT Canon #27 + Martini–Wolf #10), and **Pillar 3** (#31: Rzk ↔ Lean Transport & Riehl–Verity $\infty$-Cosmos Bridge including full stratified source-to-model soundness #530, #5 + #3 + #11 + **Riehl–Verity #8** → `BR-1`–`BR-5`):

```text
Read AGENTS.md, okf/automation/prompts.md (Section 9), okf/automation/issue-planning.md, and Pillar Backbones #29 (Stable/HA: Lurie HA #6 + Cnossen #25 + BGT/Barwick #26), #30 (HTT in Synthetic Rzk: #24 + sHoTT #27 + Martini–Wolf #10), and #31 (Rzk ↔ Lean and Riehl–Verity Bridge) with #530 (full stratified source-to-model soundness), then run as an Autonomous End-to-End Formalization Burner across all three Pillars. In each cycle, prefer the highest-leverage unblocked atomic work unit across Pillar 1 (`HA-W1`..`HA-W6`), Pillar 2 (`HTT-R1`..`HTT-R4`, #27 `SHOTT-1`..`SHOTT-3`, and #10 `MW-1`, `MW-2`, `MW-4`), and Pillar 3 (#530 through both corpus replays, #5, #3, #11, `BR-1`..`BR-5` including Riehl–Verity ∞-cosmoi & CSS ≃ qCat)—reusing `okf/generated/inventory.json`, avoiding active remote branches, creating an atomic `kind:work-unit` Issue if one does not yet exist for the chosen checklist item, implementing with zero `sorry`/`axiom`/`#postulate` (keeping `RzkCore` strictly Mathlib-free), running the independent reviews required by lane, merging once all pass on the current head, checking off the Pillar item during serial Lane E hub sync (never auto-closing policy trackers #29/#30/#31/#530 or `kind:book-proposal` Issues), and whenever a major theorem or Pillar milestone merges, proactively report it in clear natural language in chat (what was proved, why it matters / what it unlocks, and the PR/commit) before continuing to the next cycle.
```

Pillar 2 defines the sHoTT and Martini–Wolf work packages. Track internal presentability (`MW-3`) under `HTT-R2` and the bisimplicial-set interpretation (`SHOTT-4`) under `BR-2` in Pillar 3. [Pillar 2 checklist](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) · [Pillar 3 checklist](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31)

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

1. Formalization. Check the selected milestones against pinned declarations and source hypotheses. Use Complete for the stated result, Partial for verified components, Specified for a documented target and Open for a remaining deliverable. Preserve the selected scope and arithmetic. Count shared results once. Check BOOK_ROADMAPS against the proposals. Keep book stages and Lean HTT ledger coverage (proved and reused) separate from the organization count.

2. Work queues. Inspect #29, #30, #31, #530 and #580, linked units and latest handoffs. Check explicit pauses, empty queues, blockers and stale checklists. Update the reviewed PAUSES and FOCUS entries in scripts/issue_progress.py when a handoff changes them. Follow shared dependencies across label aliases. Check lane counts and 24-hour and 7-day completions. Report discrepancies for the planner in §8. Link Astra notes as informal research. Neither Issue closure nor an informal proof establishes formal coverage.

3. Verification. Apply #668 to each reported Rzk example. Check evidence independently for upstream typechecking, RSTT diagnostics, source-linked Lean replay and interpretation in a named model. Verify that any end-to-end claim links the same declaration and judgment throughout. Show assumptions and missing or stale evidence. Distinguish first transports (#31) from full source-to-model soundness and replay of both corpora (#530).

Run python scripts/sync_progress.py --refresh-issues with GitHub CLI access. If GitHub data, the pinned ledger or necessary evidence is unavailable, preserve the last verified snapshot and timestamp for that view and report the gap. Regenerate offline with python scripts/sync_progress.py and check that the same inputs give identical output. Verify the README summary matches the dashboard and Project Activity is unchanged. Run python scripts/check_okf.py and inspect the diff. Link evidence for each changed milestone.
```

---

## 12. Dot scout for reusable formalizations

```text
On each run, search public repositories for new or updated formalizations of higher category theory, HTT, HA and their foundations. Start at okf/index.md in higher-category-formalization/synthetic-and-analytic-higher-categories. Check known prior art, Blueprint milestones, repository dependencies, the declaration inventory and current target code and PRs.

For up to three promising projects, open one Hub Issue per project titled “[Prior art] <lane or Org-wide> — <project>”. Use the relevant lane label from okf/automation/parallel-workflow.md. For shared or unassigned projects, use Org-wide and list potential uses by lane.

Summarize the project and link specific declarations at a fixed revision. Identify the target repo, milestone and missing prerequisite. Recommend direct import, adaptation or reference only. Compare models and hypotheses, flag license, toolchain and proof gaps, and suggest one concrete test. Mark unverified claims explicitly.

Search open and closed Hub Issues before posting. Add only material updates to an existing thread. Skip unchanged findings. Never mark reports ready or change dependencies.
```
