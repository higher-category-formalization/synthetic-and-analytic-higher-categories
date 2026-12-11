---
type: blueprint-topic
title: 02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence
description: Covariant, contravariant, cartesian, and cocartesian fibrations; (∞,1)-Yoneda lemma; Straightening/Unstraightening (HTT Ch. 2–3); and synthetic Directed Univalence via amazing covariance and modalities.
track: fibrations
status: rzk-seeded
tags:
  - fibrations
  - yoneda
  - straightening-unstraightening
  - directed-univalence
  - amazing-covariance
updated: "2026-12-11"
rzk_refs:
  - external/rzk-shott/src/simplicial-hott/08-covariant.rzk.md::is-covariant
  - external/rzk-shott/src/simplicial-hott/09-yoneda.rzk.md::yoneda-lemma
  - external/rzk-shott/src/simplicial-hott/12-inner.rzk.md::is-inner-family
  - external/rzk-shott/src/simplicial-hott/13-cocartesian.rzk.md::is-cocartesian-family
  - external/rzk-shott/src/triangulated/01-tiny.rzk.md::rar
  - external/rzk-shott/src/triangulated/02-internal-universe.rzk.md::amazing-predicate
  - external/rzk-shott/src/triangulated/03-cub-covariant.rzk.md::is-covariant-ext
  - external/rzk-shott/src/triangulated/04-amazing-covariant.rzk.md::is-a-cov
  - external/rzk-shott/src/triangulated/04-amazing-covariant.rzk.md::is-a-cov-shape-ext
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::dirglue
  - external/rzk-shott/src/triangulated/05-diruniv.rzk.md::S-is-rezk-II
  - external/rzk-formalizations/src/categories/25-cartesian-and-cocartesian-composition.rzk.md::is-cartesian-composite
  - external/rzk-formalizations/src/categories/25-cartesian-and-cocartesian-composition.rzk.md::is-cocartesian-composite
  - external/rzk-formalizations/src/categories/35-quillen-b-base-change.rzk.md::dual-quillen-B-base-change-left-fibration
  - external/rzk-formalizations/src/categories/43-canonicity-of-quillen-b.rzk.md::quillen-B-comparison-agrees-with-arrow-based-comparison
  - external/rzk-formalizations/src/categories/47-converse-of-quillen-b-fiber-criterion.rzk.md::equiv-on-reflected-slice-from-fiber-comparisons
  - external/rzk-formalizations/src/categories/49-quillen-b-with-small-classifier.rzk.md::quillen-B-with-small-classifier
  - external/rzk-formalizations/src/categories/50-rezk-dependent-sums.rzk.md::is-rezk-total-type-from-segal
  - external/rzk-formalizations/src/categories/55-dependent-products-along-exponentiable-families.rzk.md::is-segal-exponentiable-family-composition
  - external/rzk-formalizations/src/categories/61-exponentiability-from-covariant-representables.rzk.md::iff-segal-exponentiable-cocartesian-families-and-covariant-representables
  - external/rzk-formalizations/src/categories/70-right-adjoint-to-endpoint-evaluation.rzk.md::last-fiber-evaluation-adjunction
  - external/rzk-formalizations/src/categories/70-right-adjoint-to-endpoint-evaluation.rzk.md::is-fully-faithful-extension-from-last-fiber
  - external/rzk-formalizations/src/categories/77-exponentiability-from-cartesian-and-cocartesian-lifts.rzk.md::localization-total-type-at-lifted-marks-of-family-with-both-lifts
  - external/rzk-formalizations/src/categories/80-segal-telescope-criterion.rzk.md::is-segal-relative-inner-horn-telescope-from-stage-factorization
  - external/rzk-formalizations/src/categories/99o-yoneda-squares-of-cocartesian-arrows.rzk.md::is-equiv-gap-on-family-maps-of-cocartesian-yoneda-restrictions
lean_refs:
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftRightFibrations.lean::leftFibrations
  - external/higher-topos-theory/HigherToposTheory/Chapter2/NerveLeftFibrations.lean::cofiberedInGroupoids_iff_isLeftFibration_nerveMap
  - external/higher-topos-theory/HigherToposTheory/Chapter1/HomotopyGroupoids.lean::exists_edge_lift_of_leftTwoHorn
  - external/higher-topos-theory/HigherToposTheory/Chapter2/NerveSourceLifts.lean::exists_edge_lift_of_sourceHorn
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftFibrationEquivalences.lean::isIso_homMk_of_isLeftFibration
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftFibrationEquivalences.lean::exists_equivalence_lift_at_target_of_isLeftFibration
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftAnodynePrism.lean::isLeftFibration_iff_initialPrism
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftAnodynePrism.lean::isLeftFibration_iff_initialEndpoint_pushoutProduct
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftAnodyneProducts.lean::isLeftAnodyne_pushoutProduct
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftAnodyneProducts.lean::isLeftFibration_pullbackHom
  - external/higher-topos-theory/HigherToposTheory/Chapter2/LeftAnodyneProducts.lean::trivialKanFibrations_pullbackHom
  - external/higher-topos-theory/HigherToposTheory/Chapter2/HomotopyExtensionLifting.lean::isLeftFibration_iff_initialEndpointComparison
  - external/higher-topos-theory/HigherToposTheory/Chapter2/SimplicialJoinPushouts.lean::simplicialJoin_range_inf
  - external/higher-topos-theory/HigherToposTheory/Chapter2/SimplicialJoinPushouts.lean::simplicialJoin_isPushout
  - external/higher-topos-theory/HigherToposTheory/Chapter2/SimplicialJoinPushouts.lean::mono_of_isPushout_join
  - external/higher-topos-theory/HigherToposTheory/Chapter2/StandardHornBoundaryJoin.lean::standardHornBoundaryJoin_range_sup
  - external/higher-topos-theory/HigherToposTheory/Chapter2/StandardHornBoundaryJoin.lean::standardHornBoundaryJoin_innerAnodyne
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RightHornJoinMonomorphism.lean::innerAnodyneExtensions_of_isPushout_rightHorn_join
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeUndercategories.lean::simplicialUndercategoryRelativeComparison
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeUndercategories.lean::simplicialUndercategoryHomEquiv_change
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeUndercategoryLifting.lean::hasLiftingProperty_join_iff_relativeUndercategory
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategories.lean::simplicialOvercategoryRelativeComparison
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategories.lean::simplicialOvercategoryRelativeComparison_fst
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategories.lean::simplicialOvercategoryRelativeComparison_snd
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategories.lean::simplicialOvercategoryRelativeComparison_homEquiv
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategoryRightFibration.lean::hasLiftingProperty_relativeOvercategory_of_join
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategoryRightFibration.lean::isRightFibration_simplicialOvercategoryRelativeComparison
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategoryRightFibration.lean::isRightFibration_simplicialOvercategoryRestrict
  - external/higher-topos-theory/HigherToposTheory/Chapter2/RelativeOvercategoryRightFibration.lean::isRightFibration_simplicialOvercategoryFiberRestrict
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryFiberPushouts.lean::isPullback_simplicialOvercategoryRestrict_of_isPushout
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OvercategoryFiberPushouts.lean::isPullback_simplicialOvercategoryFiberRestrict_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FibrationDuality.lean::leftFibrations_iff_op_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FibrationDuality.lean::leftAnodyneExtensions_iff_op_rightAnodyneExtensions
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OneSidedFibrationDuality.lean::isLeftFibration_iff_op_isRightFibration
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OneSidedFibrationDuality.lean::isLeftAnodyne_iff_op_isRightAnodyne
  - external/higher-topos-theory/HigherToposTheory/Chapter2/SimplicialFactorizations.lean::trivialKanFibrations_llp_eq_monomorphisms
  - external/higher-topos-theory/HigherToposTheory/Chapter2/SimplicialFactorizations.lean::hasSimplicialFunctorialFactorizations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftRightFibrations.lean::rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftRightFibrations.lean::leftAnodyneExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftRightFibrations.lean::rightAnodyneExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanAndOneSidedFibrations.lean::kanFibrations_eq_left_inf_right
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OrdinaryAnodyneProducts.lean::fibration_iff_isLeftFibration_and_isRightFibration
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OrdinaryAnodyneProducts.lean::anodyneExtensions_eq_saturation_oneSidedAnodyne
  - external/higher-topos-theory/HigherToposTheory/Chapter2/OrdinaryAnodyneProducts.lean::anodyneExtensions_pushoutProduct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OneSidedFibrationsKanBase.lean::fibration_of_leftFibrations_of_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OneSidedFibrationsKanBase.lean::fibration_of_rightFibrations_of_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFibrations.lean::rightFibrations_rightMappingSpaceMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFibrations.lean::fibration_rightMappingSpaceMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePullbacks.lean::rightMappingSpaceMapTo
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePullbacks.lean::isPullback_rightMappingSpaceMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceStdSimplex.lean::subsingleton_rightMappingSpace_stdSimplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceStdSimplex.lean::nonempty_rightMappingSpace_stdSimplex_vertices_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceStdSimplex.lean::isTerminal_rightMappingSpace_stdSimplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceEdgeBaseChange.lean::rightMappingSpaceEdgePoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceEdgeBaseChange.lean::rightMappingSpaceEdgePoint_edge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceEdgeBaseChange.lean::isPullback_rightMappingSpaceMap_of_edge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OneSidedFibrationKanFibers.lean::kanComplex_pullback_of_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OneSidedFibrationKanFibers.lean::kanComplex_pullback_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneCartesianProduct.lean::leftAnodyneExtensions_cartesianPushoutProduct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneCartesianProduct.lean::leftFibrations_internalHomComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneCartesianProduct.lean::rlp_monomorphisms_internalHomComparison_of_leftAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCartesianProduct.lean::rightAnodyneExtensions_cartesianPushoutProduct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCartesianProduct.lean::rightFibrations_internalHomComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCartesianProduct.lean::rlp_monomorphisms_internalHomComparison_of_rightAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardSimplexCylinderCollapse.lean::standardSimplexCylinderCollapse
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardSimplexCylinderCollapse.lean::standardSimplexCylinderCollapse_endpoints
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardSimplexCylinderCollapse.lean::standardSimplexCylinderCollapse_initialEdge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCylinderEndpoint.lean::rightAnodyneExtensions_terminalCylinderEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCylinderEndpoint.lean::exists_cylinderLift_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightAnodyneCylinderEndpoint.lean::exists_boundaryCylinderLift_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialPrismFiberLift.lean::standardCylinderInitialPrism
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialPrismFiberLift.lean::exists_initialPrismLift_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialPrismFiberLift.lean::hasLiftingProperty_boundaryZero_of_nonempty_fibers
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialVertexFiberCriterion.lean::hasLift_positiveBoundary_of_trivial_initialFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialVertexFiberCriterion.lean::rlp_monomorphisms_of_rightFibrations_of_trivial_vertexFibers
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialVertexFiberCriterion.lean::rlp_monomorphisms_of_leftFibrations_of_trivial_vertexFibers
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpaceRestriction.lean::sectionSpaceHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpaceRestriction.lean::sectionSpaceRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpaceRestriction.lean::isPullback_sectionSpaceRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::pointSectionSpaceIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::rlp_monomorphisms_edgeSectionEvaluation_source
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::fibration_edgeSectionEvaluation_target
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TrivialFibrationIsoClasses.lean::exists_coherentHomotopy_over_of_rlp_monomorphisms
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransport.lean::edgeSectionEvaluation_fst_eq_family
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransport.lean::exists_section_edgeSectionEvaluation_source
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransport.lean::exists_edgeTransport_coherentHomotopy_of_sections
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::rlp_monomorphisms_edgeSectionEvaluation_target_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::fibration_edgeSectionEvaluation_source_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeSectionEvaluation.lean::exists_edgeTransport_coherentInverse_of_fibration
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightHornTerminalPrism.lean::rightHornPrismClamp_lower
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightHornTerminalPrism.lean::rightHorn_retract_terminalPrism
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightHornTerminalPrism.lean::rightFibrations_iff_terminalEndpointComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedEdgeKanCriterion.lean::rlp_monomorphisms_internalHomComparison_iff_sectionSpaceRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedEdgeKanCriterion.lean::rlp_monomorphisms_terminalEndpointComparison_iff_edgeSectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedEdgeKanCriterion.lean::fibration_iff_rlp_monomorphisms_edgeSectionEvaluation_target
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyInverse.lean::exists_edge_in_fiber_of_parallel_image_edges
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyInverse.lean::exists_fiberwiseHomotopy_of_section_of_fibration
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyInverse.lean::rlp_monomorphisms_of_fibration_of_homotopyInverse
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportKanCriterion.lean::rlp_monomorphisms_edgeSectionEvaluation_target_of_transport_inverse
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportKanCriterion.lean::hasSimplicialHomotopyInverse_edgeTransport_of_fibration
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportKanCriterion.lean::fibration_iff_edgeTransport_homotopyInverse
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyCategory.lean::classOf_eq_iff_homotopy
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyCategory.lean::isIso_classOf_iff_hasSimplicialHomotopyInverse
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KanHomotopyCategory.lean::fibration_iff_isIso_edgeTransportClass
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleSectionFamilies.lean::sectionSpaceHomEquiv_comp_parameter
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleSectionFamilies.lean::sectionSpaceHomEquiv_comp_restriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleSectionFamilies.lean::exists_triangleFamily_of_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleEndpointEvaluation.lean::edgeSectionEvaluationToTotal_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleEndpointEvaluation.lean::exists_diagonalEdgeSection_of_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportComposition.lean::transportOnEdge_eq_of_sourceSection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportComposition.lean::transportOnEdge_id
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportComposition.lean::transportOnEdge_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportFunctor.lean::leftFibrationTransportFunctor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportFunctor.lean::leftFibrationTransportFunctor_obj_mk
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportFunctor.lean::leftFibrationTransportFunctor_map_homMk
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpacePostcomposition.lean::vertexFiberMap_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpacePostcomposition.lean::sectionSpaceHomEquiv_comp_postcompose
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SectionSpacePostcomposition.lean::sectionSpacePostcompose_edgeSectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportNaturality.lean::sectionSpacePostcompose_edgeSourceEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportNaturality.lean::sectionSpacePostcompose_edgeTargetEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EdgeTransportNaturality.lean::transportOnEdge_natural
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportNaturalTransformation.lean::leftFibrationTransportNatTrans
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportNaturalTransformation.lean::leftFibrationTransportNatTrans_app_mk
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationTransportNaturalTransformation.lean::leftFibrationTransportNatTrans_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationSliceTransport.lean::leftFibrationsOverTransport
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationSliceTransport.lean::leftFibrationsOverTransport_obj
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftFibrationSliceTransport.lean::leftFibrationsOverTransport_map_app_mk
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianFibrations.lean::cocartesianFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianFibrations.lean::isCocartesianEdge_of_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianFibrations.lean::cocartesianFibrations_of_leftFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornFilling.lean::hasLiftingProperty_firstOuterHorn_of_relativeComparisons
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornFilling.lean::hasLiftingProperty_leftOneHorn_iff_initialEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianFibrations.lean::leftFibrations_iff_cocartesianFibrations_and_all_edges
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornFilling.lean::rlp_monomorphisms_relativeEndpointComparison_iff_hasLift_firstOuterHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianFibrations.lean::isCocartesianEdge_iff_hasLift_firstOuterHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianInverseEdges.lean::isCocartesianEdge_of_invStruct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianInverseEdges.lean::isCocartesianEdge_const
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianInverseEdges.lean::cocartesianFibrations_of_isTerminal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianBaseChange.lean::isCocartesianEdge_of_isPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianBaseChange.lean::cocartesianFibrations_of_isPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianComposition.lean::isCocartesianEdge_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianComposition.lean::cocartesianFibrations_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianComposition.lean::cocartesianFibrations_of_isIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RelativeSliceOpposite.lean::joinExtensionsOpIso_postcomp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RelativeSliceOpposite.lean::joinExtensionsRelativeComparisonOpIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RelativeSliceOpposite.lean::rlp_monomorphisms_relativeComparison_op_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdges.lean::leftJoinExtensionsRelativeComparisonIsoOfReindex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdges.lean::op_initialEndpoint_hom_eq_terminalEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdges.lean::isCocartesianEdge_iff_isCartesianEdge_op
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrations.lean::cartesianFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrations.lean::isCartesianEdge_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrations.lean::cartesianFibrations_of_rightFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrationOpposite.lean::opEdgeMap_endpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrationOpposite.lean::cocartesianFibrations_iff_op_cartesianFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdgeAmbientChange.lean::leftJoinExtensionsRelativeComparisonIsoOfAmbient
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdgeAmbientChange.lean::opEdgeMap_opEdgeMap_hom
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianEdgeAmbientChange.lean::isCartesianEdge_iff_isCocartesianEdge_op
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LastOuterHornFilling.lean::firstOuterHornInitialEdge_opHornIso_inv_left
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LastOuterHornFilling.lean::op_firstOuterHorn_iff_hasLift_lastOuterHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianLastOuterHorn.lean::isCartesianEdge_iff_hasLift_lastOuterHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianInverseEdges.lean::invStruct_iff_isCartesianEdge_and_invStruct_map
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianInverseEdges.lean::isCartesianEdge_iff_invStruct_of_isTerminal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianTriangleCounterexample.lean::exists_innerFibration_cartesian_triangle_cancellation_counterexample
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleOvercategoryVertices.lean::surjective_vertices_triangle_overcategory_restrict_long
  - external/lean-formalizations/LeanFormalizations/Quasicategories/TriangleOvercategoryVertices.lean::surjective_vertices_triangle_overcategory_restrict_first
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightFibrationBaseChangeReflection.lean::rlp_monomorphisms_of_rightFibrations_of_surjective_vertex_base_change
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightFibrationCartesianCriterion.lean::rightFibrations_iff_cartesianFibrations_and_all_edges
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrationAmbientChange.lean::cartesianFibrations_iff_ambient_iso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFibrationAmbientChange.lean::cartesianFibrations_iff_op_cocartesianFibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianBaseChange.lean::isCartesianEdge_of_isPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianBaseChange.lean::cartesianFibrations_of_isPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianComposition.lean::isCartesianEdge_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianComposition.lean::cartesianFibrations_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianComposition.lean::cartesianFibrations_of_isIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceZeroContraction.lean::IsFinal.exists_pointedContraction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalVertexRightAnodyne.lean::rightAnodyneExtensions_of_pointedContraction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalVertexRightAnodyne.lean::IsFinal.rightAnodyneExtensions_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointOvercategoryYoneda.lean::pointOvercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointOvercategoryYoneda.lean::pointOvercategorySectionEvaluation_fst_eq_family
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointOvercategoryYoneda.lean::rlp_monomorphisms_pointOvercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialVertexLeftAnodyne.lean::IsInitial.leftAnodyneExtensions_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryInitial.lean::oppositePointUndercategoryIso_app_identity
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryInitial.lean::isInitial_pointUndercategoryIdentity
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryYoneda.lean::pointUndercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryYoneda.lean::pointUndercategorySectionEvaluation_fst_eq_family
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointUndercategoryYoneda.lean::rlp_monomorphisms_pointUndercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointYonedaNaturality.lean::sectionSpacePostcompose_pointOvercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointYonedaNaturality.lean::sectionSpacePostcompose_pointUndercategorySectionEvaluation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableYonedaMapping.lean::isIso_representableRightMapEvaluation_classOf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableYonedaMapping.lean::isIso_representableLeftMapEvaluation_classOf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeFiber.lean::rightFibrations_leftJoinExtensionsRelativeProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeFiber.lean::isPullback_leftJoinExtensionsRelativeFiberProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeFiber.lean::kanComplex_leftJoinExtensionsRelativeFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategory.lean::iteratedOvercategoryIso_hom_postcomp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategoryRelative.lean::iteratedRelativeProjectionIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategoryRelative.lean::isCartesianEdge_iff_rlp_iteratedRelativeProjection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeAnodyne.lean::rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_leftAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeAnodyne.lean::rlp_monomorphisms_iff_of_split_baseChange
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryRelativeAnodyne.lean::rlp_monomorphisms_leftJoinExtensionsRelativeProjection_iff_of_retract
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFixedBaseTriangle.lean::cartesianFibrations_factors_edge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianFixedBaseTriangle.lean::exists_edgeInOvercategory_of_fixedBaseTriangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianCoherentSlicePath.lean::rlp_monomorphisms_relativeProjection_coherentEndpoints_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianCoherentSlicePath.lean::isCartesianEdge_iff_coherentPath_in_strictSliceFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianKanFiberCriterion.lean::rightFibrations_of_cartesianFibrations_of_kanFibers
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CartesianKanFiberCriterion.lean::rightFibrations_iff_cartesianFibrations_and_kanFibers
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CocartesianKanFiberCriterion.lean::leftFibrations_iff_cocartesianFibrations_and_kanFibers
  - external/rzk-lean-core/RzkCore/Syntax.lean::Modality
---

# 02. Fibrations, Yoneda, Straightening/Unstraightening & Directed Univalence

## Mathematical Scope

This is the central engine of both Lurie's *Higher Topos Theory* (Ch. 2–3) and synthetic $(\infty,1)$-category theory (RS17, GWB):
1. **Left/Right (Covariant/Contravariant) Fibrations** and closure properties (pullback, $\Sigma$, $\Pi$, shape extensions).
2. **Inner, Cartesian, and Cocartesian Fibrations** (Grothendieck fibrations of $\infty$-categories, base change, fiberwise equivalence criteria).
3. **$(\infty,1)$-Yoneda Lemma** and representable presheaves.
4. **Straightening / Unstraightening**:
   - Analytic (HTT Ch. 2–3): $\mathrm{LFib}(B) \simeq \mathrm{Fun}(B, \mathcal{S})$ and $\mathrm{CoCart}(B) \simeq \mathrm{Fun}(B, \mathrm{Cat}_\infty)$.
   - Synthetic (GWB): **Directed Univalence** (`S-is-rezk-II` for the internal universe of spaces `S`, via tiny interval `𝕀`, `♭`/`ᵒᵖ` modalities, `rar`, and amazing covariance `is-a-cov`).

## Bilingual Correspondence

| Concept | Synthetic (Rzk Seed in `rzk-shott`) | Analytic (Lean 4 Target) | Model | Hypotheses / Notes |
|---|---|---|---|---|
| Covariant / left fibrations & closures | `is-covariant` (`08-covariant.rzk.md`), `is-covariant-ext` (`03-cub-covariant.rzk.md`) | `leftFibrations`, `rightFibrations`, and both anodyne classes (HTT Def. 2.0.0.3) | Quasicategory / CSS | Lean: arbitrary simplicial-set maps, with composition and base change for left/right fibrations. Rzk: `fix/covariant-closures` proves orthogonality and closure results. |
| Nerves of functors cofibered in groupoids (HTT Proposition 2.1.1.3) | — | `cofiberedInGroupoids_iff_isLeftFibration_nerveMap` | Ordinary categories and simplicial sets | The nerve map of an arbitrary ordinary functor is a left fibration exactly when there are lifts of base arrows from prescribed sources and the hom-set comparison is bijective. |
| Reflection of equivalences (HTT Proposition 2.1.1.5) | — | `isIso_homMk_of_isLeftFibration` | Quasicategories | An edge whose image under a left fibration is invertible in the target homotopy category is invertible in the source homotopy category. |
| Lifting equivalences to a prescribed target (HTT Proposition 2.1.1.6) | — | `exists_equivalence_lift_at_target_of_isLeftFibration` | Quasicategories | Under a left fibration, a base equivalence ending at the image of a chosen vertex lifts to an equivalence ending at that vertex, with equality to the base edge after source transport. |
| Initial-endpoint prisms (HTT Proposition 2.1.2.6) | — | `isLeftFibration_iff_initialPrism`, `isLeftFibration_iff_initialEndpoint_pushoutProduct` | Simplicial sets | Left horn inclusions, initial-endpoint prisms, and pushout-products of all monomorphisms with the initial endpoint have the same right lifting tests for arbitrary maps. |
| Book comparison from the joined pushout (HTT Lemma 2.1.2.3) | — | **Proved**: `simplicialJoin_range_inf`, `simplicialJoin_isPushout`, `mono_of_isPushout_join` | Book `SSet` | The joined ranges intersect in the image of the join of both maps. For monomorphisms their union realizes the pushout and the comparison into the ambient join is monic. |
| Book join of a right horn and a standard boundary (HTT Lemma 2.1.2.3) | — | **Proved**: `standardHornBoundaryJoin_range_sup`, `standardHornBoundaryJoin_innerAnodyne` | Book `SSet` | A right horn and any standard boundary give the joined horn with the same omitted index. The comparison is inner anodyne, including for the boundary of a vertex. |
| Book join of a right horn and any monomorphism (HTT Lemma 2.1.2.3) | — | **Proved**: `innerAnodyneExtensions_of_isPushout_rightHorn_join` | Book `SSet` | Every generating right horn and every second-factor monomorphism give an inner-anodyne joined pushout comparison. General right-anodyne first factors and the left-anodyne branch are planned. |
| Book right lifting for relative overcategories (dual of the first assertion of HTT Proposition 2.1.2.1) | — | **Proved**: `isRightFibration_simplicialOvercategoryRelativeComparison`, `isRightFibration_simplicialOvercategoryRestrict`, `isRightFibration_simplicialOvercategoryFiberRestrict` | Book `SSet` | For any diagram monomorphism over an inner fibration, the actual relative overcategory comparison is a right fibration. Restricting overcategories in a quasicategory and their strict fibers over a fixed vertex also gives right fibrations. |
| Book fixed-vertex fibers over diagram pushouts (dual of the successor-step calculation in HTT Lemma 2.4.5.1) | — | **Proved**: `isPullback_simplicialOvercategoryRestrict_of_isPushout`, `isPullback_simplicialOvercategoryFiberRestrict_of_isPushout` | Book `SSet` | On every simplicial probe the actual join extensions glue over a pushout of diagram shapes. The same pullback holds after fixing the vertex and uses the specified restrictions. The Kan and homotopy-equivalence claims are planned. |
| Homotopy extension lifting (HTT Corollary 2.1.2.10) | — | `isLeftFibration_iff_initialEndpointComparison` | Simplicial sets | A map is a left fibration exactly when its initial-endpoint pullback-hom comparison has the right lifting property against every boundary inclusion. |
| Left–right duality (HTT Remark 2.0.0.7) | — | Lean library: `leftFibrations_iff_op_rightFibrations`, `leftAnodyneExtensions_iff_op_rightAnodyneExtensions`. Book: `isLeftFibration_iff_op_isRightFibration`, `isLeftAnodyne_iff_op_isRightAnodyne` | `SSet` | Simplicial opposition reverses the horn index and exchanges the corresponding fibration and anodyne classes for arbitrary maps. |
| Trivial Kan fibrations (HTT Example 2.0.0.2) | — | `trivialKanFibrations_llp_eq_monomorphisms` | `SSet` | All boundary inclusions test trivial Kan fibrations, and their left orthogonal is exactly the monomorphisms. |
| Simplicial factorizations (HTT Remark 2.0.0.6) | — | `hasSimplicialFunctorialFactorizations` (Book), `hasFunctorialFactorization_leftAnodyne_leftFibration` and `hasFunctorialFactorization_rightAnodyne_rightFibration` (Lean library) | `SSet` | The Book gives all five functorial factorizations of arbitrary simplicial maps using the small-object argument. |
| Kan and one-sided fibrations (HTT Example 2.0.0.1 and Definition 2.0.0.3) | — | `kanFibrations_eq_left_inf_right` (Lean library), `fibration_iff_isLeftFibration_and_isRightFibration` (Book) | `SSet` | The Kan class is the intersection of the left and right classes. Both one-sided anodyne classes lie in the ordinary anodyne class. |
| Ordinary anodyne generation and products (HTT Remark 2.1.2.8) | — | `anodyneExtensions_eq_saturation_oneSidedAnodyne`, `anodyneExtensions_pushoutProduct` | `SSet` | The union of the two one-sided anodyne classes generates the ordinary anodyne class by weak saturation. Its actual Cartesian pushout-products with monomorphisms are ordinary anodyne. |
| One-sided fibrations over Kan bases (HTT Lem. 2.1.3.3, CIS-2) | — | **Proved**: `fibration_of_leftFibrations_of_kanComplex`, `fibration_of_rightFibrations_of_kanComplex` | `SSet` | Either one-sided lifting property gives Kan lifting over a Kan target. The proof fills the missing outer horns, including dimension one. |
| Induced right mapping-space fibrations (HTT Lem. 2.4.4.1) | — | **Proved**: `rightFibrations_rightMappingSpaceMap`, `fibration_rightMappingSpaceMap` | `SSet` | An ambient inner fibration induces a right fibration on the actual right mapping simplicial sets. For a quasicategory base, it is a Kan fibration. The enlarged inner lift preserves both fixed endpoints and the prescribed simplex in the base. |
| Pullbacks of right mapping simplicial sets (HTT §2.4.4) | — | **Proved**: `rightMappingSpaceMapTo`, `isPullback_rightMappingSpaceMap` | `SSet` | At the images of two specified vertices, an ambient simplicial pullback gives a pullback on actual right mapping simplicial sets. The ambient square identifies the base endpoints, and the two strict projections are induced by the ambient projections. |
| Right mapping simplicial sets of standard simplices (HTT §1.2.2 and Proposition 2.4.4.2 proof) | — | **Proved**: `subsingleton_rightMappingSpace_stdSimplex`, `nonempty_rightMappingSpace_stdSimplex_vertices_iff`, `isTerminal_rightMappingSpace_stdSimplex` | `SSet` | The fixed prefix and last point determine every joined ordinal map. A vertex exists exactly when the endpoints are ordered. In that case the actual right mapping simplicial set is terminal, including for the endpoints of the walking arrow. |
| Restriction of a right mapping-space fiber to an edge (HTT Proposition 2.4.4.2 proof) | — | **Proved**: `rightMappingSpaceEdgePoint_edge`, `isPullback_rightMappingSpaceMap_of_edge` | `SSet` | Take the actual pullback along a specified edge and choose vertices above its endpoints. Their right mapping space gives the strict fiber over that same edge, with the original induced projection and the unique map to the point. The vertex equivalence recovers the specified edge. |
| Kan fibers of one-sided fibrations (HTT §2.1.3, CIS-2) | — | **Proved**: `kanComplex_pullback_of_leftFibrations`, `kanComplex_pullback_of_rightFibrations` | `SSet` | Pulling back a left or right fibration along any map from a Kan complex gives a Kan total space. A point as the test complex gives the actual Kan fiber over a vertex. |
| Cartesian pushout-products of left-anodyne maps (HTT Cor. 2.1.2.7, CIS-2) | — | `leftAnodyneExtensions_cartesianPushoutProduct` (Lean library), `isLeftAnodyne_pushoutProduct` (Book) | `SSet` | The actual Cartesian pushout-product of a monomorphism and a left-anodyne map is left anodyne. The regular pairing includes index-zero horns. |
| Function-space comparisons of left fibrations (HTT Cor. 2.1.2.9, CIS-2) | — | `leftFibrations_internalHomComparison` and `rlp_monomorphisms_internalHomComparison_of_leftAnodyne` (Lean library), `isLeftFibration_pullbackHom` and `trivialKanFibrations_pullbackHom` (Book) | `SSet` | For a monomorphic restriction the actual cotensor comparison is a left fibration. For a left-anodyne restriction it is a trivial Kan fibration and lifts against every simplicial monomorphism. |
| Cartesian pushout-products of right-anodyne maps (dual of HTT Cor. 2.1.2.7, CIS-2) | — | **Proved**: `rightAnodyneExtensions_cartesianPushoutProduct` | `SSet` | Reversing the actual Cartesian pushout and its two arms gives right anodyneness for a monomorphism paired with a right-anodyne map. |
| Function-space comparisons of right fibrations (dual of HTT Cor. 2.1.2.9, CIS-2) | — | **Proved**: `rightFibrations_internalHomComparison`, `rlp_monomorphisms_internalHomComparison_of_rightAnodyne` | `SSet` | For a monomorphic restriction the actual cotensor comparison is a right fibration. For a right-anodyne restriction it lifts against every simplicial monomorphism. |
| Standard-simplex cylinder collapse (HTT Lem. 2.1.3.4 proof, CIS-2) | — | **Constructed**: `standardSimplexCylinderCollapse`. **Proved**: `standardSimplexCylinderCollapse_endpoints`, `standardSimplexCylinderCollapse_initialEdge` | `SSet` | The actual cylinder map is constant at the initial vertex on its lower endpoint and the identity on its upper endpoint. It sends the vertical edge over the initial vertex to the constant edge. |
| Boundary-cylinder lifting over right fibrations (HTT Lem. 2.1.3.4 proof, CIS-2) | — | **Proved**: `rightAnodyneExtensions_terminalCylinderEndpoint`, `exists_cylinderLift_of_rightFibrations`, `exists_boundaryCylinderLift_of_rightFibrations` | `SSet` | A prescribed upper lift extends over the actual collapsing boundary cylinder. The lower endpoint factors through the pullback over the initial vertex with both coordinates determined. |
| Initial prism from a trivial vertex fiber (HTT Lem. 2.1.3.4 proof, CIS-2) | — | **Constructed**: `standardCylinderInitialPrism`. **Proved**: `exists_initialPrismLift_of_rightFibrations`, `hasLiftingProperty_boundaryZero_of_nonempty_fibers` | `SSet` | A filler in the initial vertex fiber glues to the lifted boundary cylinder along its actual lower boundary. The lift covers the prescribed collapse on both arms. Nonempty vertex fibers handle the empty boundary of a vertex. |
| Trivial vertex-fiber criterion for one-sided fibrations (HTT Lem. 2.1.3.4, CIS-2) | — | **Proved**: `hasLift_positiveBoundary_of_trivial_initialFiber`, `rlp_monomorphisms_of_rightFibrations_of_trivial_vertexFibers`, `rlp_monomorphisms_of_leftFibrations_of_trivial_vertexFibers` | `SSet` | A positive-dimensional boundary lifts over a right fibration when the initial vertex fiber is trivial Kan. A left or right fibration with trivial Kan vertex fibers lifts against all simplicial monomorphisms. |
| Relative section spaces and shape restriction (HTT Prop. 2.1.3.1 proof, CIS-2) | — | **Constructed**: `sectionSpaceHomEquiv`, `sectionSpaceRestriction`. **Proved**: `isPullback_sectionSpaceRestriction` | `SSet` | Maps into the strict fiber at a base diagram classify families of lifts. Shape restriction is a pullback of the actual cotensor comparison with both projections specified. |
| Endpoint evaluation over a fixed edge (HTT Prop. 2.1.3.1 proof, CIS-2) | — | **Constructed**: `pointSectionSpaceIso`. **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_source`, `fibration_edgeSectionEvaluation_target` | `SSet` | Evaluations take values in the actual vertex pullback fibers. For a left fibration, source evaluation is trivial Kan and target evaluation is Kan. |
| Coherent homotopies between parallel lifts (CIS-2 edge transport) | — | **Proved**: `SSet.exists_coherentHomotopy_over_of_rlp_monomorphisms` | `SSet` | Two lifts of a common base map through a trivial Kan fibration are coherently homotopic over the base. The existing coherent-section theorem specializes this result. |
| Transport along an edge and independence of choices (HTT Prop. 2.1.3.1 proof, CIS-2) | — | **Proved**: `edgeSectionEvaluation_fst_eq_family`, `exists_section_edgeSectionEvaluation_source`, `exists_edgeTransport_coherentHomotopy_of_sections` | `SSet` | Evaluating a section family agrees with endpoint restriction. A section of source evaluation defines the map to the target fiber. Any two choices give coherently homotopic maps. |
| Coherent inverses of transport along an edge of a Kan fibration (HTT Prop. 2.1.3.1 forward, CIS-2) | — | **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_target_of_rightFibrations`, `fibration_edgeSectionEvaluation_source_of_rightFibrations`, `exists_edgeTransport_coherentInverse_of_fibration` | `SSet` | For a right fibration, target evaluation is trivial Kan and source evaluation is Kan. For a Kan fibration, a section of target evaluation gives a coherent homotopy inverse to any chosen source transport. |
| Right homotopy extension criterion (dual of HTT Cor. 2.1.2.10, CIS-2) | — | **Proved**: `rightHornPrismClamp_lower`, `rightHorn_retract_terminalPrism`, `rightFibrations_iff_terminalEndpointComparison` | `SSet` | Every right horn is a retract of its actual terminal-endpoint prism. Right fibrations are exactly the maps whose terminal-endpoint cotensor comparison lifts against all monomorphisms. |
| Fixed-edge target evaluation criterion for Kan fibrations (HTT Prop. 2.1.3.1, CIS-2) | — | **Proved**: `rlp_monomorphisms_internalHomComparison_iff_sectionSpaceRestriction`, `rlp_monomorphisms_terminalEndpointComparison_iff_edgeSectionEvaluation`, `fibration_iff_rlp_monomorphisms_edgeSectionEvaluation_target` | `SSet` | Actual pullback pasting reduces triviality of the cotensor comparison to restrictions over fixed diagrams. A left fibration is Kan exactly when all fixed-edge target evaluations lift against every simplicial monomorphism. |
| Trivial Kan lifting from a simplicial homotopy inverse (HTT Prop. 2.1.3.1, CIS-2) | — | **Proved**: `exists_edge_in_fiber_of_parallel_image_edges`, `exists_fiberwiseHomotopy_of_section_of_fibration`, `rlp_monomorphisms_of_fibration_of_homotopyInverse` | `SSet` | A Kan fibration with Kan domain and a simplicial homotopy inverse admits a strict section and a deformation over the base. Lifting the initial-endpoint prism solves every monomorphism lifting square. |
| Edge transport characterization of Kan fibrations (HTT Prop. 2.1.3.1, CIS-2) | — | **Proved**: `rlp_monomorphisms_edgeSectionEvaluation_target_of_transport_inverse`, `hasSimplicialHomotopyInverse_edgeTransport_of_fibration`, `fibration_iff_edgeTransport_homotopyInverse` | `SSet` | A left fibration is Kan exactly when every base edge admits a transport choice with a two-sided ordinary simplicial homotopy inverse. The converse makes each actual target evaluation trivial Kan. |
| Homotopy-category transport criterion (HTT Prop. 2.1.3.1, CIS-2) | — | **Proved**: `KanHomotopyCategory.classOf_eq_iff_homotopy`, `KanHomotopyCategory.isIso_classOf_iff_hasSimplicialHomotopyInverse`, `KanHomotopyCategory.fibration_iff_isIso_edgeTransportClass` | `SSet` | The category of Kan complexes has simplicial homotopy classes as its morphisms. A left fibration is Kan exactly when the choice-independent transport class over each edge is an isomorphism between the actual vertex fibers. |
| Gluing of section families across the inner two-horn (HTT transport, CIS-2) | — | **Proved**: `sectionSpaceHomEquiv_comp_parameter`, `sectionSpaceHomEquiv_comp_restriction`, `exists_triangleFamily_of_leftFibrations` | `SSet` | Compatible consecutive-edge families over any parameter extend across the whole base triangle in a left fibration. Family restriction computes by actual precomposition in the corresponding factor. |
| Endpoint evaluations of a diagonal section family (HTT transport, CIS-2) | — | **Proved**: `edgeSectionEvaluationToTotal_comp`, `exists_diagonalEdgeSection_of_leftFibrations` | `SSet` | Two compatible consecutive section families over a fixed base triangle give a diagonal family with both specified outer endpoint maps into the total space. |
| Identity and composition of edge transport classes (HTT transport, CIS-2) | — | **Proved**: `KanHomotopyCategory.transportOnEdge_eq_of_sourceSection`, `KanHomotopyCategory.transportOnEdge_id`, `KanHomotopyCategory.transportOnEdge_comp` | `SSet` | Transport between the actual Kan vertex fibers is independent of the source section. Degenerate edges give identity morphisms, and a base triangle gives the composition equation for its three edge classes. |
| Transport functor on the homotopy category of the base (HTT transport, CIS-2) | — | **Proved**: `KanHomotopyCategory.leftFibrationTransportFunctor`, `KanHomotopyCategory.leftFibrationTransportFunctor_obj_mk`, `KanHomotopyCategory.leftFibrationTransportFunctor_map_homMk` | `SSet` | Any left fibration gives a functor from the actual homotopy category of its base to the homotopy category of Kan complexes. It sends a vertex to its strict pullback fiber and an edge to its choice-independent transport class. |
| Maps of section spaces over a fixed base (HTT transport, CIS-2) | — | **Proved**: `vertexFiberMap_comp`, `sectionSpaceHomEquiv_comp_postcompose`, `sectionSpacePostcompose_edgeSectionEvaluation` | `SSet` | Maps over a common base induce maps of actual vertex fibers and fixed-diagram section spaces. Postcomposition computes on the actual uncurried families and commutes with both endpoint evaluations. |
| Naturality of edge transport under maps of left fibrations (HTT transport, CIS-2) | — | **Proved**: `KanHomotopyCategory.sectionSpacePostcompose_edgeSourceEvaluation`, `KanHomotopyCategory.sectionSpacePostcompose_edgeTargetEvaluation`, `KanHomotopyCategory.transportOnEdge_natural` | `SSet` | A map over a common base induces the actual maps between the named vertex fibers. Its strict endpoint squares give the naturality equation for transport in the homotopy category. |
| Natural transformations of transport functors (HTT transport, CIS-2) | — | **Proved**: `KanHomotopyCategory.leftFibrationTransportNatTrans`, `KanHomotopyCategory.leftFibrationTransportNatTrans_app_mk`, `KanHomotopyCategory.leftFibrationTransportNatTrans_comp` | `SSet` | Maps over a common base induce natural transformations of the actual transport functors. Their components are classes of strict fiber maps, and they preserve identity and vertical composition. |
| Functoriality of transport on the slice of left fibrations (CIS-2) | — | **Proved**: `KanHomotopyCategory.leftFibrationsOverTransport`, `KanHomotopyCategory.leftFibrationsOverTransport_obj`, `KanHomotopyCategory.leftFibrationsOverTransport_map_app_mk` | `Over Y`, `SSet` | The full subcategory of left fibrations over a fixed base maps to the functor category of transport diagrams. The construction computes objects and strict vertex-fiber components. |
| Cocartesian edges and the left-fibration implication (HTT §2.4.2, CIS-2) | — | **Proved**: `cocartesianFibrations`, `isCocartesianEdge_of_leftFibrations`, `cocartesianFibrations_of_leftFibrations` | `SSet` | The actual relative undercategory comparison defines the cocartesian edge condition. Each edge of a left fibration is cocartesian, and each base edge has a cocartesian lift with prescribed source. |
| All-edge cocartesian criterion for left fibrations (dual of HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `hasLiftingProperty_firstOuterHorn_of_relativeComparisons`, `hasLiftingProperty_leftOneHorn_iff_initialEndpoint`, `leftFibrations_iff_cocartesianFibrations_and_all_edges` | `SSet` | A cocartesian fibration with every edge cocartesian is a left fibration, and conversely. The actual first outer horn pushout supplies all higher index-zero lifts, and lifting a prescribed source supplies the one-horn. |
| Marked first outer horn criterion for a cocartesian edge (HTT §2.4.1, CIS-2) | — | **Proved**: `rlp_monomorphisms_relativeEndpointComparison_iff_hasLift_firstOuterHorn`, `isCocartesianEdge_iff_hasLift_firstOuterHorn` | `SSet` | An edge is cocartesian exactly when each first outer horn marked on that edge lifts over the prescribed base simplex. Both lift equations and the empty boundary in dimension two are included. |
| Invertible and degenerate cocartesian edges (HTT §2.4.1, CIS-2) | — | **Proved**: `isCocartesianEdge_of_invStruct`, `isCocartesianEdge_const`, `cocartesianFibrations_of_isTerminal` | `SSet` | Along an inner fibration over a quasicategory, the two inverse triangles make an edge cocartesian. The degenerate edge supplies each prescribed-source lift over a terminal target. |
| Base change of cocartesian edges and fibrations (HTT §2.4, CIS-2) | — | **Proved**: `isCocartesianEdge_of_isPullback`, `cocartesianFibrations_of_isPullback` | `SSet` | Actual pullbacks preserve cocartesian edges and produce cocartesian outgoing lifts from each prescribed source over the new base. The morphism property is stable under base change. |
| Composition of cocartesian edges and fibrations (HTT §2.4, CIS-2) | — | **Proved**: `isCocartesianEdge_comp`, `cocartesianFibrations_comp`, `cocartesianFibrations_of_isIso` | `SSet` | Cocartesian edges for successive maps induce a cocartesian edge for the composite. Cocartesian fibrations compose, and all simplicial isomorphisms are cocartesian fibrations. |
| Opposite duality of relative slice comparisons (HTT Prop. 2.1.2.1 and §2.4, CIS-2) | — | **Proved**: `joinExtensionsOpIso_postcomp`, `joinExtensionsRelativeComparisonOpIso`, `rlp_monomorphisms_relativeComparison_op_iff` | `SSet` | Opposite exchanges the actual undercategory and overcategory relative comparisons by an arrow isomorphism. Both pullback projections commute, and all-monomorphism lifting transfers in both directions. |
| Normalized cartesian edges (HTT Def. 2.4.1.1 and §2.4.1, CIS-2) | — | **Proved**: `leftJoinExtensionsRelativeComparisonIsoOfReindex`, `op_initialEndpoint_hom_eq_terminalEndpoint`, `isCocartesianEdge_iff_isCartesianEdge_op` | `SSet` | Reindexing preserves both relative overcategory pullback projections. Standard-simplex reversal carries the initial coface to the terminal coface and transfers the cocartesian edge predicate to the actual cartesian predicate. |
| Cartesian fibrations and right fibrations (HTT §2.4.2, CIS-2) | — | **Proved**: `cartesianFibrations`, `isCartesianEdge_of_rightFibrations`, `cartesianFibrations_of_rightFibrations` | `SSet` | Cartesian fibrations lift each base edge with prescribed target. Every edge of a right fibration is cartesian, and the terminal one-horn gives the incoming lift with both strict equations. |
| Opposite duality of cartesian and cocartesian fibrations (HTT Def. 2.4.2.1, CIS-2) | — | **Proved**: `opEdgeMap_endpoint`, `cocartesianFibrations_iff_op_cartesianFibrations` | `SSet` | Reversal exchanges both represented endpoints, matching prescribed-source and prescribed-target lifts with their exact base edges. A simplicial map is cocartesian exactly when its opposite is cartesian. |
| Ambient transport of cartesian edges (HTT Def. 2.4.1.1 and §2.4.1, CIS-2) | — | **Proved**: `leftJoinExtensionsRelativeComparisonIsoOfAmbient`, `opEdgeMap_opEdgeMap_hom`, `isCartesianEdge_iff_isCocartesianEdge_op` | `SSet` | An ambient isomorphism transports the actual relative overcategory comparison and both pullback projections. Canonical double reversal identifies cartesianness with cocartesianness of the represented opposite edge. |
| Marked last outer horn criterion (HTT §2.4.1, CIS-2) | — | **Proved**: `firstOuterHornInitialEdge_opHornIso_inv_left`, `op_firstOuterHorn_iff_hasLift_lastOuterHorn`, `isCartesianEdge_iff_hasLift_lastOuterHorn` | `SSet` | An edge is cartesian exactly when each last outer horn marked on its actual final edge lifts over the prescribed base simplex. Reversal transfers the specific square in both directions. |
| Inverse edges and the Cartesian mark (HTT Prop. 2.4.1.5 and Cor. 2.4.1.6, CIS-2) | — | **Proved**: `invStruct_iff_isCartesianEdge_and_invStruct_map`, `isCartesianEdge_iff_invStruct_of_isTerminal` | `SSet` | An edge along an inner fibration over a quasicategory admits inverse triangles exactly when it is Cartesian and its image admits inverse triangles. For the terminal projection the Cartesian mark detects the inverse triangles. |
| Cartesian triangle cancellation over arbitrary simplicial bases (HTT Prop. 2.4.1.7, CIS-2) | — | **Proved counterexample**: `exists_innerFibration_cartesian_triangle_cancellation_counterexample` | `SSet` | A monomorphic inner fibration between two subcomplexes of `Δ[3]` has a triangle whose second and composite edges are Cartesian. Its first edge fails a marked last outer two-horn. |
| Cone extension over a triangle in a quasicategory (HTT Prop. 2.4.1.7 proof, CIS-2) | — | **Proved**: `surjective_vertices_triangle_overcategory_restrict_long`, `surjective_vertices_triangle_overcategory_restrict_first` | `SSet` | Each actual cone vertex over the first or long edge extends to a cone vertex over the full triangle. Both comparisons are the actual join restrictions at vertices. |
| Trivial Kan lifting reflected by vertex-surjective base change (HTT Prop. 2.4.1.7 proof, CIS-2) | — | **Proved**: `rlp_monomorphisms_of_rightFibrations_of_surjective_vertex_base_change` | `SSet` | A right fibration lifts against all monomorphisms if its actual pullback along a map surjective on vertices has that property. The proof compares the strict fibers at a vertex and a chosen lift. |
| All-edge cartesian criterion for right fibrations (HTT Prop. 2.4.2.4 (1)–(2), CIS-2) | — | **Proved**: `rightFibrations_iff_cartesianFibrations_and_all_edges` | `SSet` | A cartesian fibration with every edge cartesian is right, and conversely. The terminal one-horn supplies prescribed-target lifting and the local final-edge criterion fills higher last horns. |
| Ambient transport of cartesian fibrations (HTT Def. 2.4.2.1, CIS-2) | — | **Proved**: `cartesianFibrations_iff_ambient_iso`, `cartesianFibrations_iff_op_cocartesianFibrations` | `SSet` | Ambient isomorphisms preserve and reflect prescribed-target cartesian lifts. A simplicial map is cartesian exactly when its actual opposite is cocartesian. |
| Cartesian base change (HTT Prop. 2.4.1.3 (2) and Prop. 2.4.2.3 (2), CIS-2) | — | **Proved**: `isCartesianEdge_of_isPullback`, `cartesianFibrations_of_isPullback` | `SSet` | An actual pullback preserves the cartesian marking of an edge from its image and preserves cartesian fibrations. The existing morphism property is stable under base change. |
| Cartesian composition (HTT Prop. 2.4.1.3 (3) and Prop. 2.4.2.3 (1), (3), CIS-2) | — | **Proved**: `isCartesianEdge_comp`, `cartesianFibrations_comp`, `cartesianFibrations_of_isIso` | `SSet` | A cartesian edge with cartesian image is cartesian for the composite. Cartesian fibrations compose and include isomorphisms. |
| Strict fibers of relative overcategories (HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `rightFibrations_leftJoinExtensionsRelativeProjection`, `isPullback_leftJoinExtensionsRelativeFiberProjection`, `kanComplex_leftJoinExtensionsRelativeFiber` | `SSet` | The actual relative projection over an inner fibration is right. Its strict slice fiber is Kan whenever the corresponding ambient pullback fiber is Kan, over any simplicial base. |
| Cartesian edge comparison at a slice vertex (HTT Def. 2.4.1.1 and Prop. 2.4.2.4, CIS-2) | — | **Proved**: `iteratedOvercategoryIso_hom_postcomp`, `iteratedRelativeProjectionIso`, `isCartesianEdge_iff_rlp_iteratedRelativeProjection` | `SSet` | The actual iterated overcategory isomorphism intertwines postcomposition and both relative pullback projections. For a point diagram, the relative projection at its cone vertex detects the Cartesian mark on the represented edge. |
| Trivial relative projections along left-anodyne restrictions (dual of HTT Prop. 2.1.2.5, CIS-2) | — | **Proved**: `rlp_monomorphisms_leftJoinExtensionsRelativeComparison_of_leftAnodyne`, `rlp_monomorphisms_iff_of_split_baseChange`, `rlp_monomorphisms_leftJoinExtensionsRelativeProjection_iff_of_retract` | `SSet` | A left-anodyne restriction gives trivial relative lifting. If it has a retraction and the image diagram factors through it, the relative projection lifts against all monomorphisms exactly when the restricted projection does. |
| Cartesian factoring triangle as a strict slice edge (HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `cartesianFibrations_factors_edge`, `exists_edgeInOvercategory_of_fixedBaseTriangle` | `SSet` | The actual factoring triangle over the source degeneracy records both edges into the target as vertices of the point overcategory. Its image in the base overcategory is the degenerate edge at the prescribed arrow. |
| Cartesian marks along coherent strict slice paths (HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `rlp_monomorphisms_relativeProjection_coherentEndpoints_iff`, `isCartesianEdge_iff_coherentPath_in_strictSliceFiber` | `SSet` | The two endpoints of a coherent path in the actual strict slice fiber represent edges over the same base arrow. They have the same Cartesian mark. |
| Cartesian Kan-fiber criterion (HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `rightFibrations_of_cartesianFibrations_of_kanFibers`, `rightFibrations_iff_cartesianFibrations_and_kanFibers` | `SSet` | A map of simplicial sets is a right fibration exactly when it is Cartesian and every actual strict vertex fiber is Kan. The factoring triangle gives a coherent path in the strict slice fiber and hence transfers the Cartesian mark. |
| Cocartesian Kan-fiber criterion (dual of HTT Prop. 2.4.2.4, CIS-2) | — | **Proved**: `leftFibrations_iff_cocartesianFibrations_and_kanFibers` | `SSet` | A map of simplicial sets is a left fibration exactly when it is cocartesian and every actual strict vertex fiber is Kan. The strict opposite fiber isomorphism transfers the Kan hypothesis. |
| Pointed contraction at a final vertex (HTT §1.2.12, CIS-2) | — | **Proved**: `IsFinal.exists_pointedContraction` | `SSet` | The walking-arrow homotopy joins the identity to the constant map at a final vertex and is constant on the whole cylinder of that vertex. |
| Right anodyne inclusion of a final vertex (HTT §4.1.2, CIS-2) | — | **Proved**: `rightAnodyneExtensions_of_pointedContraction`, `IsFinal.rightAnodyneExtensions_point` | `SSet` | The inclusion of a final vertex lifts on the left against all right fibrations. The proof fixes both the prescribed point and base map by lifting a relative cylinder. |
| Right-fibration Yoneda evaluation (Cisinski Ch. 5 and HTT §4.1.1, CIS-2) | — | **Proved**: `pointOvercategorySectionEvaluation`, `pointOvercategorySectionEvaluation_fst_eq_family`, `rlp_monomorphisms_pointOvercategorySectionEvaluation` | `SSet` | Evaluation of the actual point-overcategory section space at its identity takes values in the strict vertex fiber, restricts actual families at that point, and lifts against all simplicial monomorphisms. |
| Left anodyne inclusion of an initial vertex (dual of HTT §4.1.2, CIS-2) | — | **Proved**: `IsInitial.leftAnodyneExtensions_point` | `SSet` | The actual inclusion of an initial vertex lifts against every left fibration, by transferring the opposite final-vertex inclusion. |
| Initial identity of a point undercategory (HTT §1.2.12, CIS-2) | — | **Proved**: `oppositePointUndercategoryIso_app_identity`, `isInitial_pointUndercategoryIdentity` | `SSet` | The actual opposite point-slice isomorphism sends the identity in the undercategory to the identity in the overcategory, which gives initiality of the original vertex. |
| Left-fibration Yoneda evaluation (Cisinski Ch. 5 and dual of HTT §4.1.1, CIS-2) | — | **Proved**: `pointUndercategorySectionEvaluation`, `pointUndercategorySectionEvaluation_fst_eq_family`, `rlp_monomorphisms_pointUndercategorySectionEvaluation` | `SSet` | Evaluation of the actual point-undercategory section space at its identity restricts families at that point and lifts against all simplicial monomorphisms into the strict vertex fiber. |
| Naturality of point-slice Yoneda evaluation (CIS-2) | — | **Proved**: `sectionSpacePostcompose_pointOvercategorySectionEvaluation`, `sectionSpacePostcompose_pointUndercategorySectionEvaluation` | `SSet` | A map of total spaces over the common base commutes strictly with evaluation at the identity in both point slices. |
| Mapping spaces of strict representable fibrations (Cisinski Ch. 5, CIS-2) | — | **Proved**: `isIso_representableRightMapEvaluation_classOf`, `isIso_representableLeftMapEvaluation_classOf` | `SSet` | Evaluation of maps between the actual point-slice representable fibrations gives the corresponding left and right mapping spaces by trivial Kan fibrations. Both evaluations induce isomorphisms in the Kan homotopy category. |
| Inner / cartesian / cocartesian fibrations & composition | `is-inner-family`, `is-cocartesian-family` (`rzk-shott`), `is-cartesian-composite`, `is-cocartesian-composite` (`rzk-formalizations` `20`, `23`–`25`) | Planned (HTT §2.4) | Quasicategory / CSS | Closure under composition via relative inner tetrahedral horn fillers |
| Discrete reflections & Quillen's Theorem B (canonicity, converse & small classifier) | `dual-quillen-B-base-change-left-fibration` (`35`), `quillen-B-comparison-agrees-with-arrow-based-comparison` (`43`), `equiv-on-reflected-slice-from-fiber-comparisons` (`47`), `quillen-B-with-small-classifier` (`49`) | Planned | Quasicategory / CSS | Complete synthetic Quillen B suite (`31`–`49`) under fibration base change |
| Exponentiable families, Rezk $\Sigma$, inner-horn telescopes & cocartesian Yoneda pullbacks | `is-rezk-total-type-from-segal` (`50`), `is-segal-exponentiable-family-composition` (`55`), `iff-segal-exponentiable-cocartesian-families-and-covariant-representables` (`61`), `last-fiber-evaluation-adjunction` (`70`), `localization-total-type-at-lifted-marks-of-family-with-both-lifts` (`77`), `is-segal-relative-inner-horn-telescope-from-stage-factorization` (`80`), `is-equiv-gap-on-family-maps-of-cocartesian-yoneda-restrictions` (`99o`) | Planned (Conduché / Ayala–Francis / HTT) | Quasicategory / CSS | Dependent products, both-lift exponentiability, Segal telescopes & cocartesian Yoneda pullback squares (`50`–`99o`) |
| $(\infty,1)$-Yoneda Lemma | `yoneda-lemma` (`09-yoneda.rzk.md`) | Planned (HTT §5.1.3) | Quasicategory / CSS | Core lemma for representability & presheaves |
| Straightening / Unstraightening for Spaces & Directed Univalence | `rar`, `amazing-predicate`, `is-a-cov`, `is-a-cov-shape-ext`, `S`, `dirglue`, `S-is-rezk-II` (`triangulated/01–05`) | Planned (HTT §2.2 / §3.2) | Quasicategory / Triangulated | Synthetic uses `♭`/`ᵒᵖ` modalities + tiny `𝕀`; see Open Problem 3 |
| Straightening / Unstraightening for $\mathrm{Cat}_\infty$ | Planned (synthetic universe of Segal/Rezk types) | Planned (HTT §3.2) | Quasicategory / CSS | Gateway to HTT Ch. 5–6 and HA Ch. 2 |

## Relative slice comparisons (HTT Proposition 2.1.2.1)

Fix simplicial sets $A,B,X,S$ in one arbitrary universe (`SSet.{u}`), a monomorphism $k:A\to B$, a diagram $p:B\to X$, and $q:X\to S$. Both comparisons exist for arbitrary maps. The hypotheses below give their lifting properties. In each row $F$ is the displayed comparison, and its two equations describe the legs of the **categorical pullback** on every probe $T$. Here $pk=p\circ k$ and $qp=q\circ p$. [IAS HTT, April 2017, p. 60](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=78).

| Source statement and actual comparison | Book construction and its two legs | Foundation theorem and remaining Book obligation |
|---|---|---|
| **Under.** For $q$ an inner fibration, $F:X_{p/}\to X_{pk/}\times_{S_{qpk/}}S_{qp/}$ is a left fibration. | For $e:B\star T\to X$ extending $p$, $\pi_1F(e)=e\circ(k\star1_T)$ and $\pi_2F(e)=q\circ e$. These are `simplicialUndercategoryRelativeComparison_fst` and `_snd` via `simplicialUndercategoryHomEquiv_change`. [Book comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/7139b9e351f9e564988f6ffb544fce7cda995d0c/HigherToposTheory/Chapter2/RelativeUndercategories.lean) | `leftFibrations_joinExtensionsRelativeComparison` proves the result for `joinExtensionsRelativeComparison k p q` under `[Mono k]` and `[SSet.InnerFibration q]`. For the Book map, `hasLiftingProperty_join_iff_relativeUndercategory` reduces each left-horn lift to lifting the joined pushout against $q$. **Next Lane B unit:** establish inner anodyneness for the Book pushout with $k$ on the left and a generating left horn on the right; apply the transfer for every $p$. [Foundation theorem](https://github.com/higher-category-formalization/lean-formalizations/blob/6f2a39f126555de8ed9608fcab07c9593668a7bd/LeanFormalizations/Quasicategories/UndercategoryRelativeLeftFibration.lean) · [Book transfer](https://github.com/higher-category-formalization/higher-topos-theory/blob/7139b9e351f9e564988f6ffb544fce7cda995d0c/HigherToposTheory/Chapter2/RelativeUndercategoryLifting.lean) |
| **Over.** For $q$ a left fibration, $F:X_{/p}\to X_{/pk}\times_{S_{/qpk}}S_{/qp}$ is a left fibration. | For $e:T\star B\to X$ extending $p$, $\pi_1F(e)=e\circ(1_T\star k)$ and $\pi_2F(e)=q\circ e$. `simplicialOvercategoryRelativeComparison_fst`, `_snd` and `_homEquiv` identify both legs. [Book comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/7139b9e351f9e564988f6ffb544fce7cda995d0c/HigherToposTheory/Chapter2/RelativeOvercategories.lean) | `leftFibrations_leftJoinExtensionsRelativeComparison` proves the result for `leftJoinExtensionsRelativeComparison k p q` under `[Mono k]` and `leftFibrations q`, via the stronger all-horn result. The Book still needs the left-horn lifts under this ambient **left**-fibration hypothesis. The Book now has `hasLiftingProperty_relativeOvercategory_of_join` and the **right**-fibration conclusion for inner $q$, which is the dual of the first row. [Book lifting transfer](https://github.com/higher-category-formalization/higher-topos-theory/blob/a1df1d7f5597da7c0093a8949f44c8bae2d8eb7c/HigherToposTheory/Chapter2/RelativeOvercategoryRightFibration.lean) [Foundation theorem](https://github.com/higher-category-formalization/lean-formalizations/blob/6f2a39f126555de8ed9608fcab07c9593668a7bd/LeanFormalizations/Quasicategories/OvercategoryRelativeLeftFibration.lean) |

**Reuse at the Book pins.** A shared join in [#580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) must preserve the two inclusions and their naturality. Use the natural probe equivalences for $B\star T$ and $T\star B$ to identify the Book slices with `joinExtensions` and `leftJoinExtensions`, respectively. Compatibility with restriction and postcomposition then induces isomorphisms of the two pullback **arrows**, along which lifting transports. Identify the Book predicate `IsLeftFibration` with the foundation's `leftHornInclusions.rlp` by testing the same $\Lambda_i^{n+1}$ for $i<n+1$. These adapters and the imports of the two relative theorems remain unverified at the Book pins. [#599](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/599) checked narrow join, degreewise join and fibration-duality imports on Lean 4.36.0, but the full foundation trial failed, including `JoinExtensionsAdjunction`. [#600](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/600) supplies the Book root-import join and slice regression for a future switch.

**Ledger handoff at Book `a1df1d7`.** Status: *planned; both comparisons and their two legs are checked, as is the dual of the first assertion. Both Book left-fibration conclusions remain open.* Taking $A=\varnothing$, $S=\Delta^0$ and $X$ a quasicategory makes $X\to\Delta^0$ an inner fibration. The empty-diagram undercategory identifies with $X$, and the slices in the terminal base are terminal, so the first target identifies with $X$. This gives the left-fibration projection $X_{p/}\to X$ and hence the quasicategory $X_{p/}$ for arbitrary $p$, as checked in [#244](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/244) (Corollary 2.1.2.2). [#312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312) concerns the stronger anodyne hypotheses for trivial Kan lifting in 2.1.2.5. Straightening classifies fibrations and is a separate milestone.

## Dependencies & Related

- **Depends on**: [00. Foundations & Models](00-foundations-and-models.md), [01. Basic $(\infty,1)$-Categories](01-infty-categories-basics.md)
- **Unlocks**: [03. Presentability & HTT](03-presentability-and-htt.md), [04. Higher Algebra](04-higher-algebra.md)
- **Open problems**: [Triangulated Modalities & Directed Univalence](../open-problems/triangulated-modalities-and-directed-univalence.md)
- **Optional external Lean prior art**: [External Lean 4 $(\infty,1)$-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (`unaoya/SerrePositivity` Yoneda & Left Straightening, `yun2liu3/lean4-simplicial` left/right fibrations, `TauCeti` $\mathrm{Cat}_\infty$).
