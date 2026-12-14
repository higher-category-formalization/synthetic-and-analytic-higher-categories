## Work Unit Metadata (For Adversarial Reviewer & Lane E Integrator)

- **Hub Issue**: `higher-category-formalization/synthetic-and-analytic-higher-categories#<issue-number>`
- **Lane**: `lane:rzk` | `lane:lean` | `lane:core` | `lane:blueprint` | `lane:integrator`
- **Blueprint Topic**: `okf/blueprint/<file>.md`
- **Target** — <edition, exact locator or versioned rule and pinned counterpart `path::decl`>

## Declarations Added / Updated

```yaml
# Copy-ready for OKF Blueprint rzk_refs / lean_refs
- external/<repo>/<path>::<declaration_name>
```

## Model & Hypotheses Diff vs Source

- **Model**: <Synthetic sHoTT / Quasicategory / Complete Segal Space / CCTTWithShapes / N/A>
- **Local claim** — <precise hypothesis and conclusion, actual verification stage>
- **Source applicability proposed for review** — <Source-faithful / Conditional / Unverified / N/A>
- **Comparison** — <construct inputs from the source alone, compare modes, universes, coherent choices and conclusions in each direction>
- **Open premises** — <trusted parameters or missing comparisons, Issues and affected consumers>
- **Non-Trivial Witness / Sanity Check**: <brief note showing hypotheses are non-vacuous>

## Mechanical Verification Gates

- [ ] `rzk typecheck` passed (Lane A)
- [ ] `lake build` passed with 0 errors and 0 warnings (Lanes B/C)
- [ ] Zero `sorry`, zero custom `axiom`, `#print axioms` verified (Lanes B/C)
- [ ] `RzkCore` remains strictly Mathlib-free (Lane C)
- [ ] `python scripts/check_okf.py` passed (Lanes D/E)

## External Prior-Art & License Disclosure

- **External prior art consulted/adapted**: <None OR repo URL + commit SHA + license audit result>
- **AI assistance disclosure**: <Tool/model used, for Palomar `formalization.yaml` provenance>
