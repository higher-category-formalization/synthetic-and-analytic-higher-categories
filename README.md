# `synthetic-and-analytic-higher-categories`

**OKF Knowledge Hub & Bilingual Blueprint** for a multi-repository GitHub Organization formalizing **Higher Topos Theory (HTT)**, **Higher Algebra (HA)**, and the **synthetic (Rzk / sHoTT) ↔ analytic (Lean 4 / Mathlib)** bridge.

This repository intentionally holds **no Lean or Rzk proof code directly**. All code lives in dedicated Organization repositories mounted as submodules under `external/` so each layer has independent CI, permissions, build times, and Palomar submission units.

## Project Activity

<!-- member-activity:start -->
*Updated Dec 11, 2026 at 22:55 JST*

| Project | Recent work | Contributors |
| --- | --- | --- |
| Higher Topos Theory in Lean | Constructed maps between [overcategories and their vertex fibers](https://github.com/higher-category-formalization/higher-topos-theory/pull/65) and documented how to [share Lean foundations across chapters](https://github.com/higher-category-formalization/higher-topos-theory/pull/60). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Higher Topos Theory in Rzk | Verified [cofinality for the inner horn and interval endpoints](https://github.com/higher-category-formalization/rzk-formalizations/pull/1) and proved a [pullback square for pushout descent](https://github.com/higher-category-formalization/rzk-formalizations/pull/5). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
| Quasicategories and fibrations in Lean | Proved the [cocartesian Kan-fiber criterion](https://github.com/higher-category-formalization/lean-formalizations/pull/375) and [Yoneda evaluation for representable mapping spaces](https://github.com/higher-category-formalization/lean-formalizations/pull/377). | [Keima](https://github.com/Yonoha) |
| Filtered colimits and presentability | Characterized [filtered nerves of posets](https://github.com/higher-category-formalization/lean-formalizations/pull/41) and worked on [closure under strict κ-filtered colimits](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/424). | [Keima](https://github.com/Yonoha) |
| Stable categories and Higher Algebra | Related [source loops to paths of squares in Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/516) and proved that the [twisted-arrow endpoint projection in Lean](https://github.com/higher-category-formalization/lean-formalizations/pull/378) is a right fibration. | [Keima](https://github.com/Yonoha) |
| Algebraic K-theory | Specified the [Waldhausen construction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/91) and [BGT corepresentability requirements](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/95) for connective K-theory. | [Keima](https://github.com/Yonoha) |
| Rzk–Lean model comparison | Specified the [zero-object comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/56) and proved [closure of complete Segal spaces under simplicial cotensors](https://github.com/higher-category-formalization/lean-formalizations/pull/374). | [Keima](https://github.com/Yonoha) |
| Rzk Core in Lean | Extended [cube substitutions under shape binders](https://github.com/higher-category-formalization/rzk-lean-core/pull/2) in the Mathlib-free verifier. | [Keima](https://github.com/Yonoha) |
| sHoTT tooling | Restored [modal typechecking and formatting checks](https://github.com/higher-category-formalization/rzk-shott/pull/1) for the sHoTT library. | [Ryoji](https://github.com/kotonagusi) |
| Hub integration and automation | Updated the [declaration inventory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/commit/3b0f06016b87e911c3add741b17b15da50cbc600) and added a [workflow for the three research pillars](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/commit/bfaf055d8188f6ec58c22eca491d183a75312121). | [Keima](https://github.com/Yonoha), [Ryoji](https://github.com/kotonagusi) |
<!-- member-activity:end -->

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
