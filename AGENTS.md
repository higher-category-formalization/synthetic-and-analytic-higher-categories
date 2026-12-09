# Agent Guide (`synthetic-and-analytic-higher-categories`)

This repository is the **pure OKF Knowledge Hub & Bilingual Blueprint** (Option A) coordinating a multi-repository GitHub Organization across **Higher Topos Theory (HTT)**, **Higher Algebra (HA)**, **Rzk** (synthetic $(\infty,1)$-categories), and **Lean 4** (analytic $(\infty,1)$-categories + stratified Rzk Core & Path 2 CCTT semantics).

## 1. Start from OKF (Do Not Guess Structure)

Always begin by traversing the Open Knowledge Format bundle rooted at `okf/index.md`:
- `okf/index.md` → hub overview and entry points
- `okf/org/repository-topology.md` → Organization repository boundaries, submodule mounts, and Palomar units
- `okf/blueprint/index.md` → mathematical-first Bilingual Blueprint (`00` Foundations through `04` Higher Algebra and `05` Rzk Core / CCTT Semantics)
- `okf/open-problems/index.md` → tracked Path 2 mathematical & metatheoretic open problems
- `okf/log.md` → chronological record of decisions and milestones

## 2. Hard Invariants

1. **Pure OKF Hub (Option A)**: Do not add Lean (`lean/`) or Rzk (`src/`) proof source trees directly to this hub repository. Formalization code belongs in its dedicated Organization repository mounted under `external/`.
2. **Strict OKF / source separation**: Never place `.rzk.md` or `.lean` files inside `okf/`, and never inject OKF frontmatter into literate `.rzk.md` files inside `external/`.
3. **Submodule boundaries**: Treat every repo under `external/` as an upstream/Org repository with its own branches, PRs, and CI. Do not make uncoordinated edits inside submodules unless explicitly preparing a branch/PR for that repository.
4. **Palomar hygiene for Lean Org repos (`external/lean-*`, `external/rzk-lean-*`)**:
   - No `sorry` or custom `axiom` declarations on `main`.
   - Represent unproved obligations as `Prop` / `structure` specs or OKF entries in `okf/open-problems/`.
   - Keep `RzkCore` strictly Mathlib-free inside `rzk-lean-core`.
5. **Keep OKF synchronized**: Whenever a submodule adds, renames, or proves a referenced declaration (or when Org repo URLs replace pre-Org seeds), update the corresponding `okf/blueprint/*.md` topic file and `okf/log.md`.

## 3. Required Verification Before Finishing a Task

```sh
python scripts/check_okf.py
```
