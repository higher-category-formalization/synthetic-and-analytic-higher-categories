---
type: index
title: Synthetic and Analytic (∞,1)-Category Theory — OKF Hub
description: Root Open Knowledge Format (OKF) entry point for a multi-repository GitHub Organization formalizing Higher Topos Theory (HTT), Higher Algebra (HA), and the synthetic (Rzk) ↔ analytic (Lean 4) bridge.
tags:
  - okf
  - higher-topos-theory
  - higher-algebra
  - rzk
  - lean4
  - bilingual-blueprint
updated: "2026-12-15"
---

# `synthetic-and-analytic-higher-categories` — OKF Knowledge Hub

This repository is a **pure OKF + integration hub (Option A)** for a multi-repository GitHub Organization aiming to formalize large-scale higher mathematics—**Higher Topos Theory (HTT)**, **Higher Algebra (HA)**, and their foundations—across both **synthetic** (mRsk and the existing Rzk / sHoTT libraries) and **analytic** (Lean 4 / Mathlib) formalizations, connected by a **stratified Rzk Core verifier and Path 2 (CCTT) direct semantics**. Track 05 also aims to deliver a [standalone mRsk compiler in Lean 4](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) with a proof of soundness for accepted source declarations.

## Core Architectural Principle

**Separate the mathematical map (`okf/`) from code ownership and build units (`external/*` submodules).**

- `okf/` is organized by **mathematical structure** (Foundations & Models → Basic $(\infty,1)$-Categories → Fibrations & Straightening → Presentability & HTT → Higher Algebra → Rzk Core & CCTT Semantics), NOT by the directory layout of any individual seed repo.
- Every code repository (Synthetic Rzk, Analytic Lean, Rzk Core / CCTT Semantics) lives as an **independent Org repository** with its own CI, permissions, build graph, and Palomar submission unit, mounted here under `external/` as a Git submodule.
- `.rzk.md` proof files and `.lean` source files stay strictly outside `okf/`.

## Entry Points

- [Directed type theory formalization](blueprint/directed-type-theory/index.md) — [Phase III](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/index.md), six areas and the [C1 implementation order](blueprint/directed-type-theory/implementation-roadmap.md).

- [Organization & Repository Topology](org/index.md) — Target GitHub Organization repo lineup, submodule mounting conventions, permissions, and Palomar submission units.
- [Founders, Licensing & Citation](org/licensing-and-citation.md) — Project founders, per-repo license matrix, upstream attribution notices, and citation standards.
- [Parallel LLM Automation Playbook](automation/index.md) — 5-lane parallel workflow, GitHub Issues task queue, Adversarial Statement-Fidelity Reviewer protocol, and mechanical verification gates.
- [Bilingual Blueprint (HTT / HA / Bridge)](blueprint/index.md) — Mathematical-first dependency graph tracking capstone Rzk/Lean declarations, models, and hypotheses (kept intentionally minimal).
- [Auto-Generated Declaration Inventory](generated/index.md) — Mechanically extracted exhaustive index (`inventory.json`) of all `.rzk.md` / `.lean` declarations across `external/*` (`python scripts/sync_inventory.py`).
- [Open Mathematical & Metatheoretic Problems](open-problems/index.md) — Tracked research problems around Path 2 (CCTT direct restriction semantics), universe hierarchies, strict stability, directed univalence, and normalization.
- [External References & Prior Art](references/index.md) — Optional external Lean 4 $(\infty,1)$-category / HTT formalizations (`SerrePositivity`, `lean4-simplicial`, `TauCeti`, `atoms-formal`, `infinity-cosmos`, Mathlib4) for comparison or audited reuse.
- [Change Log](log.md) — Chronological record of architectural decisions and milestones.
