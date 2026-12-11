---
type: workflow
title: Adversarial Statement-Fidelity Reviewer Protocol
description: Independent checks for vacuity, hidden hypotheses and statement drift, including agent review of Lane C soundness decisions.
status: active
tags:
  - automation
  - adversarial-review
  - statement-fidelity
  - palomar
updated: "2026-12-12"
---

# Adversarial Statement-Fidelity Reviewer Protocol

Human maintainers cannot manually audit every theorem statement across Higher Topos Theory and Higher Algebra. Instead, every PR in Lanes A, B, and C must pass an **independent Adversarial Reviewer Agent** whose explicit job is to **try to reject the PR** by finding mathematical, logical, or specification flaws in the formalized statements and definitions.

## 1. Independence Requirements

To prevent confirmation bias:
1. **Fresh context**: The reviewer MUST run in a brand-new conversation/subagent session that did **not** write the proof.
2. **Read the code, not just the PR summary**: The reviewer must inspect the actual `.lean` or `.rzk.md` diff AND trace every custom definition transitively used in the theorem statement (never trust prose claims alone).
3. **Cross-model diversity (recommended)**: When available, run the adversarial reviewer on a different model family or higher reasoning effort than the worker that authored the PR.

---

## 2. Five Mandatory Adversarial Attack Vectors

The reviewer must systematically attempt all five attacks on every exported theorem and definition in the PR:

### Attack 1 — Vacuity & Degeneracy Check
- Try to prove that the theorem's hypotheses are **unsatisfiable** or satisfied **only by trivial objects** (e.g., empty types, discrete groupoids, terminal categories, `Empty` diagrams).
- **Mandatory witness test**: Verify (either from an existing test/example in the PR or by checking mentally/mechanically) that a **non-trivial mathematical instance** (e.g., a non-discrete $(\infty,1)$-category, a non-trivial functor/fibration) actually satisfies the stated hypotheses.

### Attack 2 — Silent Hypothesis Inflation (Source Fidelity)
- Compare every argument, universe parameter, typeclass, smallness condition, fibrancy assumption, and `#assume` axiom against the cited source (Lurie HTT/HA/Kerodon, GWB, CCW, or the synthetic Rzk counterpart).
- Flag any **undisclosed extra hypothesis** (e.g., assuming `IsDiscrete`, strict equality instead of equivalence/homotopy, `Fintype`, extra `Rezk` completeness where only `Segal` is needed, or unstratified `U : U` in `RzkCore`).
- Extra hypotheses are acceptable **only** if explicitly disclosed in both the PR handoff block and the OKF Blueprint's `Hypotheses` column, with a follow-up issue opened for the full-generality version.

### Attack 3 — Weakened, Tautological, or Stubbed Conclusion
- Inspect every predicate and structure appearing in the conclusion—**unfolding definitions transitively**:
  - Catch placeholder predicates (`:= True`, trivial `Prop` wrappers, dummy fields).
  - Catch weakened statements (e.g., constructing a mere map instead of an equivalence `Equiv` / `IsIso`, forgetting naturality/coherence, proving a statement only on objects instead of full functoriality).
  - Verify the theorem actually connects to the shared definitions of the repository rather than defining a parallel private copy of `Quasicategory`, `IsFinal`, `KanExtension`, etc.

### Attack 4 — Axiom, `sorry`, and Proof-Relevance Hygiene
- **Lean (`lean-formalizations`, `rzk-lean-core`)**:
  - Confirm `0 sorry`, `0 admit`, `0 custom axiom` (including no hidden `axiom` for type-constructor injectivity, no `unsafe`, no `implemented_by` cheating).
  - Confirm `#print axioms <decl>` for every main theorem uses **only** Lean's standard Palomar-permitted axioms (`propext`, `Classical.choice`, `Quot.sound`).
  - Confirm `RzkCore` has **zero `Mathlib` imports**.
- **Rzk (`rzk-formalizations`, `rzk-shott`)**:
  - Confirm no `#postulate` was smuggled in outside explicitly tracked foundational postulates.
  - Check whether `#assume` axioms (`FunExt`, `WeakFunExt`, `ExtExt`, univalence) are minimal and match the file header / Blueprint notes.

### Attack 5 — External Prior-Art & License Audit
- If the PR adapts ideas or code from any external repository in [External Lean 4 Prior Art](../references/lean-infty-prior-art.md):
  - Confirm compatibility against the actual license grants at the pinned revisions and the [per-repository policy](../org/licensing-and-citation.md). For a dual license, verify which option was chosen and which portions it covers. Check third-party terms and attributions separately.
  - Confirm attribution/citation is recorded in file docstrings and PR description.
  - Confirm no unverified axioms or `sorry` were inherited from the external source.

---

## 3. Structured Reviewer Output & Verdicts

The adversarial reviewer posts a structured comment on the PR/Issue containing:

```markdown
## Adversarial Statement-Fidelity Review

- **Reviewed PR / Commit**: `<repo>#<pr>` (`<sha>`)
- **Mechanical Gates**: PASS / FAIL (`rzk typecheck` / `lake build` / `#print axioms`)
- **Attack 1 (Vacuity & non-trivial witness)**: PASS / FAIL — <brief evidence>
- **Attack 2 (Source fidelity & hypotheses)**: PASS / FAIL — <exact diff vs source>
- **Attack 3 (Conclusion & transitive defs)**: PASS / FAIL — <unfolded defs checked>
- **Attack 4 (Axioms / sorry / RzkCore purity)**: PASS / FAIL — <`#print axioms` output>
- **Attack 5 (Prior-art & license)**: PASS / N/A / FAIL
- **Verdict**: `PASS` | `CHANGES_REQUESTED` | `ESCALATE_TO_HUMAN` (§5 only)
- **Blocking Findings**: <numbered list or "None">
```

---

## 4. Lane C repository review

Agents decide Lane C repository work, including the initial fragment in Hub #5 and the full verification work in #530. This section supersedes older review boilerplate in issues, comments and handoffs. Keep any substantive objections open until resolved. Never request human approval or use `review:needs-human` for these decisions.

1. **Classify the diff.** One fresh independent reviewer runs §§1–3. Require a second fresh agent, independent of both author and first reviewer, for changes to trusted rules, checker acceptance, foundational model APIs or soundness assumptions, including choices about open problems. If the scope is unclear, use both reviewers.
2. **Challenge the change.** The second agent checks the changed contract against the source and its consumers. Trace the assumptions from accepted inputs to the result. Try a counterexample or rejected case alongside a valid witness. Record evidence, remaining obligations and a verdict on the same commit. A missing proof required by the issue, a weakened target or a circular model assumption blocks the PR even if disclosed.
3. **Decide on the current head.** The coordinator keeps `review:adversarial-pending` while reports are missing unless a reviewer raises a blocking finding. Any blocking finding means `CHANGES_REQUESTED`. Only the combination of all required `PASS` reports on the exact head, successful [mechanical gates](verification-gates.md) and resolution of all objections permits autonomous merge. Record the head SHA and reviewer roles. Re-run checks and reviews after a push. Respect repository protections.
4. **Resolve disagreements.** After three unsuccessful rounds, dispatch a fresh independent agent to isolate the disputed premise and propose a discriminating test or proof. A resolution still requires the checks and reviews above. If unresolved, keep the PR unmerged, mark the work unit `status:blocked`, link a focused follow-up with the evidence needed to resume, release the lease and continue independent work. Never waive a finding by majority vote or timeout.

## 5. Verdict actions and external approvals

For Lane C, apply these actions to the combined decision in §4. Public Palomar submission is a separate action. Its approval never gates an internal Lane C merge.

| Verdict | Labels Applied | Next Action | Human Needed? |
|---|---|---|---|
| **`PASS`** | `review:adversarial-passed` | For `kind:work-unit`: **agent-autonomous merge** into child `main` → **Lane E (Integrator)** → close Issue (`status:done`). Label engineering follow-ups `kind:debt` and suspected errors in the cited source `source:erratum`. | **No** |
| **`CHANGES_REQUESTED`** | `review:changes-requested` | Worker agent fixes all blocking findings, re-runs gates, and requests fresh re-review (max 3 rounds). | **No** |
| **`ESCALATE_TO_HUMAN`** (cases below only) | `review:needs-human` | Pause only the affected action (publication for Palomar) and ping maintainers (`@Yonoha` / `@kotonagusi`) with a concise 5-line decision brief. | **Yes** |

### Non-Blocking Debt Rule (Do Not Stall Throughput)

For Lane C this applies only after the agreed target and every condition in §4 are satisfied.
- Introducing a clean public definition or proving a result under an explicitly disclosed assumption does **not** block merge if all 5 attacks pass. Instead, merge and close the `kind:work-unit` issue, and open a non-blocking **`kind:debt`** issue for future generalization, equivalence proofs, or refactoring.
- Agents must **not** auto-close `kind:debt`, `kind:policy`, or `kind:book-proposal` issues without a resolving PR or explicit maintainer decision.

### When `ESCALATE_TO_HUMAN` Is Mandatory
1. Outside Lane C, unresolved worker–reviewer deadlock after three rounds.
2. Outside Lane C, trusted kernel or soundness-critical changes, including open-problem design forks.
3. **Palomar registry submission sign-off** (`Challenge.lean` / `formalization.yaml` public publication).
