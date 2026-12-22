# Agent Guide (`synthetic-and-analytic-higher-categories`)

This repository is the **pure OKF Knowledge Hub & Bilingual Blueprint** (Option A) coordinating a multi-repository GitHub Organization across **Higher Topos Theory (HTT)**, **Higher Algebra (HA)**, **Rzk** (synthetic $(\infty,1)$-categories), and **Lean 4** (analytic $(\infty,1)$-categories + stratified Rzk Core & Path 2 CCTT semantics).

## 1. Start from OKF (Do Not Guess Structure)

Always begin by traversing the Open Knowledge Format bundle rooted at `okf/index.md`:
- `okf/index.md` → hub overview and entry points
- `okf/automation/index.md` → **parallel LLM workflow, GitHub Issues claim protocol, adversarial statement review, and verification gates**
- `okf/org/repository-topology.md` → Organization repository boundaries, submodule mounts, and Palomar units
- `okf/blueprint/index.md` → mathematical-first Bilingual Blueprint (`00` Foundations through `04` Higher Algebra and `05` Rzk Core / CCTT Semantics)
- `okf/open-problems/index.md` → tracked Path 2 mathematical & metatheoretic open problems
- `okf/references/lean-infty-prior-art.md` → optional external Lean 4 $(\infty,1)$-category / HTT prior art
- `okf/log.md` → chronological record of decisions and milestones
- For full texts and missing editions, agents with access follow the [private research vault guide](https://github.com/higher-category-formalization/research-vault/blob/main/AGENTS.md). Keep public citations usable without vault access.

### Choose work for the whole project

- At startup, before each assignment, after completion or handoff and during prolonged blocks, read [Current project goals on the latest remote Hub main](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals). Follow [assignment selection](okf/automation/parallel-workflow.md#choosing-the-next-assignment). Within explicit user scope and fixed parameters, apply active temporary directives, then operational priorities, then mathematical priorities, then individual Issue priorities.
- A user-set focus limits the subject. A user-specified lane, role or single task limits the assignment as requested. An agent’s own selection lasts through completion or [safe handoff](okf/automation/parallel-workflow.md#choosing-the-next-assignment). It may then take any eligible role in scope, including [serial integration](okf/automation/parallel-workflow.md#4-integrator-lifecycle-lane-e--serial). Priorities never override pauses, prerequisites, ownership, leases, independent review, verification or serial integration. Leave the goals section unchanged unless a maintainer requests an edit.
- Respect explicit project priorities. When choosing among eligible tasks, consider which results will become possible across repositories and how much code contributors will have to maintain. Shared abstractions, compatibility fixes and consolidation can unlock several milestones at once.
- **HTT Book eligibility.** Before filing, marking ready, claiming or resuming each Book item, [check the ledger notes, declarations and prior Issues](okf/automation/issue-planning.md#htt-book-eligibility). Exclude `refuted` rows and known counterexamples from ordinary proof work.
- **HTT: search before proving.** Before implementing a nontrivial prerequisite, follow the [worker reuse preflight](okf/automation/prompts.md#1-worker--run-one-hub-issue) and the [HTT search order](okf/references/lean-infty-prior-art.md#htt-search-order), especially in Chapter 7. For mathematics assumed by the source, use the [prerequisite guide](okf/references/lean-prerequisites.md) to bound the search and preserve the analytic target for later mRsk comparison. Reuse pinned declarations or isolate the smallest missing adapter; this does not authorize a dependency change, a new claim, or work on a paused track.
- When the same obstacle repeatedly prevents reuse, prioritize fixing its cause over adding another workaround. Use the [issue planning procedure](okf/automation/issue-planning.md) to identify the affected work and route the fix to the owning lane. Other lanes can continue with independent work that will remain useful after the fix.
- When revisiting a milestone, ask what can now be proved, which prerequisites have been discharged and where duplication is growing. Use counts of declarations, ledger entries and merged PRs as supporting evidence.
- For directed type theory, follow the [coverage map](okf/blueprint/directed-type-theory/index.md) and [revision rules](okf/automation/issue-planning.md#directed-type-theory-revisions). Reuse exact work units under [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587). Preserve [#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561)’s hold on Phase I §§4–8. Follow the [C1 roadmap](okf/blueprint/directed-type-theory/implementation-roadmap.md). Prioritize reusable Lean results with known inputs. Keep the explicit verifier independent of practical conversion and proof search. Keep C1 and DiagramCalculus Mathlib-free. Preserve current leases. Require a concrete consumer, defect or mandatory check for more legacy replay work. Compare related results to the paper once mounted. Resolve disputed premises before relying on them.
- Apply the [mRsk policy](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982) and [port criteria](okf/automation/issue-planning.md#mrsk-ports). Allow new proofs and universe annotations. Require fidelity to the advertised theorem and checked provenance for the new source. Keep old syntax and replay work off the critical path unless a concrete consumer requires it. Respect library and HA pauses.
- For Track 05, work backwards from the theorem and implement its next missing operation in Lean. Develop the proof on the same executable definition. Follow the [implementation and proof workflow](okf/automation/issue-planning.md#track-05-implementation-and-proof). Keep upstream cases with their feature until it runs.
- Keep the first working example and the full scope of each project visible together. After integration, recheck direct dependents and any uncovered rules or source sections against the parent tracker. For mRsk, track the [standalone mRsk compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), [full source-to-model soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) and [the first transports](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31).

## 2. Hard Invariants

1. **Pure OKF Hub (Option A)**: Do not add Lean (`lean/`) or Rzk (`src/`) proof source trees directly to this hub repository. Formalization code belongs in its dedicated Organization repository mounted under `external/`.
2. **Strict OKF / source separation**: Never place `.rzk.md` or `.lean` files inside `okf/`, and never inject OKF frontmatter into literate `.rzk.md` files inside `external/`.
3. **Submodule boundaries**: Treat every repo under `external/` as an upstream/Org repository with its own branches, PRs, and CI. Do not make uncoordinated edits inside submodules unless explicitly preparing a branch/PR for that repository.
4. **Palomar hygiene for Lean Org repos (`external/lean-*`, `external/rzk-lean-*`)**:
   - No `sorry` or custom `axiom` declarations on `main`.
   - Represent unproved obligations as `Prop` / `structure` specs or OKF entries in `okf/open-problems/`.
   - Keep `RzkCore` strictly Mathlib-free inside `rzk-lean-core`.
5. **Parallel multi-agent coordination (5 lanes + GitHub Issues + Adversarial Review)**:
   - Claim `kind:work-unit` + `status:ready` tasks via GitHub Issues on this hub (`status:ready` → `status:claimed`) before coding; work in isolated child-repo worktrees/branches (`agent/<lane>/<issue>-<slug>`).
   - **Never push ad-hoc hub branches or update hub submodule pins / `okf/log.md` from parallel production lanes (A/B/C)** — post notes on GitHub Issues, and let **Lane E (Integrator)** sync merged child-repo PRs onto latest hub `main`.
   - Every theorem/definition PR must pass [independent adversarial review](okf/automation/adversarial-review.md). Record local correctness and source applicability separately. A conditional lemma cannot close the source theorem. Trace open mathematical premises through their consumers before reuse. **Lane C uses agent review only for repository work**, including trusted rules, model APIs and soundness decisions. Follow §4 for the required reviewers and unresolved disputes. Apply §5 to other lanes and external Palomar publication.
   - After all required checks and reviews pass, merge `kind:work-unit` PRs autonomously and close the issue after Lane E integration. File engineering follow-ups as `kind:debt` and suspected source errors as `source:erratum`. Never auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal`.
   - Any agent with GitHub permission to label and close Hub issues may reconcile a completed work unit it discovers, regardless of lane or original claimant. Follow [the post-integration checks](okf/automation/parallel-workflow.md#reconciling-open-work-units) before closing. Lane E retains exclusive responsibility for hub integration.
6. **Keep hand-written OKF minimal (Capstone-only Blueprint + Generated Inventory)**:
   - Do **not** hand-transcribe every file or helper lemma into `okf/blueprint/*.md` or `okf/log.md`. Hand-maintained Blueprint files track only **capstone theorems, milestones, and Model/Hypotheses correspondence tables**.
   - Exhaustive per-file/per-declaration indexing is generated mechanically into `okf/generated/inventory.json` via `python scripts/sync_inventory.py` (run by Lane E on submodule sync).

## 3. Required Verification Before Finishing a Task

```sh
python scripts/sync_inventory.py
python scripts/check_okf.py
```
