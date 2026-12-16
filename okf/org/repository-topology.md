---
type: architecture
title: Multi-Repository Organization Topology & Palomar Units
description: Blueprint for creating fresh code repositories under a shared GitHub Organization while keeping synthetic-and-analytic-higher-categories as a pure OKF + integration hub.
status: active-design
tags:
  - org
  - submodules
  - palomar
  - lake
  - rzk
updated: "2026-12-17"
---

# Multi-Repository Organization Topology (Option A)

To scale toward **Higher Topos Theory (HTT)** and **Higher Algebra (HA)** with multiple human contributors and autonomous LLM agents, each major layer lives in its own fresh repository under the shared GitHub Organization, and `synthetic-and-analytic-higher-categories` mounts them under `external/`.

## Planned Organization Repositories (`higher-category-formalization`)

GitHub Organization: `https://github.com/higher-category-formalization`

| Repository (Org) | Mount Path in Hub | Role & Mathematical Scope | Toolchain / Dependencies | Palomar Unit |
|---|---|---|---|---|
| [directed-type-theory](https://github.com/higher-category-formalization/directed-type-theory) | `external/directed-type-theory` | Phase III C1, proof extraction and model reconstruction, with the earlier split and coherent papers and the companion reading editions `tiny`, `algorithms`, `transfer`, `cat-universe`, `presentability` and `operads` (paper-level, audited separately). [Formalization routing](../blueprint/directed-type-theory/index.md) under [#1587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1587) | Markdown / OKF, no build dependency | N/A (research) |
| `synthetic-and-analytic-higher-categories` *(this repo)* | *(root)* | Pure OKF Bilingual Blueprint (HTT/HA/Bridge), Open Problems, drift checker, LLM workspace | Python 3 (stdlib only) | N/A (meta-repo) |
| `rzk-shott` | `external/rzk-shott` *(live, Public)* | Consolidated sHoTT foundation: HoTT, Segal/Rezk, covariant closures, `triangulated/` (`♭`/`ᵒᵖ`, tiny interval, directed univalence `S-is-rezk-II`) | `rzk` | N/A (Rzk) |
| `rzk-formalizations` | `external/rzk-formalizations` *(live, Public)* | Synthetic $(\infty,1)$-categories, limits, Kan extensions, Fubini, fibrations, Quillen A/B, descent & marked localization | `rzk` + `sHoTT` | N/A (Rzk) |
| `lean-formalizations` | `external/lean-formalizations` *(live, Public)* | Analytic $(\infty,1)$-categories in Lean 4 / Mathlib: quasicategories, Complete Segal Spaces, model comparisons | Lean 4 (`v4.35.0`) + Mathlib | **Primary Analytic Palomar repo** (per-milestone `Challenge`/`Solution`) |
| `rzk-lean-core` | `external/rzk-lean-core` *(live, Public)* | [Standalone Rzk compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) + universe-stratified `RzkCore` verifier (strictly Mathlib-free) + Path 2 `CCTTWithShapes` direct semantics & bisimplicial soundness bridge | Lean 4 (`v4.35.0`; `RzkCore` Mathlib-free) | **Independent Metatheory Palomar repo** |
| `higher-topos-theory` *(book repo)* | `external/higher-topos-theory` *(live, Public)* | Full-book formalization of Lurie's *Higher Topos Theory* (IAS April 9, 2017 edition, Ch. 1–7 & App. A, 1,730-item ledger) | Lean 4 (`v4.36.0`) + Mathlib | Book-level formalization repo |
| `hcf-status-service` *(infra)* | *(standalone service; not a proof submodule)* | Live Cloudflare Workers + Durable Object status & atomic lease service (`https://hcf-status-service.evenstar.workers.dev`) | TypeScript / Wrangler | N/A (Infra) |

### Dependency Direction (`Foundational Formalizations → Book Repos`)

Core formalization libraries (`rzk-shott`, `rzk-formalizations`, `lean-formalizations`, `rzk-lean-core`) sit at the bottom; book-scale formalization repositories (`higher-topos-theory`, and future `higher-algebra`, `condensed-math`, etc.) reference and depend on them—never the reverse. Once a new book repo has an initial commit on `main`, mount it under `external/<repo>` and add a hub link in its `README.md`.

## Why Fresh Independent Org Repositories Beat a Monorepo at HTT/HA Scale

1. **Build & CI isolation**: `rzk-lean-core`'s `RzkCore` compiles in seconds with zero Mathlib; `lean-formalizations` uses Mathlib caches independently; Rzk repos run `rzk typecheck` without touching Lean.
2. **Clean Palomar submissions**: Palomar snapshots a single public GitHub repo + commit SHA with `Challenge`/`Solution`, `comparator.json`, `formalization.yaml`, and zero custom axioms. Keeping Analytic theorems (`lean-formalizations` / future `lean-htt`, `lean-ha`) separate from Metatheory (`rzk-lean-core`) allows each proved milestone to be registered independently.
3. **Scalable chapter-level splitting**: When Analytic HTT or HA grows large, splitting out `lean-htt` or `lean-ha` as new Org repos only adds a Lake dependency and one submodule entry in `external/`—the OKF Blueprint structure in `okf/blueprint/` never changes.
4. **Contributor permissions**: Collaborators receive `Write` access to the exact repositories they work on (e.g., Rzk only, Analytic Lean only, Metatheory only, or all) with PR-gated `main` branches.

## Mounted Submodules Status

All Organization repositories are **Public**. Currently mounted under `external/`:
- `external/rzk-shott` (`https://github.com/higher-category-formalization/rzk-shott`)
- `external/rzk-formalizations` (`https://github.com/higher-category-formalization/rzk-formalizations`)
- `external/lean-formalizations` (`https://github.com/higher-category-formalization/lean-formalizations`)
- `external/rzk-lean-core` (`https://github.com/higher-category-formalization/rzk-lean-core`)
- `external/higher-topos-theory` (`https://github.com/higher-category-formalization/higher-topos-theory`)
