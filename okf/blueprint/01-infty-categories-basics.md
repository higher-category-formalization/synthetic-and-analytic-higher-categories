---
type: blueprint-topic
title: 01. Basic (∞,1)-Categories, Limits, Cofinality & Kan Extensions
description: Functor categories, final/initial objects, adjunctions, limits and colimits, Quillen's Theorem A, pointwise Kan extensions, and Beck–Chevalley conditions across synthetic Rzk and analytic Lean models.
track: infty-categories
status: bilingual-in-progress
tags:
  - infty-categories
  - adjunctions
  - limits
  - cofinality
  - kan-extensions
  - beck-chevalley
updated: "2026-12-12"
rzk_refs:
  - external/rzk-formalizations/src/categories/67-fibers-of-covariant-triangle-comparison.rzk.md::homotopy-join
  - external/rzk-formalizations/src/categories/68-paths-in-realised-shapes.rzk.md::is-contr-homotopy-join-is-contr-right
  - external/rzk-formalizations/src/categories/81c-segal-endpoint-join.rzk.md::equiv-endpoint-join-family-start
  - external/rzk-formalizations/src/categories/81c-segal-endpoint-join.rzk.md::equiv-endpoint-join-family-end
  - external/rzk-formalizations/src/categories/81c-segal-endpoint-join.rzk.md::iff-endpoint-join-preserves-segal
  - external/rzk-formalizations/src/categories/97-mapping-tests-for-joins-with-propositions.rzk.md::equiv-maps-from-join-and-extensions
  - external/rzk-formalizations/src/categories/99p-discrete-reflection-of-pullbacks.rzk.md::is-discrete-reflection-product-of-reflections
  - external/rzk-formalizations/src/categories/01-final-objects.rzk.md::is-final-constant-is-final
  - external/rzk-formalizations/src/categories/02-adjunctions.rzk.md::is-transposing-adj-postcomp
  - external/rzk-formalizations/src/categories/03-pointwise-limits.rzk.md::pointwise-limit
  - external/rzk-formalizations/src/categories/03-pointwise-limits.rzk.md::is-final-evaluate-pointwise-limit-cone
  - external/rzk-formalizations/src/categories/04-pointwise-right-kan-extensions.rzk.md::pointwise-right-kan
  - external/rzk-formalizations/src/categories/05-quillen-theorem-a.rzk.md::is-weakly-contractible
  - external/rzk-formalizations/src/categories/05-quillen-theorem-a.rzk.md::is-initial-functor-point-is-initial
  - external/rzk-formalizations/src/categories/05-quillen-theorem-a.rzk.md::is-final-functor-point-is-final
  - external/rzk-formalizations/src/categories/06-pointwise-left-kan-extensions.rzk.md::pointwise-left-kan
  - external/rzk-formalizations/src/categories/07-transposing-adjunction-comparisons.rzk.md::right-adjoint-comparison-preserves-counit
  - external/rzk-formalizations/src/categories/08-kan-extension-composition.rzk.md::is-iso-right-kan-composite-comparison
  - external/rzk-formalizations/src/categories/09-beck-chevalley.rzk.md::is-iso-right-beck-chevalley
  - external/rzk-formalizations/src/categories/09-beck-chevalley.rzk.md::is-iso-left-beck-chevalley
  - external/rzk-formalizations/src/categories/10-fiberwise-kan-extensions.rzk.md::right-kan-base-change-cartesian-family
  - external/rzk-formalizations/src/categories/11-beck-chevalley-coherence.rzk.md::left-beck-chevalley-horizontal
  - external/rzk-formalizations/src/categories/12-kan-extensions-to-unit.rzk.md::limit-from-right-kan-to-unit
  - external/rzk-formalizations/src/categories/13-composite-adjunctions.rzk.md::transposing-counit-of-composite
  - external/rzk-formalizations/src/categories/14-triple-kan-composition.rzk.md::right-kan-triple-comparison-coherence
  - external/rzk-formalizations/src/categories/16-beck-chevalley-vertical.rzk.md::left-beck-chevalley-vertical
  - external/rzk-formalizations/src/categories/17-fubini-for-grothendieck-constructions.rzk.md::grothendieck-fubini-limit-comparison
  - external/rzk-formalizations/src/categories/17-fubini-for-grothendieck-constructions.rzk.md::grothendieck-fubini-colimit-comparison
  - external/rzk-formalizations/src/categories/29-limits-and-colimits-in-total-types.rzk.md::cocartesian-total-colimit
  - external/rzk-formalizations/src/categories/81a-inner-horn-to-unit-cofinality.rzk.md::cofinality-of-realised-inner-horn-to-unit
  - external/rzk-formalizations/src/categories/81b-interval-endpoint-cofinality.rzk.md::is-initial-functor-realised-interval-start
  - external/rzk-formalizations/src/categories/81b-interval-endpoint-cofinality.rzk.md::is-final-functor-realised-interval-end
  - external/rzk-formalizations/src/categories/99r-left-kan-cartesian-comma-squares.rzk.md::equiv-pointwise-left-kan-reflected-comma-pullback
  - external/rzk-formalizations/src/categories/99s-weighted-restriction-counit.rzk.md::equiv-weighted-restriction-counit-of-reflected-values
lean_refs:
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::toKanHomotopyCategory_preservesFiniteProducts
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::isIso_toKanHomotopyCategory_map_iff_of_kan
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::kanHomotopyEnrichmentMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::isIso_toKanHomotopyCategory_map_of_anodyneExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::map_eq_of_homotopy_of_inverts_anodyneExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::toKanHomotopyCategory_isLocalization_of_le
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanReplacement.lean::toKanHomotopyCategory_isLocalization
  - external/higher-topos-theory/HigherToposTheory/Chapter1/FundamentalGroupoidComparison.lean::homotopyCategoryIsoFundamentalGroupoid
  - external/lean-formalizations/LeanFormalizations/Quasicategories/HomotopyGroupoidCriterion.lean::kanComplex_iff_quasicategory_and_isGroupoid
  - external/lean-formalizations/LeanFormalizations/Quasicategories/HomotopyGroupoidCriterion.lean::leftFibrations_terminal_iff_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/HomotopyGroupoidCriterion.lean::rightFibrations_terminal_iff_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::milestoneFinalConstantFunctor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::boundaryLastVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::IsFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::constFunctorVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::isFinal_constFunctor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::isFinal_constFunctor_quasicategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::isFinal_stdSimplexOne_one
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalObjects.lean::not_isFinal_stdSimplexOne_zero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalVertices.lean::finalVertices_eq_bot_or_contractibleKan
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InnerAnodyneVertices.lean::innerAnodyneExtensions.bijective_app_zero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InnerAnodyneRestriction.lean::innerAnodyneExtensions.rlp_pre
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialFibrationIsoClasses.lean::bijective_hoIsoClasses_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialFibrationIsoClasses.lean::exists_coherentSection_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::innerAnodyneExtensions.categoricalEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::categoricalEquivalence_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::coherentIso.categoricalEquivalence_sourceInclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::coherentIso.not_innerAnodyne_sourceInclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalEquivalences.lean::categoricalFibrations_le_quasicategoryIsofibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentCylinder.lean::coherentIso.rlp_cylinder_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentCylinder.lean::coherentIso.categoricalEquivalence_cylinder_endpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentCylinder.lean::coherentIso.sourceContraction_equations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentIntervalSimplices.lean::mem_nonDegenerate_iff_adjacent_ne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentIntervalSimplices.lean::nonDegenerateEquivBool
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FunctionSpaceVertices.lean::functionSpaceVertexEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/FunctorSimplicialSets.lean::functorSimplicialSetSimplexEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/FunctorSimplicialSets.lean::functorSimplicialSetSimplexEquiv_naturality
  - external/higher-topos-theory/HigherToposTheory/Chapter1/FunctorSimplicialSets.lean::functorSimplicialSet_quasicategory
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinBifunctor
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::terminalAugmentation_empty
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinStdIso
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinStdIso_inl
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinStdIso_inr
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinStdIso_naturality
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinLeftUnitIso
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinLeftUnitIso_hom
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinRightUnitIso
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoin.lean::simplicialJoinRightUnitIso_hom
  - external/higher-topos-theory/HigherToposTheory/Chapter1/AugmentedOrdinalCuts.lean::augmentedOrdinalMapEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/AugmentedOrdinalCuts.lean::augmentedOrdinalCut_spec
  - external/higher-topos-theory/HigherToposTheory/Chapter1/AugmentedOrdinalCuts.lean::augmentedOrdinalCutFactorization
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinDegreewise.lean::augmentedJoinCutIndex_final
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv_mk
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv_map
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinMonomorphisms.lean::simplicialJoin_map_mem_range_iff
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialJoinMonomorphisms.lean::simplicialJoin_map_mono
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialCones.lean::simplicialLeftCone
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialCones.lean::simplicialRightCone
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialCones.lean::simplicialLeftConeVertex_map
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialCones.lean::simplicialRightConeVertex_map
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategory
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategorySimplexEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryStdHomEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryStdHomEquiv_naturality
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialJoinUnderRight_preservesColimitsOfShape
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryHomEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryHomEquiv_naturality
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryHomEquiv_stdSimplex
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryRightFibration.lean::simplicialOvercategoryProjection
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryRightFibration.lean::simplicialOvercategoryProjection_homEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryRightFibration.lean::isRightFibration_simplicialOvercategoryProjection
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryRightFibration.lean::quasicategory_simplicialOvercategory
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryChange
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryHomEquiv_change
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryChange_projection
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryFiberChange
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryFiberChange_fst
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryChange.lean::simplicialOvercategoryFiberChange_snd
  - external/higher-topos-theory/HigherToposTheory/Chapter2/FirstOuterHornEquivalences.lean::firstOuterHornInitialEdge_ι
  - external/higher-topos-theory/HigherToposTheory/Chapter2/FirstOuterHornEquivalences.lean::exists_firstOuterHornExtension_of_equivalence
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialOvercategoryAtSimplex
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialJoinUnderLeft_preservesColimitsOfShape
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialUndercategory
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialUndercategoryAtSimplex
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialUndercategoryHomEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SimplicialOvercategories.lean::simplicialUndercategoryHomEquiv_naturality
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SliceNerve.lean::nerveOvercategoryIso
  - external/higher-topos-theory/HigherToposTheory/Chapter1/SliceNerve.lean::nerveOvercategoryIso_hom_app_forget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalInverses.lean::categoricalEquivalences_iff_exists_inverse
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::coherentIsoEvaluation
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::functionSpaceIsoClass_eq_iff_exists_coherentHomotopy
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::HasCoherentHomotopyInverse
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::categoricalEquivalences_iff_hasCoherentHomotopyInverse
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryRepresentableEquivalences.lean::QCat.hasCoherentHomotopyInverse_iff_representable
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryHomotopyCategories.lean::homotopyCategoryFunctionSpaceComparison
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryHomotopyCategories.lean::homotopyCategoryEquivalenceOfCoherentInverse
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryHomotopyCategories.lean::isEquivalence_hoFunctor_map_of_categoricalEquivalences
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/QuasicategoryHomotopyCategories.lean::kanComplex_iff_of_categoricalEquivalences
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanCategoricalEquivalences.lean::categoricalEquivalences_iff_hasSimplicialHomotopyInverse_of_kan
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanCategoricalEquivalences.lean::isIso_toKanHomotopyCategory_map_iff_kanTests
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanCategoricalEquivalences.lean::categoricalEquivalences_iff_kanComplex_and_isIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanCategoricalEquivalences.lean::categoricalEquivalences_kanReplacementUnit_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalInverses.lean::categoricalEquivalences_iff_postcomposition
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalRestrictionEquivalences.lean::categoricalEquivalences_iff_pre
  - external/lean-formalizations/LeanFormalizations/Quasicategories/QuasicategoryReplacement.lean::categoricalEquivalences_quasicategoryReplacement_map_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalProducts.lean::categoricalEquivalences.tensorHom
  - external/lean-formalizations/LeanFormalizations/InfinityCosmos/CoherentEndpointPushoutProduct.lean::categoricalAnodyneExtensions_coherentSource_pushoutProduct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/Isofibrations.lean::quasicategoryIsofibrations_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/Isofibrations.lean::quasicategoryIsofibrations_terminal_from
  - external/lean-formalizations/LeanFormalizations/Quasicategories/Isofibrations.lean::coherentIso.rlp_terminal_from
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoin.lean::simplicialJoinStdIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinStdNaturality.lean::simplicialJoinStdIso_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinQuasicategory.lean::quasicategory_simplicialJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointJoinFaceIndices.lean::tensorHomOf_point_delta
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointJoinFaceIndices.lean::tensorHomOf_delta_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OrdinalSumCuts.lean::cut_spec
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OrdinalSumCuts.lean::cut_unique
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OrdinalSumCuts.lean::recombine
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalVertices.lean::homOrderHomEquiv_inl_val
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalVertices.lean::homOrderHomEquiv_inr_val
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::joinIndexToCut_index
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::joinIndexToCut_eq
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::joinCutFunctor_final
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv_mk
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDegreewise.lean::simplicialJoinDegreeEquiv_map
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinStdEvaluation.lean::augmentedJoinStdIso_apply_index
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinMonomorphisms.lean::simplicialJoin_map_mem_range_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinMonomorphisms.lean::simplicialJoin_map_mono
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::tensor_mem_range_inl
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::tensor_mem_range_inr
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinCutIndex.lean::joinCutObject_range_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHorn.lean::prefixPointJoinStdIso_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHorn.lean::prefixPointJoinHorn_image
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHorn.lean::prefixPointJoinHorn_sup_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SubcomplexRangePushout.lean::isPushout_of_range_sup_inf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHornIntersection.lean::prefixPointJoinHorn_preimage_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHornIntersection.lean::prefixPointJoinHorn_inf_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHornPushout.lean::prefixPointJoinHorn_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHornPushout.lean::prefixPointJoinHornToHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHornPushout.lean::prefixPointJoinBaseToHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryLeftFibration.lean::leftFibrations_joinExtensionsProjection_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryLeftFibration.lean::quasicategory_joinExtensions_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OrdinalJoinCofaces.lean::tensorHomOf_delta_id
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexUnions.lean::simplicialJoin_range_iSup_left
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexUnions.lean::simplicialJoin_range_iSup_right
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexPushout.lean::simplicialJoin_range_subcomplex_inf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexPushout.lean::simplicialJoin_subcomplex_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexPushout.lean::simplicialJoin_range_inf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSubcomplexPushout.lean::mono_of_isPushout_join
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoin.lean::standardBoundaryHornJoinIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoin.lean::standardBoundaryHornJoinIndex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoin.lean::standardBoundaryHornJoin_range_sup
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoinPushout.lean::standardBoundaryHornJoin_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoinPushout.lean::standardBoundaryJoinToHorn_comp_inclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoinPushout.lean::standardHornJoinToHorn_comp_inclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardBoundaryHornJoinPushout.lean::standardBoundaryHornJoin_innerAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroBoundaryHornJoinPushout.lean::zeroBoundaryHornJoin_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroBoundaryHornJoinPushout.lean::zeroBoundaryJoinToHorn_comp_inclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroBoundaryHornJoinPushout.lean::zeroBoundaryHornJoin_innerAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRestriction.lean::leftJoinExtensionsRestrict
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRestriction.lean::leftJoinExtensionsRestrict_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRestriction.lean::leftJoinExtensionsRestrict_homEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeComparison.lean::leftJoinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeComparison.lean::leftJoinExtensionsRelativeComparison_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeComparison.lean::leftJoinExtensionsRelativeComparison_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftHornRelativeOvercategoryLifting.lean::hasLiftingProperty_leftJoinExtensionsRelativeComparison_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftHornRelativeOvercategoryLifting.lean::rlp_monomorphisms_leftJoinExtensionsRelativeComparison_horn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftHornRelativeOvercategoryLifting.lean::hasLiftingProperty_of_leftJoinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftHornRelativeOvercategoryLifting.lean::innerAnodyneExtensions_of_isPushout_join_leftHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinInnerAnodyneExtensions.lean::innerAnodyneExtensions_of_isPushout_join_of_leftAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinInnerAnodyneExtensions.lean::innerAnodyneExtensions_of_isPushout_of_rightAnodyne_join
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinHornAnodyneExtensions.lean::rightAnodyneExtensions_of_isPushout_join_horn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinHornAnodyneExtensions.lean::leftAnodyneExtensions_of_isPushout_horn_join
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeLeftFibration.lean::leftFibrations_leftJoinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeLeftFibration.lean::leftAnodyneExtensions_of_isPushout_join
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeLeftFibration.lean::fibration_leftJoinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeLeftFibration.lean::leftAnodyneExtensions_of_isPushout_join_of_anodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeTrivialFibration.lean::rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRestriction.lean::joinExtensionsRestrict
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRestriction.lean::joinExtensionsRestrict_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRestriction.lean::joinExtensionsRestrict_homEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeComparison.lean::joinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeComparison.lean::joinExtensionsRelativeComparison_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeComparison.lean::joinExtensionsRelativeComparison_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeLifting.lean::hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeLifting.lean::hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout_of_hasLiftingProperty
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeLifting.lean::hasLiftingProperty_of_joinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeLeftFibration.lean::leftFibrations_joinExtensionsRelativeComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeTrivialFibration.lean::rlp_monomorphisms_joinExtensionsRelativeComparison_of_rightAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeTrivialFibration.lean::rlp_monomorphisms_joinExtensionsRelativeComparison_of_anodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryRelativeTrivialFibration.lean::rlp_monomorphisms_joinExtensionsRelativeComparison_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryJoinLifting.lean::hasLiftingProperty_leftJoinExtensionsRestrict_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftHornOvercategoryRestriction.lean::rlp_monomorphisms_leftJoinExtensionsRestrict_horn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryLeftFibration.lean::leftFibrations_joinExtensionsProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/UndercategoryLeftFibration.lean::quasicategory_joinExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalJoinReversal.lean::revEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalJoinReversal.lean::revTensorIso_inl
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalJoinReversal.lean::revTensorIso_inr
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalJoinReversal.lean::revTensorNatIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedJoinReversal.lean::augmentedJoinReverseIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedJoinReversal.lean::augmentedJoinReverseIso_app_unit
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedJoinReversal.lean::augmentedJoinReverseIso_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinOpposite.lean::simplicialJoinOpIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinOpposite.lean::simplicialJoinOpIso_inl
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinOpposite.lean::simplicialJoinOpIso_inr
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinOpposite.lean::simplicialJoinOpIso_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::leftJoinExtensionsOpIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::leftJoinExtensionsOpIso_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FibrationDuality.lean::innerFibrations_iff_op_innerFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FibrationDuality.lean::quasicategory_op
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FibrationDuality.lean::rightFibrations_iff_op_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRightFibration.lean::rightFibrations_leftJoinExtensionsProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRightFibration.lean::quasicategory_leftJoinExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OrdinalJoinCofaces.lean::tensorHomOf_id_delta
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoin.lean::simplicialJoinInl_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoin.lean::simplicialJoinInr_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoin.lean::simplicialJoinUnderLeft
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoin.lean::simplicialJoinUnderRight
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnit.lean::isIso_simplicialJoinInl_initial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnit.lean::isIso_simplicialJoinInr_initial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnit.lean::augmentedJoinAssociator
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnit.lean::augmentedJoinAssociator_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAugmentation.lean::augmentedJoinEmptyValueIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAugmentation.lean::terminalAugmentationJoinIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAugmentation.lean::terminalAugmentationJoinIso_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAssociativity.lean::simplicialJoinAssociator
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAssociativity.lean::simplicialJoinAssociator_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinMonoidal.lean::simplicialJoin_pentagon
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinMonoidal.lean::simplicialJoin_triangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinMonoidal.lean::simplicialJoinMonoidalCategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinPushouts.lean::simplicialJoinLeft_preservesConnectedColimits
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinPushouts.lean::simplicialJoinRight_preservesConnectedColimits
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnderColimits.lean::simplicialJoinUnderLeft_preservesColimitsOfShape
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinUnderColimits.lean::simplicialJoinUnderRight_preservesColimitsOfShape
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::joinExtensionsSimplexEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::joinExtensionsProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::leftJoinExtensionsSimplexEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::leftJoinExtensionsProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::joinExtensionsArrow
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensions.lean::leftJoinExtensionsArrow
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensionsAdjunction.lean::simplicialJoinUnderLeftAdjunction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinExtensionsAdjunction.lean::simplicialJoinUnderRightAdjunction
---

# 01. Basic $(\infty,1)$-Categories, Limits, Cofinality & Kan Extensions

## Mathematical Scope

Core formal $(\infty,1)$-category theory prerequisite to HTT and HA (cf. Lurie HTT Ch. 4, Kerodon Ch. 7, Riehl–Verity Ch. 2–4, CCW):
- Final/initial objects in functor categories $B^A$
- Adjunctions (transposing, unit/counit, postcomposition lifting, uniqueness & comparison coherence)
- Limits & colimits (pointwise computation in functor categories, preservation/reflection)
- Cofinality & Quillen's Theorem A (weakly contractible comma categories)
- Pointwise left/right Kan extensions, binary & triple composition coherence, fiberwise Kan extensions, and Beck–Chevalley mates

## Bilingual Correspondence (Model & Hypothesis Tracking)

| Theorem / Concept | Synthetic (Rzk Seed) | Analytic (Lean 4 Target in `lean-formalizations`) | Model | Hypotheses Correspondence |
|---|---|---|---|---|
| Fundamental groupoid (HTT Remark 1.2.3.4) | — | `homotopyCategoryIsoFundamentalGroupoid` | Simplicial sets | For a Kan complex the canonical comparison from its homotopy category to its simplicial fundamental groupoid is an isomorphism of categories that preserves vertices and generating edges in both directions. |
| Book coherent ordinal thickening and nerves (HTT 1.1.5.1 and 1.1.5.3–5) | — | **Reused**: `SimplicialThickening`, `SimplicialThickening.functor`. **Proved**: `thickeningFunctor_endpointVertex`, `cosimplicialThickening`, `simplicialNerveHomSimplexEquiv_naturality`, `simplicialNerveFunctorIso`, `singularEnrichmentHomIso`, `topologicalNerve` | Book simplicial categories, topological categories and `SSet` | Ordinal thickenings form a cosimplicial simplicial category and their maps preserve the endpoint vertex. Maps from standard simplices into the nerve correspond naturally to enriched functors. The topological nerve uses the actual singular enrichment, whose products and hom comparisons come from the compact Hausdorff test simplices. |
| Simplicial nerve of a locally Kan simplicial category (HTT Proposition 1.1.5.10) | — | **Reused**: `CategoryTheory.SimplicialNerve.quasicategory` | Shared simplicial categories and `SSet` | Every actual inner horn in the simplicial nerve has a filler when all mapping simplicial sets are Kan. The proof uses the licensed TauCeti rigidified horn comparison and supports independent object and hom universes. |
| Inner fibration of simplicial nerves (HTT Remark 1.1.5.11) | — | **Proved**: `CategoryTheory.SimplicialNerve.innerFibration_map`. **Reused in the Book**: `simplicialNerveMap_innerFibration` | Shared and Book simplicial categories and `SSet` | If a simplicial functor induces a Kan fibration on each mapping simplicial set, the actual nerve map lifts every inner horn over the prescribed bottom simplex. The Book uses the shared relative construction through its definitionally identical postcomposition map. |
| Book topological nerve is a quasicategory (HTT Corollary 1.1.5.12) | — | **Proved**: `topologicalNerve_quasicategory` | Book topological categories and `SSet` | For any topological category, the actual singular mapping simplicial sets are Kan by their natural comparison with ordinary singular sets. The shared locally Kan nerve theorem then gives inner-horn fillers in the actual topological nerve. |
| Simplicial categories and their degreewise description (HTT Definition 1.1.4.1 and Remark 1.1.4.2) | — | **Reused**: `SmallSimplicialCategory`. **Proved**: `degreewiseCategoriesFullyFaithful`, `degreewiseCategoryOfFixedObjectsIso`, `exists_degreewiseCategoriesIso_iff_constantObjects` | Book `SSet`-enriched categories and simplicial diagrams of `Cat` | A diagram arises from a simplicial enrichment exactly when its underlying object simplicial set is isomorphic to a constant diagram. The reconstruction recovers the whole diagram, and natural transformations correspond to enriched functors. |
| Homotopy enrichment via Kan replacement (HTT §1.1.4) | `is-discrete-reflection-product-of-reflections` | **Proved in the Kan model**: `toKanHomotopyCategory_preservesFiniteProducts`, `isIso_toKanHomotopyCategory_map_iff_of_kan`, `kanHomotopyEnrichmentMap` | Synthetic discrete reflection and the simplicial homotopy category of Kan complexes | Rzk assumes FunExt and two given reflections. Lean constructs an anodyne replacement for every simplicial set and transports enriched functors. Invertibility detects actual homotopy inverses between Kan inputs. The synthetic comparison, identification with the geometric localization H and Definitions 1.1.4.4 and 1.1.5.14 remain open. |
| Localization at anodyne extensions (HTT §1.1.4, CIS-2, CIS-4) | — | **Proved** `isIso_toKanHomotopyCategory_map_of_anodyneExtensions`, `map_eq_of_homotopy_of_inverts_anodyneExtensions`, `toKanHomotopyCategory_isLocalization_of_le`, `toKanHomotopyCategory_isLocalization` | `SSet`, `KanHomotopyCategory` | The Kan homotopy category localizes all simplicial sets at anodyne extensions and at any larger class inverted by the same functor. Comparison with geometric weak equivalences remains open. |
| Coherent realization and its objects (HTT §1.1.5 and object labels of Definition 1.1.5.14) | — | **Proved**: `coherentRealization`, `coherentRealizationAdjunction`, `coherentRealizationStdSimplexIso`, `coherentRealizationObjectsIso`, `coherentRealizationObjectsIso_stdSimplex` | Book simplicial categories and `SSet` | Small colimits of simplicial categories are formed degreewise. The pointwise extension of the ordinal thickening is left adjoint to the simplicial nerve. Its objects are naturally the vertices of the original simplicial set, with the canonical ordinal labels on standard simplices. |
| Book right mapping spaces are Kan (HTT Proposition 1.2.2.3) | — | **Proved**: `rightMappingSpaceStdSimplexEquiv`, `rightMappingSpaceStdSimplexEquiv_naturality`, `rightMappingSpace_kanComplex` | Book `SSet` | The strict fiber has the actual ambient simplices with constant prefix and prescribed last vertex. Every simplex operator acts on the prefix and fixes that vertex. Any pair of vertices of a quasicategory gives a Kan complex. |
| Book first outer horn criterion for equivalence (HTT Proposition 1.2.4.3) | — | **Proved**: `isIso_homMk_iff_fillsFirstOuterHorns`, `firstOuterHornInitialEdge_ι` | Book `SSet` | In any quasicategory a map from the standard edge is invertible in the homotopy category exactly when every first outer horn of dimension at least two with that initial edge extends. The converse uses the actual first outer horns in dimensions two and three to obtain both inverse triangles. |
| Kan complexes as ∞-groupoids (HTT Proposition 1.2.5.1) | — | **Proved**: `kanComplex_iff_quasicategory_and_isGroupoid`, `leftFibrations_terminal_iff_kanComplex`, `rightFibrations_terminal_iff_kanComplex` | `SSet` | For an arbitrary simplicial set, Kan fibrancy is equivalent to each one-sided horn filling condition and to being a quasicategory with groupoid homotopy category. |
| Book four-way Kan criterion (HTT Proposition 1.2.5.1) | — | **Proved**: `kanComplex_iff_quasicategory_and_homotopyGroupoid`, `leftHornFilling_iff_kanComplex`, `rightHornFilling_iff_kanComplex`, `isLeftFibration_terminal_iff_kanComplex`, `isRightFibration_terminal_iff_kanComplex` | Book `SSet` | For every simplicial set the groupoid condition and both actual one-sided horn extension tests are equivalent to the Kan condition. The terminal projections give the same tests through the Book lifting predicates. |
| Constant functor at final object is final in $B^A$ | `is-final-constant-is-final` (`01-final-objects.rzk.md`) | **Proved**: `IsFinal`, `isFinal_constFunctor`, `isFinal_constFunctor_quasicategory` (`FinalObjects.lean`, Mathlib `v4.35.0`) | Quasicategory / `SSet` (direct) / CSS (via Track 05) | Rzk: `FunExt` (no Segalness needed); Lean: arbitrary `A B : SSet.{u}` via boundary-lifting `IsFinal` (HTT Prop. 1.2.12.4) + `[Quasicategory B]` specialization; witnesses `isFinal_stdSimplexOne_one`, `not_isFinal_stdSimplexOne_zero` |
| Space of final vertices (HTT Prop. 1.2.12.9) | — | **Proved**: `finalVertices_eq_bot_or_contractibleKan` | Quasicategory / `SSet` | The full subcomplex on boundary-defined strongly final vertices is empty or a Kan complex with a trivial terminal projection. The proof applies to arbitrary simplicial sets with the boundary predicate of HTT Def. 1.2.12.3. |
| Simplicial joins (HTT Def. 1.2.8.1) | — | **Constructed**: `simplicialJoinBifunctor`, `simplicialJoinStdIso`; **Proved**: `simplicialJoinInl_naturality`, `simplicialJoinInr_naturality` | `SSet` | The join applies to arbitrary same-universe simplicial sets. Its two inclusions are natural in both factors and agree with the ordered block inclusions on representables. The construction supplies the joins used for cones and slices. |
| Book join and ordered-sum comparison (HTT Def. 1.2.8.1) | — | **Constructed**: `simplicialJoinBifunctor`, `simplicialJoinStdIso`; **Proved**: `terminalAugmentation_empty`, `simplicialJoinStdIso_inl`, `simplicialJoinStdIso_inr`, `simplicialJoinStdIso_naturality`, `simplicialJoinLeftUnitIso`, `simplicialJoinRightUnitIso` with their inclusion equations | Book `SSet` | The public Book bifunctor and both inclusions now use the shared pointwise Kan extension with singleton augmentation. For nonempty standard simplices the inclusions match the two ordinal blocks and the comparison is natural in both inputs. If either factor is initial the actual inclusion of the other factor is an isomorphism. The remaining monoidal structure is planned. |
| Book and shared join comparison (HTT Def. 1.2.8.1) | — | **Proved**: `augmentedJoinComparison_unit`, `simplicialJoinBifunctorComparison`, `simplicialJoinComparison_inl`, `simplicialJoinComparison_inr`, `simplicialJoinComparison_degreeEquiv_mk` | Book and shared `SSet` | The natural comparison goes from the original Book restriction in `LegacyJoin` to the shared join after reindexing ordinal sum. It preserves both input inclusions and all actual cut summands in all degrees, including either empty block. |
| Join models (HTT §1.2.8) | `homotopy-join`, `is-contr-homotopy-join-is-contr-right`, `equiv-maps-from-join-and-extensions` | `simplicialJoinBifunctor`, `simplicialJoinDegreeEquiv` | Types and ordered simplicial sets | The type-level pushout of the product projections is contractible for a contractible right input. Its mapping formula uses FunExt. The ordered simplicial join of two points is the directed interval. No comparison preserving the ordered cuts is claimed. |
| Book colimits of joins under a fixed factor (HTT Rem. 1.2.8.2) | — | **Proved**: `simplicialJoinUnderRight_preservesColimitsOfShape`, `simplicialJoinUnderLeft_preservesColimitsOfShape` | Book `SSet` / undercategory | With either factor fixed the functor preserves colimits under its canonical inclusion for index types in the common universe. The characterization by standard simplices is planned. |
| Book ordered cuts of augmented ordinal maps (HTT Def. 1.2.8.1) | — | **Proved**: `augmentedOrdinalMapEquiv`, `augmentedOrdinalCut_spec`, `augmentedOrdinalCutFactorization` | Book `AugmentedSimplexCategory` | Inverse images in the left block determine an initial segment. The unique pair of actual ordinal maps reconstructs the original map along the canonical source split, including empty blocks. This supplies the finite ordinal step of the degreewise join formula. |
| Book degreewise join (HTT Def. 1.2.8.1) | — | **Proved**: `augmentedJoinCutIndex_final`, `simplicialJoinDegreeEquiv`, `simplicialJoinDegreeEquiv_mk`, `simplicialJoinDegreeEquiv_map` | Book `SSet` | The actual Kan index has the discrete cuts as a final subdiagram. Each ordinary degree is the dependent sum of products over cuts with singleton empty factors. The summand inclusions are actual Kan legs and input maps act within the indicated summand. |
| Book images and monomorphisms of joins (HTT Def. 1.2.8.1) | — | **Proved**: `simplicialJoin_map_mem_range_iff`, `simplicialJoin_map_mono` | Book `SSet` | In each cut the image of an arbitrary join map is the product of the augmented images. Joining two monomorphisms yields a monomorphism. |
| Joins of quasicategories ([HTT 1.2.8.3](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=59), Joyal) | **Partial** [#811](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/811) proves `equiv-endpoint-join-family-start`, `equiv-endpoint-join-family-end` and `iff-endpoint-join-preserves-segal` for endpoint data over the realised interval. | **Proved** `quasicategory_simplicialJoin` | Realised interval in Rzk and shared `SSet` | For all `X Y : SSet.{u}` with `X.Quasicategory` and `Y.Quasicategory`, including empty inputs. The interval projection classifies cuts of the actual Kan extension and both blocks of a mixed cut lie in the inner horn. [TauCeti](https://github.com/TauCetiProject/TauCeti/blob/fbeda6c2032bcedbd0c2be03f6aca7f38f0f65be/TauCeti/AlgebraicTopology/SimplicialSet/Join/Basic.lean) uses endpoint data and [SerrePositivity](https://github.com/unaoya/SerrePositivity/blob/d5ba1dd6c7b8fe902324105c69cf61dc4124e6ac/SerrePositivity/InfinityCategories/Kerodon/FibrationsOfInfinityCategories/CovariantTransport/JoinQuasicategory.lean) uses explicit cuts. HCF proves the needed generator and restriction identities directly. In Rzk the endpoint families recover the inputs under FunExt. Under ExtExt, preserving all Segal pairs is equivalent to Segality of the interval and Segal exponentiability of both endpoint path families. These three conditions and the identification with the directed join in a sound model remain open. The homotopy pushout join in 67, 68 and 97 and sHoTT’s `join-square-arrow` give no such identification. No #31 transport or Book coverage is claimed. |
| Book simplicial cones (HTT Notation 1.2.8.4) | — | **Constructed**: `simplicialLeftCone`, `simplicialRightCone`; **Proved**: `simplicialLeftConeVertex_map`, `simplicialRightConeVertex_map` | Book `SSet` | Join with the point on the indicated side gives the two cone functors. The diagram and point inclusions are natural, and the point inclusion supplies the distinguished vertex. |
| Book diagram overcategory (HTT Proposition 1.2.9.2) | — | **Constructed**: `simplicialOvercategory`; **Proved**: `simplicialOvercategoryHomEquiv`, `simplicialOvercategoryHomEquiv_naturality`, `simplicialOvercategoryHomEquiv_stdSimplex` | Book `SSet` | For any diagram and any simplicial probe, maps into the overcategory correspond naturally to maps out of the actual join with the prescribed right restriction. On standard simplices the equivalence recovers the existing one. The actual Book slice agrees with the shared slice on every probe, over the ambient simplicial set and on both projections after arbitrary base change. |
| Book overcategory quasicategory (HTT Proposition 1.2.9.3, first assertion) | — | **Proved**: `isRightFibration_simplicialOvercategoryProjection`, `quasicategory_simplicialOvercategory` | Book `SSet` | For every simplicial diagram in a quasicategory, the projection that retains the free left factor is a right fibration. Its domain is a quasicategory. Invariance under categorical equivalences remains planned. |
| Book induced overcategory and fixed-vertex fiber maps (HTT Proposition 1.2.9.3 and dual of Lemma 2.4.5.1) | — | **Constructed**: `simplicialOvercategoryChange`, `simplicialOvercategoryFiberChange`; **Proved**: `simplicialOvercategoryHomEquiv_change`, `simplicialOvercategoryChange_projection`, `simplicialOvercategoryFiberChange_fst`, `simplicialOvercategoryFiberChange_snd` | Book `SSet` | Change restricts the diagram and postcomposes in the ambient simplicial set on every probe. It commutes with projection and gives the specified two legs on the strict vertex pullback. The equivalence conclusions remain planned. |
| Book overcategory of a simplex and ordinary slice nerve (HTT Remarks 1.2.9.4 and 1.2.9.6) | — | **Constructed**: `simplicialOvercategoryAtSimplex`; **Proved**: `nerveOvercategoryIso`, `nerveOvercategoryIso_hom_app_forget` | Book `SSet` / ordinary categories | The diagram at a simplex is its Yoneda map. At an object of an ordinary nerve the point overcategory is naturally isomorphic to the nerve of the ordinary slice. Forgetting the maps to the fixed object recovers the entire initial chain. |
| Book diagram undercategory (HTT Remark 1.2.9.5) | — | **Constructed**: `simplicialUndercategory`, `simplicialUndercategoryAtSimplex`; **Proved**: `simplicialUndercategoryHomEquiv`, `simplicialUndercategoryHomEquiv_naturality` | Book `SSet` | For any diagram and probe, maps into the undercategory correspond naturally to maps from the actual join extending the diagram on the left. The simplex notation uses its Yoneda map. |
| Join indexing for overcategories and undercategories (HTT §1.2.9, CIS-1) | — | **Constructed**: `simplicialJoinUnderLeft`, `simplicialJoinUnderRight` | `SSet` | For any fixed simplicial set $K$, the join with $K$ on either side is functorial under its canonical copy of $K$. Restriction to standard simplices gives the indexing used in the slice and coslice constructions. |
| Naturality of joins of standard simplices (HTT §1.2.8, CIS-1) | — | **Proved**: `simplicialJoinStdIso_naturality` | `SSet` | Under the existing join comparison, the join of two arbitrary simplex-category maps is the standard-simplex map of their ordered sum. |
| Cofaces in point joins (HTT §1.2.8, CIS-1) | — | **Proved**: `tensorHomOf_point_delta`, `tensorHomOf_delta_point` | `AugmentedSimplexCategory` | Prepending a point shifts the omitted vertex by one. Appending a point keeps the omitted vertex in the original block. |
| Cuts of maps into ordered sums (HTT §1.2.8, CIS-1) | — | **Proved**: `OrdinalSum.cut_spec`, `OrdinalSum.cut_unique`, `OrdinalSum.recombine` | `Fin`, `OrderHom` | A finite monotone map splits at the unique cut into its two ordered-block restrictions. Recombining the restrictions recovers the original map. |
| Augmented ordinal vertex coordinates (HTT §1.2.8, CIS-1) | — | **Proved**: `homOrderHomEquiv`, `homOrderHomEquiv_inl_val`, `homOrderHomEquiv_inr_val` | `AugmentedSimplexCategory` | The actual augmented simplex maps identify with monotone maps on vertices, including the empty ordinal. The two ordered-sum inclusions preserve the left indices and shift the right indices by the size of the left block. |
| Cut objects in the join index (HTT §1.2.8, CIS-1) | — | **Proved**: `joinIndexToCut_index`, `joinIndexToCut_eq`, `joinCutFunctor_final` | `CostructuredArrow augmentedOrdinalSum` | Each index admits exactly one arrow to the canonical split of its cut, and only to that split. The discrete cut family is final for the pointwise join. |
| Degreewise simplicial join (HTT §1.2.8, CIS-1) | — | **Proved**: `simplicialJoinDegreeEquiv`, `simplicialJoinDegreeEquiv_mk`, `simplicialJoinDegreeEquiv_map` | `SSet` | In each ordinary degree the join simplices form the dependent sum of products over all vertex cuts. The inclusion maps are the actual Kan cocone legs, and input maps act on the matching factors within each cut. |
| Evaluation of the standard-simplex join comparison (HTT §1.2.8, CIS-1) | — | **Proved**: `augmentedJoinStdIso_apply_index` | `AugmentedSimplexCategory` | The comparison evaluates each actual cocone generator by composing its index map with the ordered sum of the two augmented representable maps. |
| Images of simplicial join maps (HTT §1.2.8, CIS-1) | — | **Proved**: `simplicialJoin_map_mem_range_iff`, `simplicialJoin_map_mono` | `SSet` | Within each cut, the image of the join map is the product of the two augmented images. Joining monomorphisms gives a monomorphism. |
| Vertex images of ordinal joins (HTT §1.2.8, CIS-1) | — | **Proved**: `tensor_mem_range_inl`, `tensor_mem_range_inr`, `joinCutObject_range_comp` | `AugmentedSimplexCategory` | A target vertex is hit exactly when its coordinate is hit in the matching block. Precomposition with the canonical index of a cut preserves the full image. |
| Prefixed point-join horns (HTT §1.2.8–9, CIS-1) | — | **Proved**: `prefixPointJoinStdIso_base`, `prefixPointJoinHorn_image`, `prefixPointJoinHorn_sup_base` | `SSet` | With a point prepended, the joined positive-dimensional horn maps to the union of its shifted faces. Adding the base face gives the horn at the successor of the original omitted index. |
| Pushouts from simplicial range unions (CIS-1) | — | **Proved**: `SSet.Subcomplex.isPushout_of_range_sup_inf` | `SSet` / subcomplex | A commuting square with monomorphic ambient legs and common composite presents the union as a pushout when their intersection equals the range of the common source. |
| Base intersection of a prefixed point-join horn (HTT §1.2.8–9, CIS-1) | — | **Proved**: `prefixPointJoinHorn_preimage_base`, `prefixPointJoinHorn_inf_base` | `SSet` / subcomplex | Pulling back the joined horn image along the base coface recovers the source horn, and its intersection with the base is the image of that horn within the base. |
| Prefixed point-horn pushout (HTT Lemma 2.1.2.3, CIS-1) | — | **Proved**: `prefixPointJoinHorn_isPushout`, `prefixPointJoinHornToHorn_ι`, `prefixPointJoinBaseToHorn_ι` | `SSet` | The shifted horn is the pushout of the point-joined horn and its full base. The two maps compose with the ambient inclusion to the actual join comparison and base coface. |
| Point undercategory left fibration (HTT Cor. 2.1.2.2, CIS-1) | — | **Proved**: `leftFibrations_joinExtensionsProjection_point`, `quasicategory_joinExtensions_point` | Quasicategories | For a vertex of a quasicategory, its point undercategory projects by a left fibration and is itself a quasicategory. The proof fills the shifted inner horn obtained from the point-join pushout. |
| Cofaces in standard-simplex joins (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `tensorHomOf_delta_id`, `tensorHomOf_id_delta` | `AugmentedSimplexCategory` | For arbitrary standard factors the left coface keeps its omitted vertex, while the right coface shifts by the number of vertices in the left block. |
| Nonempty unions of joined subcomplexes (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `simplicialJoin_range_iSup_left`, `simplicialJoin_range_iSup_right` | `SSet` | Joining with any fixed simplicial set distributes over the ambient images of nonempty subcomplex unions in either variable. |
| Pushout of joined subcomplexes (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `simplicialJoin_range_subcomplex_inf`, `simplicialJoin_subcomplex_isPushout` | `SSet` | For subcomplexes of either factor, the joined images meet in the image of their join. Their ambient union is a pushout along the two actual joined inclusions. |
| Monomorphisms from joined pushouts (HTT §2.1.2, CIS-1) | — | **Proved**: `simplicialJoin_range_inf`, `mono_of_isPushout_join` | `SSet` | For arbitrary maps the two joined images intersect in the image of the join of the maps. If both maps are monic, the comparison from their actual joined pushout into the ambient join is monic. |
| Standard boundary–horn join union (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `standardBoundaryHornJoin_range_sup` | `SSet` | For positive-dimensional standard factors, the images of the joined left boundary and right horn unite to the horn with the omitted index shifted by the left vertex count. Both endpoint indices are included. |
| Standard boundary–horn join pushout (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `standardBoundaryHornJoin_isPushout`, `standardBoundaryHornJoin_innerAnodyne` | `SSet` | The shifted horn is the pushout of the joined boundary and joined horn for positive-dimensional standard factors. Its map into the ambient join is inner anodyne for every left horn index. |
| Degree-zero boundary–horn join (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `zeroBoundaryHornJoin_isPushout`, `zeroBoundaryHornJoin_innerAnodyne` | `SSet` | The empty boundary of a vertex yields the actual joined span through its canonical right inclusion isomorphisms. Its shifted horn is the pushout, with inner-anodyne induced map for the left horn indices. |
| Overcategory restriction (HTT Prop. 1.2.9.2, CIS-1) | — | **Proved**: `leftJoinExtensionsRestrict`, `leftJoinExtensionsRestrict_projection`, `leftJoinExtensionsRestrict_homEquiv` | `SSet` | Restriction along a map of right-hand diagrams preserves the ambient projection. Under the join–slice adjunction it precomposes by the actual joined map for every free shape. |
| Relative overcategory comparison (HTT Prop. 2.1.2.1, CIS-1) | — | **Proved**: `leftJoinExtensionsRelativeComparison`, `leftJoinExtensionsRelativeComparison_fst`, `leftJoinExtensionsRelativeComparison_snd` | `SSet` | Restriction of the right-hand fixed diagram commutes with ambient postcomposition. Both projections of the actual pullback comparison are identified on arbitrary diagrams. |
| Relative overcategory lifting along left horns (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `hasLiftingProperty_leftJoinExtensionsRelativeComparison_of_isPushout`, `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_horn` | `SSet` | The joined pushout lift yields the relative overcategory lift. For a left horn in the fixed right-hand diagram over an inner fibration, the comparison lifts against all monomorphisms. |
| Joined monomorphism and left horn (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `hasLiftingProperty_of_leftJoinExtensionsRelativeComparison`, `innerAnodyneExtensions_of_isPushout_join_leftHorn` | `SSet` | Relative overcategory lifting for all fixed diagrams recovers the ambient lift on the joined pushout. A monomorphism in the left factor and a left horn in the right factor give an inner-anodyne comparison. |
| Inner-anodyne joined pushouts (HTT Lem. 2.1.2.3, CIS-1) | — | **Proved**: `innerAnodyneExtensions_of_isPushout_join_of_leftAnodyne`, `innerAnodyneExtensions_of_isPushout_of_rightAnodyne_join` | `SSet` | The actual comparison is inner anodyne for a left-anodyne map in the right factor and a monomorphism in the left factor, or a right-anodyne map in the left factor and a monomorphism in the right factor. |
| Left-anodyne joined pushouts (HTT Lem. 2.1.2.4, CIS-1) | — | **Proved**: `leftAnodyneExtensions_of_isPushout_join` | `SSet` | The actual joined pushout comparison is left anodyne when its left factor changes by an arbitrary left-anodyne map and its right factor by a monomorphism. |
| Anodyne joins of single horns (HTT Lem. 2.1.2.4, CIS-1) | — | **Proved**: `rightAnodyneExtensions_of_isPushout_join_horn`, `leftAnodyneExtensions_of_isPushout_horn_join` | `SSet` | A monomorphism joined with a horn on the right gives a right-anodyne pushout comparison. Simplicial opposite transports the actual pushout and gives the left-anodyne comparison for a horn in the left factor. |
| Relative overcategory left fibration (HTT Prop. 2.1.2.1, second assertion, CIS-1) | — | **Proved**: `leftFibrations_leftJoinExtensionsRelativeComparison` | `SSet` | For a monomorphic restriction of the fixed right-hand diagram and an ambient left fibration, the actual relative overcategory comparison is a left fibration. |
| Relative overcategory Kan lifting (HTT §2.1.2, CIS-1) | — | **Proved**: `fibration_leftJoinExtensionsRelativeComparison`, `leftAnodyneExtensions_of_isPushout_join_of_anodyne` | `SSet` | Over an ambient left fibration, a monomorphic restriction of the fixed diagram gives relative overcategory lifting against every horn. A Kan-anodyne left factor and monomorphic right factor therefore give a left-anodyne joined comparison. |
| Relative overcategory lifting over a trivial Kan fibration (HTT §2.1.2, CIS-1) | — | **Proved**: `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_rlp_monomorphisms` | `SSet` | For a monomorphic diagram restriction over an ambient map lifting against every simplicial monomorphism, the actual relative overcategory comparison lifts against every simplicial monomorphism. |
| Undercategory restriction (HTT Rem. 1.2.9.5, CIS-1) | — | **Proved**: `joinExtensionsRestrict`, `joinExtensionsRestrict_projection`, `joinExtensionsRestrict_homEquiv` | `SSet` | Restriction along any map of left-hand diagrams preserves the ambient projection. The join–slice adjunction identifies it with precomposition by the joined map for every free shape. |
| Relative undercategory comparison (HTT Prop. 2.1.2.1, CIS-1) | — | **Proved**: `joinExtensionsRelativeComparison`, `joinExtensionsRelativeComparison_fst`, `joinExtensionsRelativeComparison_snd` | `SSet` | Restriction of the fixed diagram commutes with ambient postcomposition. The actual comparison into the pullback has restriction and postcomposition as its projections. |
| Lifting against the relative undercategory comparison (HTT Prop. 2.1.2.1, CIS-1) | — | **Proved**: `hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout` | `SSet` | An inner-anodyne map from the actual joined pushout transfers the ambient inner-fibration lift to the relative undercategory comparison. Both pullback components and the original lifting equations agree. |
| Direct lifting transfer to relative undercategories (HTT §2.1.2, CIS-1) | — | **Proved**: `hasLiftingProperty_joinExtensionsRelativeComparison_of_isPushout_of_hasLiftingProperty` | `SSet` | A lift against the actual joined-pushout comparison gives a lift against the relative undercategory map. The inner-anodyne transfer follows by specialization. |
| Recovering ambient lifts from relative undercategories (HTT §2.1.2, CIS-1) | — | **Proved**: `hasLiftingProperty_of_joinExtensionsRelativeComparison` | `SSet` | Lifting against the relative undercategory map for every fixed diagram gives a lift from the actual joined pushout over the ambient map. Both equations follow from the adjunction and the pullback components. |
| Relative undercategory left fibration (HTT Prop. 2.1.2.1, first assertion, CIS-1) | — | **Proved**: `leftFibrations_joinExtensionsRelativeComparison` | `SSet` | The actual relative comparison is a left fibration for every monomorphic diagram restriction and ambient inner fibration. The proof applies in all dimensions and includes the first outer horn. |
| Relative undercategory trivial Kan fibration (HTT Prop. 2.1.2.5, right-anodyne case, CIS-1) | — | **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_rightAnodyne` | `SSet` | A right-anodyne diagram restriction over an ambient inner fibration gives right lifting against every simplicial monomorphism for the actual relative comparison. |
| Relative undercategory trivial lifting over a left fibration (CIS-1) | — | **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_anodyne` | `SSet` | A Kan-anodyne diagram restriction over a left fibration gives right lifting against every simplicial monomorphism for the actual relative comparison. This is a sufficient variant for the source discrepancy tracked in [#312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312). |
| Relative undercategory lifting over a trivial Kan fibration (HTT §2.1.2, CIS-1) | — | **Proved**: `rlp_monomorphisms_joinExtensionsRelativeComparison_of_rlp_monomorphisms` | `SSet` | If the diagram restriction is monic and the ambient map lifts against every simplicial monomorphism, the actual relative comparison lifts against every simplicial monomorphism. |
| Lifting against overcategory restriction (HTT §2.1.2, CIS-1) | — | **Proved**: `hasLiftingProperty_leftJoinExtensionsRestrict_of_isPushout` | `SSet` | For a quasicategory target, an inner-anodyne map from the actual joined pushout gives lifting against restriction of overcategories by the join–slice adjunction. |
| Overcategory restriction along left horns (HTT §2.1.2, CIS-1) | — | **Proved**: `rlp_monomorphisms_leftJoinExtensionsRestrict_horn` | `SSet` | For a diagram on a standard simplex in a quasicategory, the actual restriction to a left horn has the right lifting property against every simplicial monomorphism. |
| Arbitrary undercategory projection (HTT Cor. 2.1.2.2, CIS-1) | — | **Proved**: `leftFibrations_joinExtensionsProjection`, `quasicategory_joinExtensions` | Quasicategories | For any simplicial diagram in a quasicategory, the actual undercategory projects by a left fibration and its domain is a quasicategory. |
| Augmented ordinal join reversal (HTT §§1.2.1, 1.2.8, CIS-1) | — | **Proved**: `revEquivalence`, `revTensorNatIso`, `revTensorIso_inl`, `revTensorIso_inr` | `AugmentedSimplexCategory` | Simplex reversal extends to the empty ordinal and identifies the reversed sum naturally with the sum of the exchanged reversed factors, including both canonical block maps. |
| Augmented simplicial join reversal (HTT Def. 1.2.8.1, CIS-1) | — | **Proved**: `augmentedJoinReverseIso`, `augmentedJoinReverseIso_app_unit`, `augmentedJoinReverseIso_naturality` | Augmented simplicial sets | Opposite reversal identifies the actual augmented join with the join of the exchanged reversed presheaves. The comparison exchanges the inputs of the defining Kan extension unit and is natural in both presheaves. |
| Opposite of the ordinary simplicial join (HTT §§1.2.1, 1.2.8, CIS-1) | — | **Proved**: `simplicialJoinOpIso`, `simplicialJoinOpIso_inl`, `simplicialJoinOpIso_inr`, `simplicialJoinOpIso_naturality` | `SSet` | The opposite of the actual join is the join of the exchanged opposite factors, with the two canonical inclusions interchanged naturally. |
| Opposite duality for simplicial slices (HTT Prop. 1.2.9.2, CIS-1) | — | **Proved**: `leftJoinExtensionsOpIso`, `leftJoinExtensionsOpIso_projection` | `SSet` | The actual opposite of an overcategory is the undercategory of the opposite diagram. The simplicial comparison intertwines the two ambient projections. |
| Inner fibrations under opposite (HTT §§1.2.1, 2.0, CIS-1) | — | **Proved**: `innerFibrations_iff_op_innerFibrations`, `quasicategory_op` | `SSet` | Reversing simplices exchanges interior horn indices and preserves and reflects the inner fibration lifting property. The opposite of a quasicategory is a quasicategory. |
| Arbitrary overcategory projection (dual of HTT Cor. 2.1.2.2, CIS-1) | — | **Proved**: `rightFibrations_leftJoinExtensionsProjection`, `quasicategory_leftJoinExtensions` | Quasicategories | The actual overcategory of any diagram in a quasicategory projects by a right fibration. Its domain is a quasicategory, the first assertion of HTT Prop. 1.2.9.3. |
| Empty simplicial set as join unit (HTT §1.2.8, CIS-1) | — | **Proved**: `isIso_simplicialJoinInl_initial`, `isIso_simplicialJoinInr_initial` | `SSet` | The actual canonical map from a simplicial set into its join with the empty simplicial set is an isomorphism on either side. |
| Augmented join associativity (HTT §1.2.8) | — | `augmentedJoinAssociator` and `augmentedJoinAssociator_naturality` | Augmented simplicial sets | Day convolution of the ordered sum gives the isomorphism between both bracketings, natural in all three factors. |
| Join and terminal augmentation (HTT §1.2.8) | — | `augmentedJoinEmptyValueIso`, `terminalAugmentationJoinIso`, and `terminalAugmentationJoinIso_naturality` | Augmented simplicial sets | The join value at the empty ordinal is the product of the two augmented values. For terminal augmentations the comparison with the ordinary join is natural and has identity components in ordinary degrees. |
| Ordinary join associativity (HTT Def. 1.2.8.1, Lem. 5.3.1.21) | — | **Proved**: `simplicialJoinAssociator`, `simplicialJoinAssociator_naturality` | `SSet` | The actual joins of three ordinary simplicial sets admit canonical reassociation, natural in all three factors. |
| Monoidal structure of ordinary join ([HTT Def. 1.2.8.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=58)) | Rzk 81c provides endpoint data. The empty unit laws and coherent reassociation for a directed join in a sound model remain open. | **Proved** `simplicialJoin_pentagon`, `simplicialJoin_triangle` and `simplicialJoinMonoidalCategory` | Shared `SSet` | For arbitrary inputs in a common universe, the tensor acts by the existing Kan extension bifunctor. The inverse unitors are the two inclusions with the empty factor. Restricting both pentagon paths to the first factor and the join of the remaining three suffices by rigidity of join endomorphisms. The opt-in `SimplicialJoinMonoidal` scope selects the data and laws together. The cartesian instance remains the default. The Book pin is separate. |
| Connected colimits of fixed-factor joins (HTT §§1.2.8–9, CIS-1) | — | **Proved**: `simplicialJoinLeft_preservesConnectedColimits`, `simplicialJoinRight_preservesConnectedColimits` | `SSet` | Joining with a fixed simplicial set on either side preserves connected colimits whose diagram objects are small in the simplicial-set universe. This includes pushouts and coequalizers. |
| Small colimits in the category under the fixed factor (HTT Rem. 1.2.8.2, CIS-1) | — | **Proved**: `simplicialJoinUnderLeft_preservesColimitsOfShape`, `simplicialJoinUnderRight_preservesColimitsOfShape` | `SSet` / undercategory | Both join functors preserve all colimits whose diagram objects are small in the simplicial-set universe when valued in the category under the fixed factor. This includes empty and disconnected diagrams. |
| Simplicial undercategory and projection (HTT §1.2.9, CIS-1) | — | **Constructed**: `joinExtensions`, `joinExtensionsSimplexEquiv`, `joinExtensionsProjection` | `SSet` | For any $p:K\to X$, the $n$-simplices are maps $K\star\Delta^n\to X$ extending $p$. The projection restricts to $\Delta^n$. On the walking arrow the source extends to the target, and a reverse extension would violate monotonicity. |
| Simplicial overcategory and projection (HTT Prop. 1.2.9.2, CIS-1) | — | **Constructed**: `leftJoinExtensions`, `leftJoinExtensionsSimplexEquiv`, `leftJoinExtensionsProjection` | `SSet` | For any $p:K\to X$, the $n$-simplices are maps $\Delta^n\star K\to X$ extending $p$ on the right. The projection restricts to the free left simplex. |
| Ambient maps of slices (HTT §1.2.9, CIS-1) | — | **Constructed**: `joinExtensionsArrow`, `leftJoinExtensionsArrow` | `SSet` | For either join order, a map of diagrams under $K$ postcomposes each extension and gives a commuting square between the existing projections. |
| Slice universal properties (HTT Prop. 1.2.9.2, CIS-1) | — | **Proved**: `simplicialJoinUnderLeftAdjunction`, `simplicialJoinUnderRightAdjunction` | `SSet` / undercategory | For every test shape, a map into either slice corresponds naturally to a map from the matching join extending the fixed diagram. The existing slice projections are restrictions to the free right or left factor, respectively. The narrow adjunction and both slice restriction imports check at the foundation Lean 4.35.0 and HTT Book Lean 4.36.0 pins. |
| Vertex invariant for inner anodyne extensions (CIS-1) | — | **Proved**: `SSet.innerAnodyneExtensions.bijective_app_zero` | `SSet` | An inner anodyne map between arbitrary simplicial sets is bijective in degree zero. This supplies the vertex condition for the comparison with categorical equivalences in [CIS-1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9). |
| Restriction along inner anodyne extensions (CIS-1) | — | **Proved**: [`SSet.innerAnodyneExtensions.rlp_pullbackObjObjπ`](https://github.com/higher-category-formalization/lean-formalizations/blob/05af4438e44902ea4240755f8f353ca7c0224e67/LeanFormalizations/Quasicategories/InnerAnodyneRestriction.lean#L29), `rlp_pre` | `SSet` / quasicategory | For inner anodyne $A\to B$ and inner fibration $X\to Y$, the pullback-hom $X^B\to X^A\times_{Y^A}Y^B$ lifts against every monomorphism. At terminal base this gives restriction $Q^B\to Q^A$ for each quasicategory $Q$. |
| Isomorphism classes under a trivial fibration (CIS-1) | — | **Proved**: `SSet.bijective_hoIsoClasses_of_rlp_monomorphisms` | `SSet` | A simplicial map lifting against every monomorphism induces a bijection on isomorphism classes in homotopy categories. This applies to restriction along an inner anodyne map into a quasicategory. |
| Coherent section of a trivial fibration (CIS-1) | — | **Proved**: `SSet.exists_coherentSection_of_rlp_monomorphisms` | `SSet` | Any map lifting against all simplicial monomorphisms has a strict section. Its section composite and the identity are joined by a coherent homotopy over the base, with endpoint restrictions given by the walking coherent isomorphism. |
| Categorical-equivalence test (CIS-1) | — | **Proved**: `SSet.innerAnodyneExtensions.categoricalEquivalence` and the multiplication, two-out-of-three and retract-closure instances for `SSet.categoricalEquivalences` | `SSet` / quasicategory | The test asks for a bijection on homotopy-category isomorphism classes under precomposition into every same-universe quasicategory. The middle horn inclusion in degree two supplies a witness. |
| Coherent endpoint in the categorical-equivalence test (CIS-1) | — | **Proved**: `categoricalEquivalence_of_rlp_monomorphisms`, `coherentIso.categoricalEquivalence_sourceInclusion`, `coherentIso.not_innerAnodyne_sourceInclusion` | `SSet` | Trivial fibrations pass the test by using their coherent sections. Cancelling the terminal projection shows the endpoint inclusion passes. It fails the inner-anodyne vertex condition because a point cannot cover the two interval vertices. |
| Forward Joyal fibration comparison (CIS-1) | — | **Proved**: `categoricalFibrations_le_quasicategoryIsofibrations` | `SSet` | Right lifting against all monomorphisms passing the categorical-equivalence test implies right lifting against the inner horns and the coherent source. Both kinds of inclusions belong to the tested class. |
| Coherent-isomorphism lifting criterion (CIS-1) | — | **Constructed**: `SSet.quasicategoryIsofibrations`; **Proved**: `quasicategoryIsofibrations_iff`, `quasicategoryIsofibrations_terminal_from` | `SSet` / quasicategory | The tests are the inner horns and the source inclusion of the walking coherent isomorphism. The class is stable under composition, pullback and retracts, and contains the terminal projection of every quasicategory. |
| Coherent interval over a point (CIS-1) | — | **Proved**: `SSet.coherentIso.rlp_terminal_from` | `SSet` | The terminal projection of the walking coherent isomorphism lifts against every simplicial monomorphism. Lifts extend the vertex function and use the codiscrete nerve to determine all simplices. |
| Coherent interval cylinder (CIS-1) | — | **Proved**: `coherentIso.rlp_cylinder_fst`, `coherentIso.categoricalEquivalence_cylinder_endpoint`, `coherentIso.sourceContraction_equations` | `SSet` | The product projection lifts against all simplicial monos, and both endpoint sections pass the categorical-equivalence test. The interval contraction runs from the constant source to the identity and fixes the source throughout. |
| Nondegenerate simplices of the coherent interval (CIS-1) | — | **Proved**: `coherentIso.mem_nonDegenerate_iff_adjacent_ne`, `coherentIso.nonDegenerateEquivBool` | `SSet` | The two nondegenerate simplices in each degree are the alternating sequences of vertices. Taking the zeroth face of a positive-dimensional alternating simplex switches its starting vertex. |
| Vertices of simplicial function spaces (HTT §1.2.7, CIS-1) | — | **Constructed**: `functionSpaceVertexEquiv`; **Proved**: `functionSpaceVertexEquiv_pre`, `functionSpaceVertexEquiv_post` | `SSet` | For arbitrary simplicial sets, maps correspond to degree-zero simplices of the Cartesian internal hom. Both composition laws use its actual precomposition or postcomposition maps. |
| Functor simplicial sets (HTT Notation 1.2.7.2 and Proposition 1.2.7.3(1)) | — | **Constructed** `functorSimplicialSetSimplexEquiv`. **Proved** `functorSimplicialSetSimplexEquiv_naturality` and `functorSimplicialSet_quasicategory`. | Book `SSet` | In a common simplicial universe, the $n$-simplices of the Cartesian internal hom correspond to maps $K\times\Delta[n]\to C$ and respect every simplex operator. The source $K$ is arbitrary and a quasicategory target $C$ gives a quasicategory of functors. |
| Inverse criterion for categorical equivalences (CIS-1) | — | **Proved**: `SSet.categoricalEquivalences_iff_exists_inverse` | Quasicategories | A map between quasicategories passes the categorical-equivalence test exactly when it admits a simplicial inverse up to isomorphism in the homotopy categories of both function spaces. |
| Coherent homotopy inverses of quasicategories (CIS-1, RV 1.1.23 and 1.2.10) | — | **Proved** `coherentIsoEvaluation`, `functionSpaceIsoClass_eq_iff_exists_coherentHomotopy`, `HasCoherentHomotopyInverse`, `categoricalEquivalences_iff_hasCoherentHomotopyInverse`, `QCat.hasCoherentHomotopyInverse_iff_representable` | Quasicategories | A categorical equivalence admits a single inverse with coherent isomorphisms from the identity to gf and from fg to the identity, and conversely. The same condition is detected and preserved by all simplicial representables. |
| Equivalence on ordinary homotopy categories (CIS-1, RV 1.1.24, HTT §1.2.5) | — | **Proved** `homotopyCategoryFunctionSpaceComparison`, `homotopyCategoryEquivalenceOfCoherentInverse`, `isEquivalence_hoFunctor_map_of_categoricalEquivalences`, `kanComplex_iff_of_categoricalEquivalences` | Quasicategories | The two coherent homotopies give natural isomorphisms on homotopy categories. Thus the induced functor is an equivalence with inverse induced by the chosen inverse map. The source is Kan exactly when the target is Kan. |
| Kan target tests and the replacement unit (CIS-1, CIS-4, HTT §1.2.5) | — | **Proved** `categoricalEquivalences_iff_hasSimplicialHomotopyInverse_of_kan`, `isIso_toKanHomotopyCategory_map_iff_kanTests`, `categoricalEquivalences_iff_kanComplex_and_isIso`, `categoricalEquivalences_kanReplacementUnit_iff` | Simplicial sets and the Kan homotopy category | Restriction into every Kan complex detects inversion in the Kan homotopy category on arbitrary maps. A map from a quasicategory to a Kan complex is a categorical equivalence exactly when the source is Kan and the map is inverted. The anodyne replacement unit of a quasicategory is therefore a categorical equivalence exactly for Kan sources. |
| Postcomposition criterion for equivalences (CIS-1) | — | **Proved**: `SSet.categoricalEquivalences_iff_postcomposition` | Quasicategories | A map of quasicategories is a categorical equivalence exactly when postcomposition gives a bijection on homotopy-category isomorphism classes from every simplicial test shape. |
| Function-space restriction criterion (CIS-1) | — | **Proved**: `SSet.categoricalEquivalences_iff_pre` | `SSet` / quasicategory | A map of simplicial sets is a categorical equivalence exactly when restriction into each quasicategory is a categorical equivalence of function quasicategories. |
| Functorial quasicategory replacement (CIS-1) | — | **Constructed**: `quasicategoryReplacement`; **Proved**: `categoricalEquivalences_quasicategoryReplacement_map_iff` | `SSet` | The inner horn factorization of a terminal map gives a natural inner anodyne map into a quasicategory. Applying this construction to a simplicial map preserves and reflects categorical equivalence. |
| Products of categorical equivalences (HTT Cor. 2.2.5.4, CIS-1) | — | **Proved**: `categoricalEquivalences.whiskerLeft`, `whiskerRight`, `tensorHom` | `SSet` | Product with any fixed simplicial set on either side preserves categorical equivalences. The product of two categorical equivalences is a categorical equivalence. |
| Coherent-source pushout-product (CIS-1, RV-1) | — | **Proved**: `categoricalAnodyneExtensions_coherentSource_pushoutProduct` | `SSet` | The pushout-product of any simplicial monomorphism and the coherent source inclusion is a monomorphism and passes the categorical-equivalence test. |
| Postcomposition lifts adjunctions | `is-transposing-adj-postcomp` (`02-adjunctions.rzk.md`) | **Milestone 2** | Quasicategory / CSS | Rzk: `FunExt`, Segalness; Lean: mapping space adjunction on $B^A$ |
| Pointwise limits in functor categories | `pointwise-limit`, `is-final-evaluate-pointwise-limit-cone` (`03-pointwise-limits.rzk.md`) | **Milestone 3** | Quasicategory / CSS | Assumes right adjoint to diagonal functor; evaluation yields counit cone |
| Quillen's Theorem A (cofinality) | `is-weakly-contractible`, `is-initial-functor-point-is-initial`, `is-final-functor-point-is-final` (`05`), `cofinality-of-realised-inner-horn-to-unit` (`81a`), `is-initial-functor-realised-interval-start`, `is-final-functor-realised-interval-end` (`81b`) | Planned (HTT §4.1.3 / Kerodon §§7.2.1–7.2.3; Issue #2) | Quasicategory / CSS | Rzk: `FunExt` (and `ExtExt`/Segalness for `05`; `81a`/`81b` need only `FunExt` for realised inner horn & interval endpoint cofinality); quantification over discrete `(S : U)` |
| Pointwise Kan extensions, weighted counit & composition coherence | `pointwise-right-kan`, `pointwise-left-kan`, `is-iso-right-kan-composite-comparison`, `right-kan-triple-comparison-coherence`, `equiv-pointwise-left-kan-reflected-comma-pullback`, `equiv-weighted-restriction-counit-of-reflected-values` (`04`, `06`, `08`, `12`, `14`, `99q`–`99s`) | Planned (HTT §4.3) | Quasicategory / CSS | Comma limits/colimits; binary & triple comparison natural isomorphisms; pullback/weighted counit comparisons |
| Beck–Chevalley & fiberwise base change | `is-iso-right-beck-chevalley`, `is-iso-left-beck-chevalley`, `right-kan-base-change-cartesian-family`, `left-beck-chevalley-horizontal`, `left-beck-chevalley-vertical` (`09`–`11`, `16`) | Planned | Quasicategory / CSS | Cartesian/cocartesian families; horizontal & vertical pasting coherence |
| Fubini for Grothendieck constructions & total-type (co)limits | `grothendieck-fubini-limit-comparison`, `grothendieck-fubini-colimit-comparison`, `cocartesian-total-colimit` (`17`, `21`–`22`, `29`–`30`) | Planned | Quasicategory / CSS | Iterated (co)limits over cartesian/cocartesian families & base change |

## Dependencies & Downstream

- **Depends on**: [00. Foundations & Models](00-foundations-and-models.md)
- **Used by**: [02. Fibrations & Straightening](02-fibrations-and-straightening.md), [03. Presentability & HTT](03-presentability-and-htt.md), [04. Higher Algebra](04-higher-algebra.md)
- **Open-problem intersection**: Universe polymorphism in `is-weakly-contractible` → [Universe Hierarchy & Strict Stability](../open-problems/universe-hierarchy-and-strict-stability.md).
- **Optional external Lean prior art**: [External Lean 4 $(\infty,1)$-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (`yun2liu3/lean4-simplicial` Quillen Theorem A, `unaoya/SerrePositivity` limits, Mathlib4 internal hom $X^K$).
