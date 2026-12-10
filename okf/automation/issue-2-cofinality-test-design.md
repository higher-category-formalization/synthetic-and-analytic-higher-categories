---
type: reference
title: Cofinality Test Design for Issue 2
description: Records source-checked hypotheses, regression cases, and the Mathlib dependency for the analytic cofinality milestone.
tags:
  - cofinality
  - quasicategories
  - quillen-theorem-a
updated: "2026-12-10"
---

# Cofinality Test Design for Issue 2

This note supplements the [initial cycle](initial-cycle-2026-12-10.md) and [Blueprint Track 01](../blueprint/01-infty-categories-basics.md) with acceptance cases for [Issue #2](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2). The statements and expected outcomes have been checked mathematically. The proposed Lean tests have not been implemented or typechecked.

## Statement fidelity

In Kerodon Theorem 7.2.3.1, $F\colon C\to D$ is a simplicial-set map with $D$ a quasicategory and $C$ arbitrary. The analytic Lean statement must preserve that domain generality.

| Class of map | Pullback required to be weakly contractible at every vertex $d$ | Direction of the arrow |
| --- | --- | --- |
| Left cofinal | $C\times_D D_{/d}$ | $F(c)\to d$ |
| Right cofinal | $C\times_D D_{d/}$ | $d\to F(c)$ |

Use the section-space definition of cofinality independently of the comma criterion. For the (co)limit comparison, test the universal property of a specified cocone under right-cofinal restriction and the dual property for cones under left-cofinal restriction. These comparisons require no assumption that all (co)limits exist. [Kerodon Definition 7.2.1.1](https://kerodon.net/tag/02N0) · [Theorem 7.2.3.1](https://kerodon.net/tag/02NX) · [Corollary 7.2.2.3 and its dual](https://kerodon.net/tag/02NQ) · [HTT Theorem 4.1.3.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=254)

## Regression cases

Over the sole vertex of $\Delta^0$, both slice projections identify with the identity of the point. The two pullbacks are therefore the domain itself.

| Map | Left cofinal | Right cofinal | Check |
| --- | --- | --- | --- |
| $\Lambda^2_1\to\Delta^0$ | Yes | Yes | A weakly contractible domain need not be a quasicategory. |
| $N(BC_2)\to\Delta^0$ | No | No | A connected domain need not be weakly contractible. |
| Initial vertex $\Delta^0\to\Delta^1$ | Yes | No | The right test at vertex $1$ would require an arrow $1\to0$. |
| Final vertex $\Delta^0\to\Delta^1$ | No | Yes | The left test at vertex $0$ would require an arrow $1\to0$. |

The horn $\Lambda^2_1$ consists of the two edges $0\to1$ and $1\to2$ glued at vertex $1$. Its identity horn has no filler, since the third edge is absent. Its realization is a contractible tree. Alternatively, compare the horn to $\Delta^2$ via the anodyne inclusion. For a direct simplicial check, both the identity and the constant map at $1$ admit edgewise homotopies to the map with vertex values $(1,1,2)$. The two edgewise constructions agree on the common vertex. [Kerodon §3.1.2](https://kerodon.net/tag/00UG) · [§3.2.4](https://kerodon.net/tag/02L4)

The category $BC_2$ has one object and automorphism group $C_2$. Its nerve is Kan and connected, with fundamental group $C_2$. Its normalized chain complex also gives an independent low-dimensional check. The nonidentity element $g$ generates degree one, and the nondegenerate pair $(g,g)$ has boundary $2[g]$ since the middle face is the identity. Thus $H_1$ is $\mathbb Z/2$. A section-space check can use this nerve as a Kan fibration over the point. Constant self-maps and the identity lie in distinct components, as seen on the fundamental group. [Kerodon Proposition 1.3.5.2 and Example 1.3.5.3](https://kerodon.net/tag/0035)

The tests over a point exercise the domain hypothesis and weak contractibility. The two inclusions into $\Delta^1$ distinguish the left and right orientations. [Kerodon Corollary 4.7.3.22](https://kerodon.net/tag/02J5) · [Corollary 7.2.3.4](https://kerodon.net/tag/03U2)

## Dependency and verification sequence

The hub pins `lean-formalizations` at `277d5de33cd5abb783db3c368ecbd2eb170d505b`. Its Lake configuration has no active Mathlib requirement and the manifest has an empty package list. [Issue #1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1) is the existing work item for that dependency and the final-object API. Use its verified revision once Mathlib v4.35.0 is active, the manifest records the dependency revision, and `lake build` has passed on that exact revision. [Lake configuration](https://github.com/higher-category-formalization/lean-formalizations/blob/277d5de33cd5abb783db3c368ecbd2eb170d505b/lakefile.toml) · [Lake manifest](https://github.com/higher-category-formalization/lean-formalizations/blob/277d5de33cd5abb783db3c368ecbd2eb170d505b/lake-manifest.json)

1. Confirm the imports for the horn, the terminal standard simplex, the one-object groupoid, and its nerve on the verified revision. Source candidates are `SSet.horn`, `SSet.stdSimplex.isTerminalObj₀`, `CategoryTheory.SingleObj`, and `CategoryTheory.nerve`.
2. Instantiate the same left/right cofinality API on all four maps. Establish the weak-contractibility evidence independently of Theorem A and keep the two endpoint tests as orientation checks.
3. Typecheck the regression module with `lake env lean <test-file>`, build with `lake build`, and inspect the assumptions of the main theorems with `#print axioms`. Record the revision and results together. Follow the [verification gates](verification-gates.md) for a formalization handoff.
