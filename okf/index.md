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

Agents should start with the [task directory](automation/index.md). Read only the linked procedure and the evidence for your current scope.

# `synthetic-and-analytic-higher-categories` — OKF Knowledge Hub

This Hub coordinates synthetic and analytic formalization of higher mathematics, including [proof transfer](blueprint/synthetic-proof-transfer.md).

## Core Architectural Principle

**Separate the mathematical map (`okf/`) from code ownership and build units (`external/*` submodules).**

- `okf/` is organized by **mathematical structure** (Foundations & Models → Basic $(\infty,1)$-Categories → Fibrations & Straightening → Presentability & HTT → Higher Algebra → Synthetic mathematics), NOT by the directory layout of any individual seed repo.
- Every code repository (Synthetic Rzk, Analytic Lean, Rzk Core / CCTT Semantics) lives as an **independent Org repository** with its own CI, permissions, build graph, and Palomar submission unit, mounted here under `external/` as a Git submodule.
- `.rzk.md` proof files and `.lean` source files stay strictly outside `okf/`.

## Document status

Use the YAML frontmatter field `status` for the authority of a document. Topic tags describe subject matter. Status makes no assertion about mathematical correctness.

| Value | Use |
|---|---|
| `active` | Current guidance within the stated scope. |
| `archive-reference` | Retained evidence, examples or historical specifications available for reuse. |
| `obsolete` | A retired plan or requirement with no continuing force. |
| `superseded` | Replaced guidance. Link the successor prominently in the body. |

Only current guidance establishes requirements. Historical instructions, including imperatives inside archived pages, create no assignments, compatibility commitments or dependencies. Follow a successor before using replaced material. Cite the source and check applicability when reusing results.

When retiring a page, update its status, add a visible notice and correct inbound planning links, Issues and generated priorities. Split current guidance from historical material on mixed pages. Existing workflow values such as `open` and `in-progress` retain their local meaning. Neither a missing field nor a workflow label overrides current project goals.

## Entry Points

- [Current Track 05 goals](blueprint/synthetic-proof-transfer.md) · [Archived paper coverage](blueprint/directed-type-theory/index.md)

- [Organization & Repository Topology](org/index.md) — Target GitHub Organization repo lineup, submodule mounting conventions, permissions, and Palomar submission units.
- [Founders, Licensing & Citation](org/licensing-and-citation.md) — Project founders, per-repo license matrix, upstream attribution notices, and citation standards.
- [Parallel LLM Automation Playbook](automation/index.md) — Issue ownership, Staging and Integration, GitHub Issues task queue, Adversarial Statement-Fidelity Reviewer protocol, and mechanical verification gates.
- [Bilingual Blueprint (HTT / HA / Bridge)](blueprint/index.md) — Mathematical-first dependency graph tracking capstone Rzk/Lean declarations, models, and hypotheses (kept intentionally minimal).
- [Auto-Generated Declaration Inventory](generated/index.md) — Mechanically extracted exhaustive index (`inventory.json`) of all `.rzk.md` / `.lean` declarations across `external/*` (`python scripts/sync_inventory.py`).
- [Open Mathematical & Metatheoretic Problems](open-problems/index.md) — Tracked research problems around Path 2 (CCTT direct restriction semantics), universe hierarchies, strict stability, directed univalence, and normalization.
- [External References & Prior Art](references/index.md) — Optional external Lean 4 $(\infty,1)$-category / HTT formalizations (`SerrePositivity`, `lean4-simplicial`, `TauCeti`, `atoms-formal`, `infinity-cosmos`, Mathlib4) for comparison or audited reuse.
- [Change Log](log.md) — Chronological record of architectural decisions and milestones.
