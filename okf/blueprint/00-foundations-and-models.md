---
type: blueprint-topic
title: 00. Foundations & Models of (∞,1)-Categories
description: Core models of (∞,1)-categories (Quasicategories, Complete Segal Spaces, ∞-cosmoi, Synthetic sHoTT/RSTT) and comparison equivalences between them.
track: foundations
status: in-progress
tags:
  - foundations
  - quasicategories
  - complete-segal-spaces
  - infinity-cosmos
  - shott
updated: "2026-12-11"
rzk_refs:
  - external/rzk-shott/src/simplicial-hott/05-segal-types.rzk.md::hom
  - external/rzk-shott/src/simplicial-hott/07-discrete.rzk.md::is-discrete
  - external/rzk-shott/src/simplicial-hott/10-rezk-types.rzk.md::is-iso-arrow
  - external/rzk-shott/src/triangulated/06-simpliciality.rzk.md::is-simplicial
  - external/rzk-shott/src/triangulated/06-simpliciality.rzk.md::simp-monad
lean_refs:
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Basic.lean::BisimplicialSet
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Basic.lean::IsSegalSpaceSpec
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Basic.lean::IsCompleteSegalSpaceSpec
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Reedy.lean::IsReedyFibrant
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Reedy.lean::IsReedyFibrant.kanComplex_objZero
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/DiscreteFibrations.lean::fibration_of_const
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Segal.lean::IsSegalSpace
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/Segal.lean::IsSegalSpace.quasicategory_rowZero
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/RowZeroAdjunction.lean::verticallyDiscreteAdjRowZero_unit_isIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/RowZeroAdjunction.lean::verticallyDiscrete
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerve.lean::coherentNerve
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerve.lean::coherentNerveSimplexEquiv
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveRowZero.lean::coherentNerveCompRowZeroIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveRowZero.lean::coherentNerveCompRowZeroIso_hom_app_apply
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveAdjunction.lean::coherentNerveAdjunction
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveAdjunction.lean::coherentNerveRealizationRepresentableIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/VerticallyDiscreteRealization.lean::verticallyDiscreteRealizationIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/VerticallyDiscreteRealization.lean::verticallyDiscreteRealizationIso_hom_mate
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/VerticalSimplexAdjunction.lean::verticalSimplexAdjunction
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/VerticalSimplexAdjunction.lean::externalStandardSimplexZeroIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveExternalProduct.lean::coherentNerveHorizontalColumnIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveExternalProduct.lean::coherentNerveRealizationExternalStandardSimplexIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveMappingSpaces.lean::coherentNerveMappingSpaceExternalStandardSimplexIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveVerticalNaturality.lean::coherentNerveHorizontalColumnsIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveVerticalNaturality.lean::coherentNerveHorizontalColumnsIso_app
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/VerticalSimplexMates.lean::externalStandardSimplexFunctors_map_mate
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentRealizationVerticalNaturality.lean::coherentNerveRealizationExternalStandardSimplexFunctorsIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentRealizationVerticalNaturality.lean::coherentNerveRealizationExternalStandardSimplexFunctorsIso_app
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentRealizationProjection.lean::coherentNerveRealizationProjectionIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentRealizationProjection.lean::coherentNerveCotensorIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHorns.lean::ordinalGroupoidHorn_eq_iSup_faces
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHorns.lean::categoricalAnodyneExtensions_ordinalGroupoidHorn
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidAdjunction.lean::ordinalGroupoidAdjunction
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidAdjunction.lean::ordinalGroupoidRealizationStdSimplexIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidAdjunction.lean::coherentNerve_eq_ordinalGroupoidSingular
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidFaceRealization.lean::ordinalGroupoidRealizationFaceIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidFaceRealization.lean::ordinalGroupoidRealizationFaceIso_naturality
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidRealizationHornIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidRealization_horn_categoricalAnodyne
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidSingular_fibration
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveMatching.lean::coherentNerveWeightedLimitIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveMatching.lean::coherentNerveMatchingArrowIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveMatching.lean::coherentNerve_isReedyFibrant_iff
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveMatching.lean::coherentNerve_isReedyFibrant_of_categoricalFibrations
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidRealizationBoundaryIso
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidRealization_boundary_mono
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHornRealization.lean::ordinalGroupoidSingular_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveSegal.lean::coherentNerve_horizontalHornRestriction_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveSegal.lean::coherentNerve_isSegalSpace_iff_isReedyFibrant
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/CoherentEndpointPushoutProduct.lean::categoricalAnodyneExtensions_pushoutProduct_of_coherentContraction
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidHorns.lean::categoricalAnodyneExtensions_ordinalGroupoidHorn_pushoutProduct
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveFibrant.lean::coherentNerve_isReedyFibrant_of_categoricalFibrant
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveFibrant.lean::coherentNerve_isSegalSpace_of_categoricalFibrant
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/CoherentNerveFibrant.lean::coherentNerve_coherentSourceRestriction_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCore.lean::equivalenceCoreFunctor
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidCore.lean::ordinalGroupoidNerve_range_le_equivalenceCore
  - external/lean-formalizations/LeanFormalizations/CompleteSegalSpaces/OrdinalGroupoidCore.lean::equivalenceCoreSingularIso
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/HomotopyTwoCategory.lean::HomotopyTwoCategory
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/HomotopyTwoCategory.lean::exists_edge
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/Cotensor.lean::SimplicialCotensor
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/Cotensor.lean::unit
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryCotensor.lean::SimplicialCotensor.quasicategory
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/LeibnizCotensor.lean::rlp_monomorphisms_leibnizCotensor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::categoricalEquivalences_of_coherentDeformationRetraction
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/CoherentEndpointPushoutProduct.lean::categoricalAnodyneExtensions_coherentSource_pushoutProduct
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/LeibnizIsofibrations.lean::quasicategoryIsofibrations_leibnizCotensor_of_categoricalFibration
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/LeibnizIsofibrations.lean::rlp_monomorphisms_leibnizCotensor_coherentSource_of_categoricalFibration
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryPullbacks.lean::quasicategory_and_isofibration_of_isPullback
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryPullbacks.lean::QCat.createsPullbackOfIsofibration
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryTowers.lean::quasicategoryIsofibrations_towerProjection
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryTowers.lean::QCat.createsLimitIsofibrationTower
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryEnrichedLimits.lean::sHomFunctorIso
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryEnrichedLimits.lean::preservesLimit_sHomFunctor
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryConicalLimits.lean::hasConicalLimitOfCreated
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryConicalLimits.lean::hasConicalPullbackOfIsofibration
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryConicalLimits.lean::hasConicalLimitIsofibrationTower
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::categoricalEquivalences.ihom_map
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::QCat.categoricalEquivalences_iff_representable
  - external/lean-formalizations/LeanFormalizations/Quasicategories/BoundaryFactorization.lean::boundary_rlp_llp_eq_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalTrivialFibrations.lean::categoricalFibrations_inf_categoricalEquivalences
  - external/lean-formalizations/LeanFormalizations/Quasicategories/Isofibrations.lean::coherentIso.homEquivVertices
---

# 00. Foundations & Models of $(\infty,1)$-Categories

## Mathematical Scope

Establishes the model-theoretic and synthetic foundations shared across HTT and HA:
1. **Quasicategories (Joyal / Lurie HTT Ch. 1–2)**: Simplicial sets with inner horn filling, homotopy categories, mapping spaces, functor quasicategories $B^A$ (already bootstrapped in Mathlib `Mathlib.AlgebraicTopology.Quasicategory.Basic`).
2. **Complete Segal Spaces / Bisimplicial Sets (Rezk 2001, RS17 Appendix A)**: $\mathsf{ssSet}_u = \mathrm{Fun}(\Delta^{\mathrm{op}} \times \Delta^{\mathrm{op}}, \mathrm{Type}_u)$ with Reedy fibrations, Segal condition, and completeness (Rezk condition). This is the direct semantic target of Rzk/RSTT.
3. **Model Comparison (Joyal–Tierney)**: Quillen equivalences / categorical equivalences between Quasicategories and Complete Segal Spaces, allowing theorems proved synthetically (and transported to CSS via Track 05) to apply to Mathlib Quasicategories.
4. **$\infty$-Cosmoi (Riehl–Verity, *Elements of $\infty$-Category Theory*)**: Model-independent 2-categorical interface usable inside Lean to share proofs across Quasicategories and CSS.
5. **Synthetic Foundations (sHoTT / RSTT / Triangulated)**: Segal types, Rezk types, discrete types, and simpliciality localization (`simp-monad`).

## Bilingual Correspondence

| Concept | Synthetic (Rzk) | Analytic (Lean 4) | Model | Hypotheses / Notes |
|---|---|---|---|---|
| $(\infty,1)$-category (Segal / Rezk type) | `hom`, `is-iso-arrow` (`05-segal-types`, `10-rezk-types`) | Mathlib `Quasicategory`; planned `CompleteSegalSpace` in `lean-formalizations` | Quasicategory & CSS | Synthetic uses Segal + Rezk completeness; CSS uses Reedy fibrancy |
| Boundary factorization of simplicial maps | — | `boundary_rlp_llp_eq_monomorphisms` and `hasFunctorialFactorization_monomorphisms_rlp` | `SSet` | The small-object argument at $\aleph_0$ gives a functorial factorization into a monomorphism and a map with right lifting against all simplicial monomorphisms. This uses finite presentability of the boundaries. |
| Categorical trivial fibrations (CIS-1) | — | **Proved**: `categoricalFibrations_inf_categoricalEquivalences` | `SSet` | The categorical fibrations passing the categorical-equivalence test are exactly the maps with right lifting against every simplicial mono. The boundary factorization and arrow retract argument give the equality. |
| Maps to the coherent interval (CIS-1) | — | **Constructed**: `coherentIso.homEquivVertices` | `SSet` | Every function from the vertices to the objects of `WalkingIso` extends uniquely to a map of simplicial sets. This equivalence is natural under precomposition and gives the interval's terminal lifting theorem. |
| Reedy fibrancy | — | `IsReedyFibrant`, `IsReedyFibrant.kanComplex_objZero` | Simplicial spaces on Mathlib `SSet` | Matching maps restrict horizontal simplex weights to their boundaries. The Kan fibration in degree zero gives a Kan object space. [Riehl–Verity E.2.1(i), Lean PR #21](https://github.com/higher-category-formalization/lean-formalizations/pull/21) |
| Segal space and zero row | — | `IsSegalSpace`, `IsSegalSpace.quasicategory_rowZero` | Simplicial spaces on Mathlib `SSet` | Reedy fibrancy and trivial Kan fibrations for horizontal inner-horn restrictions imply that the horizontal row of vertical vertices is a quasicategory. This is the object assignment for the zero-row model comparison. [Riehl–Verity E.2.1(ii), Lean PR #25](https://github.com/higher-category-formalization/lean-formalizations/pull/25) |
| $\infty$-groupoid / discrete type | `is-discrete` (`07-discrete.rzk.md`) | Mathlib `KanComplex`; discrete CSS | Kan / CSS | Local w.r.t. $\Delta^1 \to 1$ |
| Simpliciality reflection | `is-simplicial`, `simp-monad` (`06-simpliciality.rzk.md`) | Planned (`rzk-lean-core` / triangulated model) | Cubical-simplicial | Uses `totality-shape` over cubical interval `𝕀` |
| Vertical discreteness and zero row | — | `verticallyDiscreteAdjRowZero` | Simplicial sets and all simplicial spaces | The constant vertical functor is left adjoint to restriction to vertical degree zero. The unit is invertible and the counit is induced by the maps to the terminal simplex. The left adjoint preserves small limits, including finite products. [Adjunction, Lean PR #53](https://github.com/higher-category-formalization/lean-formalizations/pull/53) · [Product preservation, Lean PR #57](https://github.com/higher-category-formalization/lean-formalizations/pull/57) |
| Bisimplicial nerve with ordinal-groupoid weights | — | `coherentNerve` and `coherentNerveSimplexEquiv` | Simplicial sets and simplicial spaces | The bidegree `(m,n)` at `A` is naturally the set of simplicial maps from the product of the standard `m`-simplex and the nerve of the codiscrete groupoid on `n+1` vertices into `A`. The formula respects both simplicial operators and maps of targets. [Riehl–Verity E.2.2(ii), Lean PR #80](https://github.com/higher-category-formalization/lean-formalizations/pull/80) |
| Zero row of the bisimplicial nerve | — | `coherentNerveCompRowZeroIso` | Simplicial sets and simplicial spaces | The ordinal-groupoid weight in degree zero is terminal. Removing it from the bidegree formula and applying simplicial Yoneda recovers each simplicial set by a natural isomorphism, with the same compatibility for its maps. [Riehl–Verity E.2.2(i)–(ii), Lean PR #83](https://github.com/higher-category-formalization/lean-formalizations/pull/83) |
| Ambient coherent nerve adjunction | — | `coherentNerveAdjunction` and `coherentNerveRealizationRepresentableIso` | Simplicial sets and simplicial spaces | The coherent nerve is right adjoint to the left Kan extension along Yoneda of the weights `Δ[m] × I[n]`. The realization sends each bisimplicial representable to its weight. [Riehl–Verity E.2.2(ii), Lean PR #85](https://github.com/higher-category-formalization/lean-formalizations/pull/85) |
| Realization of vertically discrete simplicial spaces | — | `verticallyDiscreteRealizationIso` and `verticallyDiscreteRealizationIso_hom_mate` | Simplicial sets and simplicial spaces | Coherent realization of the vertically discrete input recovers the original simplicial set. Under the composite adjunction, this comparison has the inverse of the zero-row comparison as its mate. [Riehl–Verity E.2.2(ii), Lean PR #88](https://github.com/higher-category-formalization/lean-formalizations/pull/88) |
| External product with a vertical standard simplex | — | `verticalSimplexAdjunction` and `externalStandardSimplexZeroIso` | Simplicial sets and simplicial spaces | The external product with `Δ[n]` has bidegree `B_m × Δ[n]_d`. Its right adjoint takes vertical degree-`n` simplices in each horizontal level. In degree zero its left adjoint agrees with vertical discreteness. [Riehl–Verity E.2.2(ii), Lean PR #93](https://github.com/higher-category-formalization/lean-formalizations/pull/93) |
| Coherent realization of external products with standard simplices | — | `coherentNerveHorizontalColumnIso` and `coherentNerveRealizationExternalStandardSimplexIso` | Simplicial sets and simplicial spaces | The horizontal column of the coherent nerve in vertical degree `n` is naturally `A^{I[n]}`. Coherent realization of `B □ Δ[n]` is naturally `B × I[n]`. [Riehl–Verity E.2.2(ii), Lean PR #95](https://github.com/higher-category-formalization/lean-formalizations/pull/95) |
| Simplicial mapping spaces into the coherent nerve | — | `coherentNerveMappingSpaceExternalStandardSimplexIso` | Simplicial sets and simplicial spaces | Simplicial spaces carry the cartesian closed structure transported from bisimplicial presheaves. For an external product with a vertical standard simplex, the zero row of the internal hom into a coherent nerve is naturally the simplicial internal hom out of its realization. [Riehl–Verity E.2.2(ii), Lean PR #102](https://github.com/higher-category-formalization/lean-formalizations/pull/102) |
| Vertical naturality of coherent nerve columns | — | `coherentNerveHorizontalColumnsIso` | Simplicial sets and simplicial spaces | The column functors of the coherent nerve are naturally isomorphic to exponentiating by the ordinal groupoid nerves. A vertical map acts by precomposition with the corresponding groupoid nerve map, and each component is the existing column comparison. [Riehl–Verity E.2.2(ii), Lean PR #105](https://github.com/higher-category-formalization/lean-formalizations/pull/105) |
| Mates of the vertical standard-simplex maps | — | `externalStandardSimplexFunctors_map_mate` | Simplicial sets and simplicial spaces | External product and horizontal column evaluation vary functorially in the vertical ordinal. The external-product transformation has the actual column restriction as its right adjoint mate. [Riehl–Verity E.2.2(ii), Lean PR #109](https://github.com/higher-category-formalization/lean-formalizations/pull/109) |
| Vertical naturality of coherent realization | — | `coherentNerveRealizationExternalStandardSimplexFunctorsIso` | Simplicial sets and simplicial spaces | The formula `lan(B □ Δ[n]) ≅ B × I[n]` is natural in the vertical ordinal as well as the horizontal simplicial set. Its components are the existing external-product realization comparisons. [Riehl–Verity E.2.2(ii), Lean PR #117](https://github.com/higher-category-formalization/lean-formalizations/pull/117) |
| Coherent realization projection formula and cotensors | — | `coherentNerveRealizationProjectionIso` and `coherentNerveCotensorIso` | Simplicial sets and simplicial spaces | For each simplicial weight, coherent realization commutes with product by its vertical discretization on arbitrary inputs. By comparing right adjoints, the coherent nerve commutes with the corresponding cotensor, naturally in the target. [Riehl–Verity E.2.2(ii), Lean PR #119](https://github.com/higher-category-formalization/lean-formalizations/pull/119) |
| Ordinal-groupoid horn inclusions | — | `ordinalGroupoidHorn_eq_iSup_faces` and `categoricalAnodyneExtensions_ordinalGroupoidHorn` | Ordinal-groupoid nerve weights | The horn is the union of the coface images other than the chosen face. It and the full weight contract coherently to the chosen vertex, so the inclusion is categorical anodyne in positive dimension. [Riehl–Verity E.2.2(ii), Lean PR #120](https://github.com/higher-category-formalization/lean-formalizations/pull/120) |
| Vertical ordinal-groupoid adjunction | — | `ordinalGroupoidAdjunction`, `ordinalGroupoidRealizationStdSimplexIso`, and `coherentNerve_eq_ordinalGroupoidSingular` | Simplicial sets and simplicial spaces | The vertical realization extends the ordinal-groupoid weights along simplicial Yoneda. Its right adjoint takes maps from those weights. Applying that right adjoint to the horizontal exponentials recovers the coherent nerve. [Riehl–Verity E.2.2(ii), Lean PR #125](https://github.com/higher-category-formalization/lean-formalizations/pull/125) |
| Realization of simplex faces over the ordinal-groupoid weights | — | `ordinalGroupoidRealizationFaceIso` and its inclusion identities | Simplicial sets | Vertical realization sends a simplex face to the subcomplex of the groupoid weight on the same vertex set. The comparison respects inclusion into the full weight and all inclusions of faces, including the empty face. [Riehl–Verity E.2.2(ii), Lean PR #130](https://github.com/higher-category-formalization/lean-formalizations/pull/130) |
| Vertical realization of ordinary horns and Kan lifting | — | `ordinalGroupoidRealizationHornIso`, `ordinalGroupoidRealization_horn_categoricalAnodyne`, and `ordinalGroupoidSingular_fibration` | Simplicial sets | The realization of an ordinary horn inclusion is the ordinal-groupoid horn inclusion, by gluing the cofaces and their intersections. This inclusion is categorical anodyne. The vertical singular functor therefore sends categorical fibrations to Kan fibrations. [Riehl–Verity E.2.2(ii), Lean PR #132](https://github.com/higher-category-formalization/lean-formalizations/pull/132) |
| Reedy matching maps of the coherent nerve | Categorical-fibration boundary restrictions for the sufficient implication | `coherentNerveWeightedLimitIso`, `coherentNerveMatchingArrowIso`, and `coherentNerve_isReedyFibrant_iff` | Simplicial sets and simplicial spaces | Weighted limits are singularizations of simplicial exponentials. The matching maps are the singularizations of the actual boundary restrictions. Their Kan lifting conditions are equivalent to Reedy fibrancy. [Riehl–Verity E.2.1(i) and E.2.2(ii), Lean PR #135](https://github.com/higher-category-formalization/lean-formalizations/pull/135) |
| Vertical realization of standard boundaries and trivial fibrations | — | `ordinalGroupoidRealizationBoundaryIso`, `ordinalGroupoidRealization_boundary_mono`, and `ordinalGroupoidSingular_rlp_monomorphisms` | Simplicial sets | Realization identifies the ordinary boundary inclusion with the union of the ordinal-groupoid coface inclusions, including the empty degree-zero case. The resulting monomorphisms give preservation of simplicial trivial fibrations by the vertical singular functor. [Riehl–Verity E.2.1(ii) and E.2.2(ii), Lean PR #138](https://github.com/higher-category-formalization/lean-formalizations/pull/138) |
| Inner-horn Segal lifting for the coherent nerve | Quasicategory target | `coherentNerve_horizontalHornRestriction_rlp_monomorphisms` and `coherentNerve_isSegalSpace_iff_isReedyFibrant` | Simplicial sets and simplicial spaces | Every horizontal inner-horn restriction in the coherent nerve lifts against vertical monomorphisms. The Segal-space condition for this nerve is equivalent to its Reedy fibrancy. [Riehl–Verity E.2.1(ii) and E.2.2(ii), Lean PR #142](https://github.com/higher-category-formalization/lean-formalizations/pull/142) |
| Ordinal-groupoid horn pushout-products | Horizontal simplicial monomorphism | `categoricalAnodyneExtensions_pushoutProduct_of_coherentContraction` and `categoricalAnodyneExtensions_ordinalGroupoidHorn_pushoutProduct` | Simplicial sets | The pushout-product with any positive-dimensional ordinal-groupoid horn inclusion is categorical anodyne. A coherent contraction of the weight that preserves the horn gives the contraction on the actual pushout union. [Riehl–Verity E.2.1(i) and E.2.2(ii), Lean PR #145](https://github.com/higher-category-formalization/lean-formalizations/pull/145) |
| Reedy, Segal, and completeness conditions for the coherent nerve | Categorical fibration of the terminal projection `terminal.from A` | `coherentNerve_isReedyFibrant_of_categoricalFibrant`, `coherentNerve_isSegalSpace_of_categoricalFibrant`, and `coherentNerve_coherentSourceRestriction_rlp_monomorphisms` | Simplicial sets and simplicial spaces | The coherent nerve of such a target is Reedy fibrant and Segal, and restriction along the walking isomorphism source lifts against every simplicial monomorphism. The general quasicategory case remains part of BR-5b. [Riehl–Verity E.2.1(i)–(iii) and E.2.2(ii), Lean PR #147](https://github.com/higher-category-formalization/lean-formalizations/pull/147) |
| Equivalence core and vertical singularization | — | `equivalenceCoreFunctor`, `ordinalGroupoidNerve_range_le_equivalenceCore`, and `equivalenceCoreSingularIso` | Simplicial sets | The core contains the simplices with inverse triangles for every edge. Every map from an ordinal-groupoid nerve factors uniquely through its inclusion, which gives a natural isomorphism after vertical singularization. [Riehl–Verity E.2.2(ii), Lean PR #150](https://github.com/higher-category-formalization/lean-formalizations/pull/150) |
| Quasicategory ↔ CSS comparison | N/A (external) | Planned (`lean-formalizations`) | Joyal–Tierney | Bridges Yonoha's Quasicategory track with Track 05 bisimplicial soundness |
| Homotopy 2-category | — | `HomotopyTwoCategory` and `HomotopyTwoCategory.exists_edge` | Simplicially enriched ordinary categories | The strict bicategory keeps the original objects and 1-cells and applies the homotopy category functor to each simplicial hom. A quasicategorical hom has a representative edge for each 2-cell with the given endpoints. [Riehl–Verity §1.4, Lean PR #17](https://github.com/higher-category-formalization/lean-formalizations/pull/17) |
| Simplicial cotensor | — | `SimplicialCotensor` and `SimplicialCotensor.unit` | Simplicially enriched ordinary categories | The transpose of composition with evaluation gives the hom comparison. The enriched identity realizes the cotensor by the simplicial unit. [Riehl–Verity A.4.1, Lean PR #37](https://github.com/higher-category-formalization/lean-formalizations/pull/37) |
| Quasicategory cotensor | — | `SimplicialCotensor.quasicategory` | Mathlib quasicategories | Every simplicial weight has a cotensor realized by the exponential. The canonical map from enriched composition with evaluation is an isomorphism. [Riehl–Verity 1.2.10, Lean PR #43](https://github.com/higher-category-formalization/lean-formalizations/pull/43) |
| Leibniz cotensor of a trivial fibration | — | `rlp_monomorphisms_leibnizCotensor` | Simplicial sets | The pushout-product of two monomorphisms is mono. The two-variable lifting adjunction then gives the trivial fibration property for the Leibniz cotensor along a mono. [Riehl–Verity 1.1.29, Lean PR #46](https://github.com/higher-category-formalization/lean-formalizations/pull/46) |
| Coherent deformation retraction | — | `categoricalEquivalences_of_coherentDeformationRetraction` | Simplicial sets | A split retraction with a homotopy along the walking isomorphism between the reverse composite and the identity gives categorical equivalences in both directions. [Riehl–Verity 1.1.23, Lean PR #49](https://github.com/higher-category-formalization/lean-formalizations/pull/49) |
| Coherent endpoint pushout-product | — | `categoricalAnodyneExtensions_coherentSource_pushoutProduct` | Simplicial sets | The pushout-product of a simplicial mono with the coherent source inclusion is categorically anodyne. Restricting the interval contraction to the union gives the categorical-equivalence test. [Lean PR #55](https://github.com/higher-category-formalization/lean-formalizations/pull/55) |
| Coherent lifting for Leibniz cotensors | — | `quasicategoryIsofibrations_leibnizCotensor_of_categoricalFibration` | Simplicial sets | A categorical fibration gives the coherent-isofibration criterion after Leibniz cotensoring by a mono. At the coherent source inclusion the comparison is a trivial fibration. [Riehl–Verity D.5.2, Lean PR #59](https://github.com/higher-category-formalization/lean-formalizations/pull/59) |
| Small products of quasicategories | — | `quasicategory_closedUnderProducts` and `quasicategoryIsofibrations_stableUnderProducts` | Mathlib quasicategories | The inclusion into simplicial sets creates small products, including the terminal object. Both lifting conditions of coherent isofibrations are stable under products. [Riehl–Verity 1.2.1 and 1.2.10, Lean PR #63](https://github.com/higher-category-formalization/lean-formalizations/pull/63) |
| Pullbacks along coherent isofibrations | — | `QCat.createsPullbackOfIsofibration` | Mathlib quasicategories | Pulling back along a map from a quasicategory gives a quasicategory at the apex and retains both lifting properties on the pulled-back leg. The inclusion creates the ordinary pullback. [Lean PR #65](https://github.com/higher-category-formalization/lean-formalizations/pull/65) |
| Countable coherent-isofibration towers | — | `quasicategoryIsofibrations_towerProjection` and `QCat.createsLimitIsofibrationTower` | Mathlib quasicategories | The canonical projection to stage zero satisfies both lifting conditions. The inclusion into simplicial sets creates the ordinary tower limit. [Riehl–Verity 1.2.1 and 1.2.10, Lean PR #68](https://github.com/higher-category-formalization/lean-formalizations/pull/68) |
| Conical limit comparison for quasicategories | — | `QCat.preservesLimit_sHomFunctor` | Mathlib quasicategories | Each native simplicial representable is the internal hom after inclusion. It preserves the limits preserved by the inclusion, including the ambient-created small products, isofibration pullbacks and countable towers. [Riehl–Verity A.5.3, Lean PR #71](https://github.com/higher-category-formalization/lean-formalizations/pull/71) |
| Conical limits of quasicategories | — | `QCat.hasConicalLimitOfCreated`, `QCat.hasConicalPullbackOfIsofibration`, `QCat.hasConicalLimitIsofibrationTower` | Mathlib quasicategories | Ambient-created limits are conical in the native simplicial enrichment. Small products include the conical terminal object. The pullback leg and each successive tower transition use the coherent-isofibration lifting criterion. [Riehl–Verity 1.2.1(i), Lean PR #74](https://github.com/higher-category-formalization/lean-formalizations/pull/74) |
| Representable equivalences of quasicategories | — | `QCat.categoricalEquivalences_iff_representable` | Mathlib quasicategories | A map passes the project's categorical-equivalence test exactly when each native simplicial representable sends it to a categorical equivalence. Internal currying gives preservation for all simplicial sources, and the point detects equivalences. [Riehl–Verity 1.2.2 and 1.2.10, Lean PR #77](https://github.com/higher-category-formalization/lean-formalizations/pull/77) |

For vertically discrete models, `SSet.fibration_of_const` proves that maps between constant simplicial sets are Kan fibrations. Horn evaluation at the vertex shared by the included faces supplies the lifts. This applies to matching maps between discrete levels. [Lean PR #30](https://github.com/higher-category-formalization/lean-formalizations/pull/30)

## Downstream & External Prior Art

- [01. Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions](01-infty-categories-basics.md)
- [02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence](02-fibrations-and-straightening.md)
- [05. Stratified Rzk Core & CCTT Semantics](05-rzk-core-and-cctt-semantics.md)
- **Optional external Lean prior art**: [External Lean 4 $(\infty,1)$-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (Mathlib4 $X^K$, `TauCeti` coherent nerve, `atoms-formal` Joyal model structure, `infinity-cosmos`).
