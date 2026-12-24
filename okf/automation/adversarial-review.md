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
updated: "2026-12-24"
---

# Adversarial Statement-Fidelity Reviewer Protocol

Every PR in Lanes A, B and C needs independent adversarial review. Try to refute the mathematical claim and to find a caller who meets the source hypotheses but cannot use the result. Review the exact revision. A Lane D comparison or a change promoting a mathematical claim in the Hub also needs independent evidence for that claim. Routine pin updates can reuse the corresponding reports.

Record each required independent verdict on the Hub work unit, even when the detailed report lives elsewhere. Use one short comment per reviewer. Include the exact revision, the two judgments and the first unresolved premise. Link detailed evidence where required. Preserve all lane-specific reports, roles and escalation rules. Recheck after a push. A partial result cannot close the general claim.

```text
PR or deliverable URL | full head SHA | reviewer/session and role
Local correctness: PASS / FAIL / UNVERIFIED
Source applicability: PASS / PARTIAL / FAIL / UNVERIFIED / N/A (explain)
Scope, remaining premise or action, evidence link:
```

## 1. Independence Requirements

To prevent confirmation bias:
1. **Fresh context**: The reviewer MUST run in a brand-new conversation/subagent session that did **not** write the proof.
2. **Reconstruct the target first.** Read the original passage, including surrounding conventions, before adopting the author's formulation. Record a stable edition and locator, or a versioned specification for a new rule. Then inspect the actual diff and pinned definitions, including unchanged imports, hidden fields and instances used transitively in the statement. An Issue, generated summary or previous review alone cannot establish the target.
3. **Cross-model diversity (recommended)**: When available, run the adversarial reviewer on a different model family or higher reasoning effort than the worker that authored the PR.

### Shared GitHub accounts

Two sessions posting through one account can satisfy the independence requirement.
For each change, the reviewer must start fresh, have taken no part in writing that
change, and carry out the source-first review above. A second machine alone
establishes none of these facts. Apply the same test when the roles reverse.

Make the distinction visible on the Hub work unit. For example, add this line to
the report above, using short session labels without credentials or host details.

```text
Shared login | author A-17 | reviewer B-42 (fresh, no authorship) | full report URL
```

If the posting identity leaves independence unclear, ask for the session evidence
on the affected head. If independence cannot be established, obtain a fresh review.
A shared-account report cannot supply a separate GitHub approval where repository
rules require one. All existing gates, rechecks after pushes and reviewer counts
still apply.

---

## Two independent judgments

For [directed type theory](../blueprint/directed-type-theory/index.md), compare the pinned section and DTT row to the exact declaration and consumers. Test strict versus propositional computation, substitution under both sorts, varying boundaries, universes, flat quantification, the specified universal cell and which witnesses survive transfer. Record each applicable dependency and any remaining premise. Review a correction at its actual scope. Prior agent review of a research draft cannot replace this check. For C1 test later restrictions forcing a patch, coverage on chains, proof heights, typed endpoints and witness use where relevant. Check evidence reconstruction separately from recovering a term. Verify universality on the stated competitors before crediting an analytic application. Keep each PR review focused on its precise dependencies and claims. Use the [grouped comparison](issue-planning.md#directed-type-theory-revisions) for wider coverage across mounted results.

**Local correctness** asks whether the exact result follows under its stated assumptions. **Source applicability** asks whether a user starting with the cited hypotheses obtains the promised conclusion. Report both for each distinct claim. Group results only when their comparison and assumptions coincide.

| Source applicability | Evidence |
| --- | --- |
| **Source-faithful** | Give the construction of each input from the source assumptions and recover the requested conclusion in its intended model. Cite the checked comparisons or give a checkable argument for definitional translations. |
| **Conditional** | Identify the precise extra input, restricted scope or variant conclusion and the missing implication. Credit only the narrower statement. |
| **Unverified** | The source, definitions or comparison have not been established. Say what evidence is missing. This includes inherited results without a matching report. |

Use **N/A** only for work with no mathematical or specification claim. For an original result use its independently stated target. A source audit can accurately report a gap even when the theorem remains Conditional or Unverified. Typechecking, replay, interpretation in a model and applicability to the source theorem are distinct claims. Record the stage actually checked.

## 2. Five Mandatory Adversarial Attack Vectors

The reviewer must systematically attempt all five attacks on every exported theorem and definition in the PR:

### Attack 1 — Vacuity & Degeneracy Check
- Try to prove that the theorem's hypotheses are **unsatisfiable** or satisfied **only by trivial objects** (e.g., empty types, discrete groupoids, terminal categories, `Empty` diagrams).
- **Mandatory witness test**: Verify (either from an existing test/example in the PR or by checking mentally/mechanically) that a **non-trivial mathematical instance** (e.g., a non-discrete $(\infty,1)$-category, a non-trivial functor/fibration) actually satisfies the stated hypotheses.

### Attack 2 — Silent Hypothesis Inflation (Source Fidelity)
- Compare every argument, universe parameter, typeclass, smallness condition, fibrancy assumption, and `#assume` axiom against the cited source (Lurie HTT/HA/Kerodon, GWB, CCW, or the synthetic Rzk counterpart).
- Flag any **undisclosed extra hypothesis** (e.g., assuming `IsDiscrete`, strict equality instead of equivalence/homotopy, `Fintype`, extra `Rezk` completeness where only `Segal` is needed, or unstratified `U : U` in `RzkCore`).
- Compare the binders in order. Record ordinary vs flat or locked variables, variance, parameter dependencies, universe levels, resizing, admissible shapes and the model. Distinguish existence at each input from chosen operations, functoriality, strict stability and coherent families. Spell out any change from equality to equivalence.
- Start with **only** the source assumptions. Construct each required argument or exhibit the first missing one. Try a varying, non-discrete family. For example, projecting a vertex from a supplied family of universal cones over all ordinary diagrams and objects does not establish how to get that family from flat pointwise limits. Compare both directions of an equivalence and the definitions of its tests. See [#1387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387).
- Trace the first unresolved premise through the mounted declarations, [open problems](../open-problems/index.md), Issues and their decisions, including closed dependencies. Record which result consumes it. An inherited mismatch requires a new comparison at that use. Link the responsible work unit before handoff.

### Attack 3 — Weakened, Tautological, or Stubbed Conclusion
- Inspect every predicate and structure appearing in the conclusion—**unfolding definitions transitively**:
  - Catch placeholder predicates (`:= True`, trivial `Prop` wrappers, dummy fields).
  - Catch weakened statements (e.g., constructing a mere map instead of an equivalence `Equiv` / `IsIso`, forgetting naturality/coherence, proving a statement only on objects instead of full functoriality).
  - Verify the theorem actually connects to the shared definitions of the repository rather than defining a parallel private copy of `Quasicategory`, `IsFinal`, `KanExtension`, etc.

- Try to recover the conclusion by projecting an input field. If the target is a construction, check where that field is built. Check each change of model and keep objectwise, natural and coherent claims distinct. In a soundness theorem derive validity from the intended interpretation. Watch for the desired result hidden in an interpreter, record, typeclass or support parameter.

### Attack 4 — Axiom, `sorry`, and Proof-Relevance Hygiene

- Inventory reachable postulates, explicit parameters, trusted elaboration and model laws separately. A clean axiom report can coexist with a theorem parameter such as FunExt or a supplied sound interpretation. Check that all witnesses hold together at the same limits, context and judgment. For new rules compare a positive case with a nearby invalid one and test substitution and boundary behavior where relevant.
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

Post a structured report on the PR or Issue. Give both judgments on the exact head. If the source is unavailable, record Unverified and keep any claim requiring that source open. Recheck after a push. For an audit distinguish the correctness of the report from the status of the theorem.

```markdown
## Adversarial Statement-Fidelity Review

- **Reviewed PR / Commit**: `<repo>#<pr>` (`<sha>`)
- **Target**: <edition and passage or specification, intended claim, pinned declaration>
- **Local correctness**: PASS / FAIL — <exact result under actual assumptions>
- **Source applicability**: Source-faithful / Conditional / Unverified / N/A — <input construction, conclusion and any missing direction>
- **Open premises and consumers**: <evidence, responsible Issues, affected claims or none>
- **Mechanical Gates**: PASS / FAIL (`rzk typecheck` / `lake build` / `#print axioms`)
- **Attack 1 (Vacuity & non-trivial witness)**: PASS / FAIL — <brief evidence>
- **Attack 2 (Source fidelity & hypotheses)**: PASS / FAIL — <binder and model differences, caller test and scope of the agreed target>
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

### Scope of a pass

- **Block** an incorrect or vacuous result, circular premise, unproved required comparison, missing review evidence or weaker target offered as the requested theorem. Disclosure alone cannot resolve a blocker. If a cited statement is required, only Source-faithful can satisfy that claim.
- **Accept a scoped step** when the agreed unit independently names that narrower goal, all applicable attacks and gates pass, and the PR and Blueprint record the boundary. For example, a parser can pass against its fragment while the language comparison stays open. A report of an unknown comparison can pass as an audit. Neither closes the broader result.
- Link any missing mathematical step to an existing or new work unit with a consumer. Keep the original target open and blocked on that step where necessary. Respect pauses. Reserve `kind:debt` for optional engineering work. Never auto-close debt, policy or book proposals.
- The review label records acceptance of the unit only. Before promotion or reuse as a stronger result, require independent evidence on the relevant definitions and recheck affected consumers after changes. For Lane C both reports must address the relevant contract and agree on the scope under §4. Apply these rules to the evidence for new merges and promotions. Preserve the history of older work at the scope it supports.

### When `ESCALATE_TO_HUMAN` Is Mandatory
1. Outside Lane C, unresolved worker–reviewer deadlock after three rounds.
2. Outside Lane C, trusted kernel or soundness-critical changes, including open-problem design forks.
3. **Palomar registry submission sign-off** (`Challenge.lean` / `formalization.yaml` public publication).
