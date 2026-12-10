---
type: blueprint-topic
title: 04. Stable ∞-Categories, ∞-Operads & Higher Algebra (HA)
description: Roadmap for Lurie's Higher Algebra (Ch. 1–7): stable ∞-categories, t-structures, spectra, ∞-operads, symmetric monoidal ∞-categories, algebras, modules, Barr–Beck–Lurie monadicity, and Day convolution.
track: ha
status: in-progress
tags:
  - higher-algebra
  - stable-infty-categories
  - infty-operads
  - symmetric-monoidal
  - monadicity
updated: "2026-12-11"
rzk_refs:
  - external/rzk-formalizations/src/categories/99t-zero-morphisms.rzk.md::zero-morphism
  - external/rzk-formalizations/src/categories/99t-zero-morphisms.rzk.md::precompose-zero-morphism
  - external/rzk-formalizations/src/categories/99t-zero-morphisms.rzk.md::postcompose-zero-morphism
  - external/rzk-formalizations/src/categories/99u-zero-objects.rzk.md::is-zero-object-final-iso-initial
  - external/rzk-formalizations/src/categories/99u-zero-objects.rzk.md::iso-initial-zero-object
  - external/rzk-formalizations/src/categories/99v-fiber-squares.rzk.md::is-fiber-square-with-zero-object
  - external/rzk-formalizations/src/categories/99v-fiber-squares.rzk.md::equiv-hom-fiber-is-fiber-square
  - external/rzk-formalizations/src/categories/99w-cofiber-squares.rzk.md::is-cofiber-square-with-zero-object
  - external/rzk-formalizations/src/categories/99w-cofiber-squares.rzk.md::equiv-hom-cofiber-is-cofiber-square
  - external/rzk-formalizations/src/categories/99x-suspension-loop.rzk.md::is-transposing-adj-suspension-loop
lean_refs:
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::isInitial_iff_boundary
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsZero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsPointed
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitCones.lean::IsLimitCone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitCones.lean::IsColimitCocone
---

# 04. Stable $\infty$-Categories, $\infty$-Operads & Higher Algebra (HA)

## Mathematical Scope (Lurie HA Ch. 1–7)

Target large-scale formalization track for Analytic Lean (`lean-formalizations` / future `lean-ha`) and Synthetic Rzk (`rzk-formalizations`):

1. **Stable $\infty$-Categories (HA Ch. 1)**:
   - Pointed $\infty$-categories, fiber/cofiber sequences, $\Sigma \dashv \Omega$
   - Stability (pullback = pushout / $\Sigma$ is an equivalence)
   - Triangulated structure on the homotopy category $\mathrm{h}\mathcal{C}$
   - $t$-structures and hearts $\mathcal{C}^\heartsuit$, stabilization $\mathrm{Sp}(\mathcal{C})$ and the $\infty$-category of Spectra $\mathrm{Sp}$
2. **$\infty$-Operads & Symmetric Monoidal $\infty$-Categories (HA Ch. 2)**:
   - $\mathrm{Fin}_*$-fibrations, inert/active factorization system, Segal condition over $\mathrm{Fin}_*$
   - Symmetric monoidal $\infty$-categories as cocartesian fibrations over $N(\mathrm{Fin}_*)$
   - Cartesian & cocartesian symmetric monoidal structures, Day convolution
   - Tensor product on $\mathrm{Pr}^L$ (HA §4.8)
3. **Algebras, Modules & Operadic Kan Extensions (HA Ch. 3–4)**:
   - $\mathrm{Alg}_{\mathcal{O}}(\mathcal{C})$, free algebras, limits/colimits of algebras
   - $\mathrm{LMod}_A(\mathcal{M})$, $\mathrm{BMod}_{A,B}(\mathcal{M})$, relative tensor product $M \otimes_A N$
   - **Barr–Beck–Lurie Monadicity Theorem** (HA §4.7)
4. **$\mathbb{E}_k$-Algebras & Higher Commutative Algebra (HA Ch. 5–7)**:
   - Little cubes operads $\mathbb{E}_k$, Dunn additivity ($\mathbb{E}_m \otimes \mathbb{E}_n \simeq \mathbb{E}_{m+n}$)
   - Cotangent complex, Goodwillie calculus (HA Ch. 6)

## Milestone Staging

| Stage | Target Theorems | Key Prerequisites |
|---|---|---|
| **HA-1** | Pointed & stable $\infty$-categories, fiber/cofiber, $\mathrm{h}\mathcal{C}$ triangulated, $t$-structures | Track 01 (finite limits/colimits, adjunctions) — **can start early in parallel with HTT!** |
| **HA-2** | $\infty$-Operads & symmetric monoidal $\infty$-categories over $\mathrm{Fin}_*$ | Track 02 (cocartesian fibrations, Straightening/Unstraightening) |
| **HA-3** | Barr–Beck–Lurie monadicity, $\mathrm{Alg}_{\mathcal{O}}$, $\mathrm{LMod}_A$, relative tensor products | Track 01 (sifted colimits / geometric realizations) + HA-2 |
| **HA-4** | $\mathrm{Pr}^L$ tensor product, $\mathrm{Sp}$ as universal presentable stable $\infty$-category, $\mathbb{E}_k$-algebras | Track 03 (Presentability) + HA-1 + HA-3 |

For HA-1 in synthetic Rzk, a Segal type with a chosen initial and final object has zero morphisms. Every factorization through that object gives the specified zero morphism. Precomposition and postcomposition preserve zero, using extension extensionality for Segal associativity. These maps supply the legs for the fiber and cofiber squares in HA-W1. [rzk-formalizations#2](https://github.com/higher-category-formalization/rzk-formalizations/pull/2)

An isomorphism from a chosen initial object to a chosen final object makes the final object zero in a Segal type, using extension extensionality. Conversely, if the final object is zero, the two objects are isomorphic by uniqueness of initial objects. This direction uses the Segal condition alone. [rzk-formalizations#3](https://github.com/higher-category-formalization/rzk-formalizations/pull/3)

## HA-1 Model Correspondence

| Mathematical input | Synthetic Rzk | Analytic Lean 4 | Hypotheses |
|---|---|---|---|
| Initial, final and zero objects. Lurie, *Higher Algebra*, Definition 1.1.1.1 and *Higher Topos Theory*, Definition 1.2.12.3 and Proposition 1.2.12.4. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 4.1.1. | `is-zero-object` packages contractible hom types in both directions. The zero-morphism laws use a chosen zero object. [rzk-formalizations#2](https://github.com/higher-category-formalization/rzk-formalizations/pull/2) | `IsInitial` applies `IsFinal` to the simplicial opposite. `isInitial_iff_boundary` gives the first-vertex boundary-filling condition, and `IsInitial.exists_hom` gives an outgoing edge to each vertex. `IsZero` conjoins initiality and finality, and `IsPointed` asserts existence of a zero vertex. [lean-formalizations#22](https://github.com/higher-category-formalization/lean-formalizations/pull/22) | The Lean predicates and results apply to arbitrary simplicial sets in a single universe, with the categorical interpretation on quasicategories. The synthetic zero-object predicate is defined on types. Its zero-morphism laws use the Segal condition and extension extensionality. |
| Universal cones and cocones. Lurie, *Higher Topos Theory*, Definition 1.2.13.4. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 1.7.1. | The square cases use the representable hom comparisons in `has-pullback-hom-mapping-property` and `has-pushout-hom-mapping-property`. | `IsLimitCone` and `IsColimitCocone` use finality and initiality in the existing join slices. Both `exists_comparison` theorems produce a simplex in the corresponding slice with its endpoints specified. [lean-formalizations#45](https://github.com/higher-category-formalization/lean-formalizations/pull/45) | The Lean diagram and ambient simplicial set share a universe. The intended interpretation is on quasicategories. The Rzk square comparisons use a Segal type and `ExtExt`. |
| Fiber squares and the representable fiber condition. Lurie, *Higher Algebra*, Definitions 1.1.1.4 and 1.1.1.6. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 4.1.5. | `is-fiber-square-with-zero-object` tests the pullback against all representables. `equiv-hom-fiber-is-fiber-square` identifies each hom type into the fiber with the homotopy fiber of postcomposition over the canonical zero morphism. [rzk-formalizations#4](https://github.com/higher-category-formalization/rzk-formalizations/pull/4) | The quasicategory route specializes `IsLimitCone` to a cospan of a simplicial square with a zero vertex. [Hub #87](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/87) | Rzk uses a Segal type, explicit `ExtExt` for associativity, a chosen zero object, a specified nullhomotopy, and the pullback condition for the given square. |
| Cofiber squares. Lurie, *Higher Algebra*, Definitions 1.1.1.4 and 1.1.1.6. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 4.1.5. | `is-cofiber-square-with-zero-object` uses the shared representable pushout condition. `equiv-hom-cofiber-is-cofiber-square` identifies each hom type out of the cofiber with the homotopy fiber of precomposition over the canonical zero morphism. [rzk-formalizations#6](https://github.com/higher-category-formalization/rzk-formalizations/pull/6) | The quasicategory route specializes `IsColimitCocone` to the span of a simplicial square with a zero vertex. [Hub #87](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/87) | Rzk uses a Segal type, explicit `ExtExt`, a chosen zero object, a specified nullhomotopy, and the pushout condition for the given square. |

For chosen suspension and loop squares at every object, `is-transposing-adj-suspension-loop` identifies the two hom types by reducing both to the loops at the canonical zero morphism. Its inputs are a Segal type, `ExtExt`, a chosen zero object and both families of square witnesses, including their specified nullhomotopies. Cnossen, Definition 4.1.6 and Lemmas 2.4.8 and 4.1.7. [rzk-formalizations#7](https://github.com/higher-category-formalization/rzk-formalizations/pull/7)

## Dependencies

- **Depends on**: [01. Basic $(\infty,1)$-Categories](01-infty-categories-basics.md), [02. Fibrations & Straightening](02-fibrations-and-straightening.md), [03. Presentability & HTT](03-presentability-and-htt.md)
