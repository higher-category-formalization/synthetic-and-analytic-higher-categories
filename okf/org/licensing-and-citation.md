---
type: policy
title: Project Founders, Licensing Policy & Citation Guidelines
description: Authoritative registry of project founders, per-repository licensing across the higher-category-formalization Organization, upstream attribution notices, and citation standards.
status: active
tags:
  - org
  - founders
  - license
  - citation
  - palomar
updated: "2026-12-26"
---

# Project Founders, Licensing & Citation

## Project Founders

- **Keima Akasaka (赤坂 奎茉)**
  - Affiliation: Chiba University (ALDIC-PhD Program)
  - Website: <https://keima-akasaka.pages.dev/en>
  - GitHub: <https://github.com/Yonoha>
  - ORCID: <https://orcid.org/0009-0004-0810-1209>
  - Contact: `quasi.cosmoi@gmail.com`
- **Ryoji Hirayama (平山 諒次)**
  - Affiliation: Graduate School of Mathematics, Nagoya University
  - Website: <https://hirym.com>
  - GitHub: <https://github.com/kotonagusi>
  - ORCID: <https://orcid.org/0009-0000-0567-5793>

## Per-Repository License Policy

Because this Organization spans OKF documentation, Rzk libraries, and Lean 4 / Mathlib formalizations (including future Palomar submissions), each repository uses the license that best matches its ecosystem:

| Repository (`higher-category-formalization`) | License | Rationale & Notes |
|---|---|---|
| `synthetic-and-analytic-higher-categories` *(this OKF hub)* | **MIT** (`LICENSE`) | Permissive license for OKF blueprints, policies, and Python tooling; matches `rzk-formalizations`. |
| `rzk-formalizations` | **MIT** | Preserves existing MIT license from transferred `Yonoha/rzk-synthetic-category-theory` (Public). |
| `lean-formalizations` | `MIT OR Apache-2.0` for original contributions | Each recipient chooses either license for the original portions. Check the [scope notice](https://github.com/higher-category-formalization/lean-formalizations/pull/348) at the revision used. Third-party portions retain their upstream terms. |
| `higher-topos-theory` | Check the pinned revision | Consult the [upstream notices](https://github.com/higher-category-formalization/higher-topos-theory/tree/main/LICENSES) before reuse. |
| `higher-algebra` | [MIT](https://github.com/higher-category-formalization/higher-algebra/blob/main/LICENSE) | Covers original work and Lin’s contributed [catalog data](https://github.com/higher-category-formalization/higher-algebra/tree/main/catalog). The cited books and upstream dependencies retain their own terms. |
| `rzk-lean-core` | **Apache-2.0** *(recommended)* | Matches Lean 4 / Mathlib4 ecosystem and Palomar verification conventions. |
| `rzk-shott` | **Upstream notice required** | Derived from [`rzk-lang/sHoTT`](https://github.com/rzk-lang/sHoTT) (originating from [`emilyriehl/yoneda`](https://github.com/emilyriehl/yoneda); contributors listed in `src/CONTRIBUTORS.md`). As of 2026-12-10, upstream `rzk-lang/sHoTT` has **no `LICENSE` file** (`license: null`). Do **not** retroactively relicense upstream files; keep upstream contributor attribution intact and clarify licensing with upstream before redistributing publicly under a new license. |

### Reusing lean-formalizations in a book

Verify the top-level `LICENSE`, `LICENSE-MIT`, `LICENSE-APACHE` and relevant source notices at the commit you intend to use. If the selected revision predates the grant, locate an authorized revision that covers the material or obtain explicit permission. The policy table alone does not grant rights.

For example, a book can choose Apache-2.0 for the project's original material. When a module also contains adapted portions from Mathlib, atoms-formal or SerrePositivity, preserve the applicable notices and upstream terms for those portions. Record the source commit and the license choice in the reuse review.

## Third-Party & Upstream Attributions

- **Rzk proof assistant** (`rzk-lang/rzk`, Nikolai Kudasov et al.) — BSD-3-Clause.
- **sHoTT library** (`rzk-lang/sHoTT`, originated as a fork of `emilyriehl/yoneda`) — see `external/rzk-shott/src/CONTRIBUTORS.md`.
- **Lean 4 & Mathlib4** (`leanprover/lean4`, `leanprover-community/mathlib4`) — Apache-2.0.
- **Open Knowledge Format (OKF)** — vendor-neutral Markdown + YAML frontmatter specification.

## Citation Guidelines

1. **Citing this Hub / Blueprint**: Use the root [`CITATION.cff`](../../CITATION.cff) (GitHub "Cite this repository" widget) or the BibTeX entry `akasaka_hirayama_2026_synthetic_analytic_higher_categories` in [`REFERENCES.bib`](../../REFERENCES.bib), always recording the **full 40-character commit SHA**.
2. **Citing a specific formalized theorem**: Cite **both** the specific submodule repository + commit SHA / declaration permalink **and** the original mathematical source paper (Lurie HTT/HA, Riehl–Shulman, Buchholtz–Weinberger, Gratzer–Weinberger–Buchholtz, Cisinski–Cnossen–Walde, Najmaei–van der Weide–Ahrens–North, Weinberger, etc., collected in `REFERENCES.bib`).
3. For Palomar submissions, record the authorship, applicable SPDX license expression or selected option, AI assistance and provenance in `formalization.yaml`. Identify any third-party terms separately and link the relevant OKF Blueprint topic.
