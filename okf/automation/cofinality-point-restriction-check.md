---
type: reference
title: Cofinality Restriction Check over a Point
description: Records a typed point-target restriction test for the middle horn and its relation to HCF Issue 2.
tags:
  - cofinality
  - quasicategories
  - verification
updated: "2026-12-10"
---

# Cofinality Restriction Check over a Point

This implements the positive point-target regression from [Issue #2's test design](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/61d35d29bc706f46a12945fc307af88c88ac0ca5/okf/automation/issue-2-cofinality-test-design.md). The test runs against [Lean baseline `8d80437`](https://github.com/higher-category-formalization/lean-formalizations/commit/8d80437110f1bc314e759eb1407856661994c092), with Lean 4.35.0 and Mathlib v4.35.0.

## Checked statements

For any Kan complex $K$, use Mathlib's `MonoidalClosed.pre` for the actual restriction on internal homs.

- Restriction along $\Lambda^2_1\hookrightarrow\Delta^2$ from $K^{\Delta^2}$ to $K^{\Lambda^2_1}$ has the right lifting property against all monomorphisms.
- The inclusion of the middle vertex $\Delta^0\to\Lambda^2_1$ is anodyne. Its restriction map $r\colon K^{\Lambda^2_1}\to K^{\Delta^0}$ also has the right lifting property against all monomorphisms.
- The collapse $\Lambda^2_1\to\Delta^0$ gives a restriction map $s\colon K^{\Delta^0}\to K^{\Lambda^2_1}$. The test proves $r\circ s=\mathrm{id}$ and constructs a Mathlib `SSet.Homotopy` from $s\circ r$ to the identity. The latter uses the lifting property of $r$ on the boundary of a simplicial cylinder.

The proof reuses the [horn pushout](https://github.com/leanprover-community/mathlib4/blob/v4.35.0/Mathlib/AlgebraicTopology/SimplicialSet/HornColimits.lean) and the [pushout-product theorem for anodyne extensions](https://github.com/leanprover-community/mathlib4/blob/v4.35.0/Mathlib/AlgebraicTopology/SimplicialSet/AnodyneExtensions/PushoutProduct.lean). Glue the two endpoint inclusions to obtain the anodyne middle vertex. Then transfer lifting to the internal hom by the parametrized adjunction. The test constructs both maps without a cofinality assumption.

## Scope and comparison

Over a point the relative mapping spaces identify with ordinary internal homs. This is the point-target instance of the section-space test for Kan targets, matching the orientation of Kerodon's left and right criteria at a point. The Lean result is the concrete homotopy inverse. General left and right cofinality predicates, the comma criterion for arbitrary targets, and the general (co)limit comparison remain open in [Issue #2](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2). [Kerodon Definition 7.2.1.1](https://kerodon.net/tag/02N0) · [Theorem 7.2.3.1](https://kerodon.net/tag/02NX)

In the synthetic lane, the [pinned Rzk module](https://github.com/higher-category-formalization/rzk-formalizations/blob/d81b5ea6dd696f017f3c244e84e9f8c6261cf2eb/src/categories/05-quillen-theorem-a.rzk.md#L35) gives the corresponding restriction-on-sections predicates and the Quillen A equivalences using `FunExt`, `ExtExt`, and Segalness of the target. Its weak-contractibility tests use directed-discrete types in the working universe. The Lean check uses Kan complexes and their simplicial internal homs. This comparison records the two formulations without assuming a model-translation theorem.

The [external Lean Theorem A](https://github.com/yun2liu3/lean4-simplicial/blob/f70a6b4288c10e77ddbcf4ba6f24ef25c29b2b83/SimplicialHomotopy/Cofinal/TheoremA.lean#L119) is a statement comparison. Both right-cofinal directions allow an arbitrary simplicial-set domain and require a quasicategory target. Its toolchain and Mathlib pins differ from HCF's, and no reuse license was confirmed at that revision. The test uses no code or dependency from it.

## Reproduction

Run `lake env lean test/CofinalityRestriction.lean` at the [verified test revision](https://github.com/higher-category-formalization/lean-formalizations/blob/1058f2b6bd60ecc36a2b8daf8c93b4a8b434fefb/test/CofinalityRestriction.lean). The standalone test completed without warnings. Its `#print axioms` checks reported only `propext`, `Classical.choice`, and `Quot.sound`. Use the [verification gates](verification-gates.md) when moving from this standalone test to the general formalization.
