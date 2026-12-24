---
type: reference
title: Mechanical Verification Gates & Prior-Art Audit
description: Exact CLI commands and pass criteria for every automation lane across Rzk, Lean 4, RzkCore, and the OKF Knowledge Hub.
status: active
tags:
  - automation
  - verification
  - ci
  - palomar
updated: "2026-12-14"
---

# Mechanical Verification Gates

No PR may receive `PASS` from an adversarial reviewer or be merged to `main` unless every applicable mechanical gate below succeeds cleanly.

Mechanical success is one input to [independent review](../workflows/adversarial-review.md#two-independent-judgments). It cannot establish source applicability. Record any trusted input, supplied model law or open mathematical premise even when all builds and axiom checks pass.

## Lane A — Synthetic Rzk (`rzk-formalizations`, `rzk-shott`)

```sh
rzk typecheck
```

- Exit code `0` with no typechecking errors.
- No unintended `#postulate` additions.
- Formatting matches repository conventions (`.editorconfig` / `.prettierrc.json` if present).
- Never inject OKF YAML frontmatter into `.rzk.md` files.

## Lane B — Analytic Lean (`lean-formalizations`, `higher-topos-theory`)

For Book work follow the [Book checks](../../../external/higher-topos-theory/AGENTS.md) on its own lock, including ledger verification and public root import regressions. Verify shared declarations at the Book revision.

For Shared run `lake build` on its own lock.

### Book builds

Follow the selected Book revision. With [generated roots](https://github.com/higher-category-formalization/higher-topos-theory/pull/1894), Workers run `python3 tools/generate_root.py --write` in a clean disposable checkout and leave the generated root out of their commits. Add new root tests under `tests/PublicAPI/<Chapter>/<Module>.lean`, importing only `HigherToposTheory`. Keep the legacy aggregate unchanged. Integration regenerates and commits the combined root before freezing the final verification SHA. Run `python3 tools/generate_root.py --check` on that commit. Older revisions without the generator retain their own root procedure.

For the required Book checks run `lake --wfail build` and `lake env lean tests/AxiomAudit.lean`. Report each result separately. Neither Python CI nor a targeted check replaces these gates. Link the [build result](../workflows/builds.md#from-request-to-result) rather than repeating an equivalent run.

### Common Lean checks

- Exit code `0` with **zero errors and zero warnings** on modified modules.
- **Zero `sorry`**, **zero `admit`**, **zero custom `axiom`**.
- For every new main theorem `T`, verify via a scratch check or review check that `#print axioms T` outputs only a subset of `{propext, Classical.choice, Quot.sound}`.
- Commit `lake-manifest.json` whenever dependencies change.

## Lane C — Metatheory / Bridge (`rzk-lean-core`)

```sh
lake build
```

- Exit code `0` with **zero errors and zero warnings**.
- **Strict `RzkCore` purity**: zero `import Mathlib` anywhere under `RzkCore/` (enforces fast iteration and minimal TCB).
- **Zero `sorry`**, **zero custom `axiom`** (in particular, do not introduce unproven type-constructor injectivity axioms; see [Normalization & Injectivity Open Problem](../../open-problems/normalization-and-tope-conversion.md)).
- Verify `#print axioms` on soundness theorems (`verifyTopeCert_sound`, future `verify_sound`, `IsSoundModel` instances).

For [compiler changes](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090), run the changed path on a real input and a focused failure case. Check the actual judgment or reason for rejection. Once the CLI exists, check exit status and diagnostics on files without external parsers or prepared captures. Use the built `rzk-check` and the scripts for the changed path. Run the fresh-clone [`tests/source/Install.sh`](https://github.com/higher-category-formalization/rzk-lean-core/blob/main/tests/source/Install.sh) only when the toolchain, `lakefile`, driver, installation steps, checkout attributes or runtime dependencies of the installed binary change. Give the runnable command, supported fragment, trusted steps and exact theorem or remaining proof obligation. Keep provisional results distinguishable from verified claims.

Use the [deferred cases](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705) once the affected feature works. Exercise relevant cases before claiming rule coverage. An unsupported input or unrelated parse error gives no evidence for a typing rule. Full historical replay and legacy behavior matching are outside the merge gate. Preserve the build, purity, axiom and [independent review](../workflows/adversarial-review.md#4-lane-c-repository-review) requirements for every affected change.

For Bridge changes build both the root and downstream Bridge package with their respective locks.

## Blueprint and Integration — OKF Hub (`synthetic-and-analytic-higher-categories`)

With all Hub pins mounted, run `python scripts/sync_inventory.py` and `python scripts/check_okf.py`. Both must exit 0. Inspect the generated diff.

The [OKF checker](../../../scripts/check_okf.py) verifies source separation, required frontmatter (type, title, description), relative links, mounted Lean and Rzk declarations and the ban on `sorry` and custom `axiom` in mounted Lean sources.

## External Prior-Art Reuse Checklist

Before porting or adapting code from any external repository listed in [External Lean 4 Prior Art](../../references/lean-infty-prior-art.md):

1. Check the [per-repository policy](../../org/licensing-and-citation.md) and actual licenses at the source and destination revisions. For `MIT OR Apache-2.0` material, record the option selected. Check compatibility and preserve the required notices for all third-party portions separately.
2. **Toolchain & dependency compatibility**: Builds cleanly on our pinned `lean-toolchain` without pulling conflicting forks.
3. **Clean-room soundness check**: Zero `sorry`, zero custom `axiom`, and verified `#print axioms` on every ported theorem.
4. **Attribution**: Cite the upstream repository URL, commit SHA, and author in the module docstring and PR body.
