## Work Unit Metadata (For Adversarial Reviewer & Lane E Integrator)

- **Hub Issue**: `higher-category-formalization/synthetic-and-analytic-higher-categories#<issue-number>`
- **Lane**: `lane:rzk` | `lane:lean` | `lane:core` | `lane:blueprint` | `lane:integrator`
- **Blueprint Topic**: `okf/blueprint/<file>.md`
- **Mathematical Source / Counterpart**: <Lurie HTT/HA/Kerodon ref and/or counterpart `path::decl`>

## Declarations Added / Updated

```yaml
# Copy-ready for OKF Blueprint rzk_refs / lean_refs
- external/<repo>/<path>::<declaration_name>
```

## Model & Hypotheses Diff vs Source

- **Model**: <Synthetic sHoTT / Quasicategory / Complete Segal Space / CCTTWithShapes / N/A>
- **Hypothesis Diff**: <"Exact match with source" OR list every stronger/weaker assumption explicitly>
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
