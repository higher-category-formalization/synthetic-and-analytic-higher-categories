# `synthetic-and-analytic-higher-categories`

**OKF Knowledge Hub & Bilingual Blueprint** for a multi-repository GitHub Organization formalizing **Higher Topos Theory (HTT)**, **Higher Algebra (HA)**, and the **synthetic (Rzk / sHoTT) ↔ analytic (Lean 4 / Mathlib)** bridge.

This repository intentionally holds **no Lean or Rzk proof code directly**. All code lives in dedicated Organization repositories mounted as submodules under `external/` so each layer has independent CI, permissions, build times, and Palomar submission units.

## Project Activity

<!-- member-activity:start -->
*Updated Dec 12, 2026 at 02:34 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Higher Topos Theory in Lean | Proved [the anodyne criteria for joined pushouts](https://github.com/higher-category-formalization/higher-topos-theory/pull/81) and tested [the public join API through the Book’s root import](https://github.com/higher-category-formalization/higher-topos-theory/pull/64). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Shared Lean foundations for HTT | Reused [shared right lifting for Book overcategories](https://github.com/higher-category-formalization/higher-topos-theory/pull/77) and prioritized [fixes that unblock reuse across repositories](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/641). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Quasicategories and fibrations in Lean | Proved [pullback gluing for relative overcategories](https://github.com/higher-category-formalization/lean-formalizations/pull/389) and [extended cone vertices over triangles](https://github.com/higher-category-formalization/lean-formalizations/pull/383). | [Keima](https://github.com/Yonoha) |
| Cisinski’s quasicategory foundations | Constructed [the right adjoint to simplicial slice pullback](https://github.com/higher-category-formalization/lean-formalizations/pull/410) and showed [how smoothness behaves under simplicial opposition](https://github.com/higher-category-formalization/lean-formalizations/pull/407). | [Keima](https://github.com/Yonoha) |
| Filtered colimits and presentability | Proved [closure under strict κ-filtered colimits](https://github.com/higher-category-formalization/lean-formalizations/pull/266) and characterized [κ-right exact product projections](https://github.com/higher-category-formalization/lean-formalizations/pull/303). | [Keima](https://github.com/Yonoha) |
| Higher Topos Theory in Rzk | Proved [the common-apex pullback for pushout descent](https://github.com/higher-category-formalization/rzk-formalizations/pull/5) and [established descent along the right leg](https://github.com/higher-category-formalization/rzk-formalizations/pull/20). | [Keima](https://github.com/Yonoha) |
| Stable categories and Higher Algebra | Constructed [the right fibration of zero-based mapping loops](https://github.com/higher-category-formalization/lean-formalizations/pull/385) and [classified based loops through chosen pullbacks in Rzk](https://github.com/higher-category-formalization/rzk-formalizations/pull/104). | [Keima](https://github.com/Yonoha) |
| Algebraic K-theory | Specified [the connective Waldhausen construction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/91) and [BGT exactness and corepresentability](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/95). | [Keima](https://github.com/Yonoha) |
| Rzk–Lean model comparison | Characterized [Reedy fibrations by exterior pushout-product lifting](https://github.com/higher-category-formalization/lean-formalizations/pull/409) and proved [preservation of selected pullbacks by zero row and coherent nerve](https://github.com/higher-category-formalization/lean-formalizations/pull/406). | [Keima](https://github.com/Yonoha) |
| Rzk Core and semantics | Traced [dependencies in the pinned Rzk corpus](https://github.com/higher-category-formalization/rzk-lean-core/pull/15) and [linked the verification roadmap to the first model transports](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/716). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| sHoTT tooling | Restored [modal typechecking and formatting checks](https://github.com/higher-category-formalization/rzk-shott/pull/1) for the sHoTT library. | [Ryoji](https://github.com/kotonagusi) |
| Hub integration and automation | Refreshed the formalization dashboard and made [indexing of Unicode Lean declarations consistent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/632). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
<!-- member-activity:end -->

## Formalization Progress

<!-- formalization-progress:start -->
**Organization roadmap** `█████████▋░░░░░░░░░░` **48.1%** (13 / 27) of selected Blueprint milestones

[Project milestones, book roadmaps, and Lean HTT chapter coverage](okf/generated/progress.md) · [Work queues and research](okf/generated/progress.md#work-queues) · [Rzk evidence and example](okf/generated/progress.md#rzk-verification-evidence)
<!-- formalization-progress:end -->

## Repository Layout

```text
synthetic-and-analytic-higher-categories/
├── okf/                                 # Open Knowledge Format bundle (strictly separate from source code)
│   ├── index.md                         # Root agent/human entry point
│   ├── log.md                           # Chronological change log
│   ├── org/                             # Multi-repo GitHub Organization topology, licensing & citation
│   ├── automation/                      # Parallel LLM workflow, GitHub Issues queue & adversarial review protocol
│   ├── blueprint/                       # Mathematical-first Bilingual Blueprint (00 Foundations → 04 HA → 05 Bridge)
│   ├── open-problems/                   # Tracked Path 2 (CCTT) mathematical & metatheoretic open problems
│   └── references/                      # Optional external Lean 4 / HTT prior-art catalog
├── external/                            # Mounted GitHub Organization submodules
│   ├── rzk-shott/                       # Org: consolidated sHoTT + triangulated/diruniv
│   ├── rzk-formalizations/              # Org: synthetic (∞,1)-categories, fibrations, Quillen A/B, descent & localization
│   ├── lean-formalizations/             # Org: Analytic Lean 4 (Quasicategories, CSS, HTT, HA)
│   ├── rzk-lean-core/                   # Org: Mathlib-free RzkCore + Path 2 CCTT Semantics
│   └── higher-topos-theory/             # Org: Full-book formalization of Lurie's HTT (Lean 4 v4.36.0 + Mathlib)
├── scripts/
│   └── check_okf.py                     # Mechanical OKF + Rzk/Lean declaration drift & Palomar hygiene checker
└── AGENTS.md                            # Instructions for LLM agents navigating this hub
```

## Quick Start

```sh
git clone --recurse-submodules <repo-url>
cd synthetic-and-analytic-higher-categories

# Verify OKF frontmatter, internal links, and declaration references across mounted submodules
python scripts/check_okf.py
```

Start navigating at [`okf/index.md`](okf/index.md).

## LLM Orchestration

This Organization is designed for parallel multi-agent formalization across 4 independent production lanes (`lane:rzk`, `lane:lean`, `lane:core`, `lane:blueprint`) plus a serial hub Integrator (`lane:integrator`), coordinated via GitHub Issues and gated by an independent **Adversarial Statement-Fidelity Reviewer**.

To launch a parallel **Orchestrator** session (Codex, Antigravity, Claude Code, etc.), paste:

```text
Read AGENTS.md and okf/automation/prompts.md, then act as the Orchestrator for higher-category-formalization.
```

To launch an **Autonomous End-to-End Formalization Burner** (creates/claims Issues, writes code, dispatches a fresh independent Adversarial Reviewer subagent, merges on `PASS`, syncs the hub, and loops), paste:

```text
Read AGENTS.md and okf/automation/prompts.md (Section 9), then run as an Autonomous End-to-End Formalization Burner for higher-category-formalization.
```

- Canonical prompts (Orchestrator, Workers, Adversarial Reviewer, Integrator): [`okf/automation/prompts.md`](okf/automation/prompts.md)
- Parallel workflow & GitHub Issues claim protocol: [`okf/automation/parallel-workflow.md`](okf/automation/parallel-workflow.md)
- Adversarial statement review & human escalation policy: [`okf/automation/adversarial-review.md`](okf/automation/adversarial-review.md)
- Hard invariants & agent entry point: [`AGENTS.md`](AGENTS.md)

## Project Founders

- **Keima Akasaka** ([keima-akasaka.pages.dev/en](https://keima-akasaka.pages.dev/en) · [GitHub `@Yonoha`](https://github.com/Yonoha) · [ORCID `0009-0004-0810-1209`](https://orcid.org/0009-0004-0810-1209)) — Chiba University
- **Ryoji Hirayama** ([hirym.com](https://hirym.com) · [GitHub `@kotonagusi`](https://github.com/kotonagusi) · [ORCID `0009-0000-0567-5793`](https://orcid.org/0009-0000-0567-5793)) — Graduate School of Mathematics, Nagoya University

## Citation & Licensing

- **Citation**: Use [`CITATION.cff`](CITATION.cff) (or [`REFERENCES.bib`](REFERENCES.bib)) and include the exact commit SHA together with the relevant submodule and underlying mathematical sources.
- This Hub uses the [MIT License](LICENSE). Each project under `external/` has its own terms. See the [per-repository license matrix](okf/org/licensing-and-citation.md) and check the license and source notices at the revision you use.
