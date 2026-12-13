---
type: blueprint-topic
title: 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge
description: Milestones for the standalone Lean 4 compiler in rzk-lean-core, Mathlib-free stratified Rzk Core verifier, Path 2 direct CCTT semantics with shapes and restrictions, concrete bisimplicial model, and synthetic-to-analytic theorem transport.
track: metatheory-bridge
status: in-progress
tags:
  - rzk-core
  - cctt
  - semantics
  - bisimplicial-sets
  - tope-certificates
  - transport-bridge
updated: "2026-12-14"
rzk_refs: []
lean_refs:
  - external/rzk-lean-core/RzkCore/Universe.lean::Level
  - external/rzk-lean-core/RzkCore/Universe.lean::LevelConstraint.check_sound
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeTyping
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeSubst
  - external/rzk-lean-core/RzkCore/Cube.lean::CubeTyping.subst
  - external/rzk-lean-core/RzkCore/Cube.lean::checkCubeTyping
  - external/rzk-lean-core/RzkCore/Cube.lean::checkCubeTyping_sound
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeEntails
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeEntails.subst
  - external/rzk-lean-core/RzkCore/Tope.lean::TopeCert
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert_sound
  - external/rzk-lean-core/RzkCore/Syntax.lean::Expr
  - external/rzk-lean-core/RzkCore/ShapeSubstitution.lean::CubeSubst.lift
  - external/rzk-lean-core/RzkCore/ShapeSubstitution.lean::Expr.substCube_comp
  - external/rzk-lean-core/RzkCore/Scope.lean::Context.checkScope_substCube
  - external/rzk-lean-core/RzkCore/UniverseBounds.lean::checkUniverseBounds_iff
  - external/rzk-lean-core/RzkCore/TermSubstitution.lean::Expr.substTerm_substCube
  - external/rzk-lean-core/RzkCore/Judgment.lean::Derivable
  - external/rzk-lean-core/RzkCore/Conversion.lean::Derivable.termEqTyped
  - external/rzk-lean-core/RzkCore/ConversionCertificate.lean::ConversionRule.plan
  - external/rzk-lean-core/Semantics/ProductComparison.lean::ProductComparison
  - external/rzk-lean-core/Semantics/ProductComparison.lean::shapeAppAt
  - external/rzk-lean-core/Semantics/ShapePoints.lean::shapePoints
  - external/rzk-lean-core/RzkCore/Judgment.lean::CertifyingChecker
  - external/rzk-lean-core/RzkCore/ConversionCertificate.lean::verifyConversion_sound
  - external/rzk-lean-core/RzkCore/Tope.lean::verifyTopeCert_subst
  - external/rzk-lean-core/Semantics/ShapeContexts.lean::certificate_sound
  - external/rzk-lean-core/RzkCore/ShapeTyping.lean::Derivable.shapeBetaRhs
  - external/rzk-lean-core/RzkCore/DependentPi.lean::Derivable.substTerm
  - external/rzk-lean-core/RzkCore/DependentPi.lean::Derivable.piBetaRhs
  - external/rzk-lean-core/RzkCore/Bounded.lean::Derivable.no_univ_self
  - external/rzk-lean-core/RzkCore/Instantiation.lean::SchemaInstance.check_iff
  - external/rzk-lean-core/RzkCore/Declarations.lean::checkDeclarations_sound
  - external/rzk-lean-core/RzkCore/Certificate.lean::boundedCertifyingChecker
  - external/rzk-lean-core/RzkCore/Certificate.lean::boundedDeclarationVerifier
  - external/rzk-lean-core/RzkCore/Verify.lean::run_sound
  - external/rzk-lean-core/RzkCore/Verify.lean::Verified.support
  - external/rzk-lean-core/RzkCore/Verify.lean::Verified.prepared
  - external/rzk-lean-core/RzkCore/FullVerify.lean::project
  - external/rzk-lean-core/RzkCore/FullVerify.lean::closed_sound
  - external/rzk-lean-core/RzkCore/UniverseApplication.lean::Derivable.piUnivMember_bounds
  - external/rzk-lean-core/RzkCore/UniverseApplication.lean::FullVerify.reject_sameLevelProduct
  - external/rzk-lean-core/RzkCore/LockedReplay.lean::Safe.formation
  - external/rzk-lean-core/RzkCore/ModalContext.lean::Has.idMotiveInstance
  - external/rzk-lean-core/RzkCore/ModalContext.lean::Admissible.instPath
  - external/rzk-lean-core/RzkCore/ModalContext.lean::Step.preserve
  - external/rzk-lean-core/RzkCore/LockedReplay.lean::run_sound
  - external/rzk-lean-core/RzkCore/MixedGuards.lean::Formula.exact
  - external/rzk-lean-core/RzkCore/MixedGuards.lean::Valid.covered
  - external/rzk-lean-core/RzkCore/MixedAdmission.lean::Valid.admitted
  - external/rzk-lean-core/RzkCore/MixedBottom.lean::Valid.point
  - external/rzk-lean-core/RzkCore/MixedBottom.lean::Valid.probe
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.bottoms
  - external/rzk-lean-core/RzkCore/Named.lean::Spine.admissible
  - external/rzk-lean-core/RzkCore/Named.lean::At.typed
  - external/rzk-lean-core/RzkCore/Named.lean::At.introSafe_iff
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::namedDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Sound.namedTerms
  - external/rzk-lean-core/RzkCore/MixedAdmission.lean::verify_sound
  - external/rzk-lean-core/RzkCore/MixedGuards.lean::Valid.vertexOverlap
  - external/rzk-lean-core/RzkCore/MixedDiscrete.lean::Valid.select
  - external/rzk-lean-core/RzkCore/MixedDiscrete.lean::reachable
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.discretes
  - external/rzk-lean-core/RzkCore/MixedReplay.lean::run_sound
  - external/rzk-lean-core/RzkCore/MixedCover.lean::Valid.bounded
  - external/rzk-lean-core/RzkCore/MixedCover.lean::Valid.reachable
  - external/rzk-lean-core/RzkCore/MixedCover.lean::Valid.vertexCovered
  - external/rzk-lean-core/RzkCore/MixedCover.lean::Valid.localCovered
  - external/rzk-lean-core/RzkCore/PathReplay.lean::Ready.independent
  - external/rzk-lean-core/RzkCore/PathReplay.lean::derive
  - external/rzk-lean-core/RzkCore/ShapeReplay.lean::derive
  - external/rzk-lean-core/RzkCore/BinderReplay.lean::plan
  - external/rzk-lean-core/RzkCore/FaceReplay.lean::derive
  - external/rzk-lean-core/RzkCore/FaceReplay.lean::coherent
  - external/rzk-lean-core/RzkCore/FaceReplay.lean::FaceStep.admitted
  - external/rzk-lean-core/RzkCore/FaceReplay.lean::assemble
  - external/rzk-lean-core/RzkCore/BoundaryReplay.lean::formation
  - external/rzk-lean-core/RzkCore/BoundaryReplay.lean::prescribed
  - external/rzk-lean-core/RzkCore/BoundaryReplay.lean::computeAfter
  - external/rzk-lean-core/RzkCore/BoundaryReplay.lean::BoundaryStep.admitted
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::overlap
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::restricted
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::Faces.System.common
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::RestrictedCase.plan
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::CommonCase.plan
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::compareBoundary
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::weakenSection
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::invariant
  - external/rzk-lean-core/RzkCore/RestrictedReplay.lean::BoundaryChange.plan
  - external/rzk-lean-core/RzkCore/AdaptReplay.lean::compile
  - external/rzk-lean-core/RzkCore/AdaptReplay.lean::plan
  - external/rzk-lean-core/RzkCore/ShapeSubstitution.lean::CubeSubst.fresh_lift_weaken
  - external/rzk-lean-core/RzkCore/PatternCompilation.lean::checkSpine
  - external/rzk-lean-core/RzkCore/ShapeReplay.lean::ShapeMatch
  - external/rzk-lean-core/RzkCore/FullVerify.lean::Rule.references
  - external/rzk-lean-core/RzkCore/PointReplay.lean::run_sound
  - external/rzk-lean-core/RzkCore/PointReplay.lean::Accepted.compute
  - external/rzk-lean-core/RzkCore/PointReplay.lean::Accepted.permute
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::run_sound
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Accepted.shared
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Accepted.compute
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::OrderedAt.project
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::modalDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::cubeDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::indexedDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::pathDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::shapeDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Sound.shapeTerms
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.replayed
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.pointDependencies
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Sound.replayPointEquality
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::Sound.replayPointTerms
  - external/rzk-lean-core/RzkCore/ShapePoints.lean::Valid.termEq
  - external/rzk-lean-core/RzkCore/ShapePointReplay.lean::run_termEq
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.conversions
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::EqAt.subst
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::rebox_sub
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::Bounded.safe
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::expandPi_sub
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::expandPi_typed
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::EqAt.typed
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::Bounded.eqAt
  - external/rzk-lean-core/RzkCore/ModalConversion.lean::verify_sound
  - external/rzk-lean-core/RzkCore/ModalAscription.lean::Ascribed.subst
  - external/rzk-lean-core/RzkCore/ModalAscription.lean::Ascribed.sndPair
  - external/rzk-lean-core/RzkCore/ModalTransport.lean::AscribedEq.sndBeta
  - external/rzk-lean-core/RzkCore/ModalTransport.lean::AscribedEq.subst
  - external/rzk-lean-core/RzkCore/ModalTransport.lean::Valid.sound
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.transports
  - external/rzk-lean-core/RzkCore/ModalAscription.lean::Ascription.verify_sound
  - external/rzk-lean-core/RzkCore/ModalApplication.lean::Applied.subst
  - external/rzk-lean-core/RzkCore/ModalApplication.lean::Valid.sound
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.localValid
  - external/rzk-lean-core/RzkCore/OrderedShape.lean::bounds_agree
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::CheckedAt.pathTerms
  - external/rzk-lean-core/RzkCore/OrderedPaths.lean::Applied.derivable
  - external/rzk-lean-core/RzkCore/PathFamily.lean::Installed.reserved
  - external/rzk-lean-core/RzkCore/PathFamily.lean::AppliedAll.witness
  - external/rzk-lean-core/RzkCore/OrderedReplay.lean::checkedFamily
  - external/rzk-lean-core/RzkCore/IndexedModal.lean::specialize_typed
  - external/rzk-lean-core/RzkCore/CubeFieldReplay.lean::installed
  - external/rzk-lean-core/Semantics/Examples/FaceAdmission.lean::Admission.notDisjoint
  - external/rzk-lean-core/Semantics/CCTT.lean::SplitComprehensionCat
  - external/rzk-lean-core/Semantics/CCTT.lean::CCTTWithShapes
  - external/rzk-lean-core/Semantics/CCTT.lean::UniverseStack
  - external/rzk-lean-core/Semantics/Comprehension.lean::reindex_generic_pair
  - external/rzk-lean-core/Semantics/DecodedUniverses.lean::decode_lift_reindex
  - external/rzk-lean-core/RzkCore/Height.lean::Derivable.raiseHeight
  - external/rzk-lean-core/RzkCore/HistoryHeight.lean::required_le_iff
  - external/rzk-lean-core/RzkCore/HistoryHeight.lean::covers
  - external/rzk-lean-core/RzkCore/HistoryHeight.lean::recorded_eq
  - external/rzk-lean-core/RzkCore/HistoryHeight.lean::derive
  - external/rzk-lean-core/RzkCore/LevelTrace.lean::audit_isSome
  - external/rzk-lean-core/RzkCore/LevelTrace.lean::exact_replay
  - external/rzk-lean-core/RzkCore/LevelTrace.lean::allows
  - external/rzk-lean-core/RzkCore/LevelTrace.lean::Report.height_le_iff
  - external/rzk-lean-core/RzkCore/LevelTrace.lean::height_le
  - external/rzk-lean-core/RzkCore/RuleGuards.lean::inspect
  - external/rzk-lean-core/RzkCore/RuleGuards.lean::plan_checks
  - external/rzk-lean-core/RzkCore/RuleGuards.lean::Traversal.guard_checks
  - external/rzk-lean-core/RzkCore/RuleGuards.lean::inspect_height_iff
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::exact_run
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::covers
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::submitted_le_height
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::height_checks_iff
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::height_le_recorded
  - external/rzk-lean-core/RzkCore/ClosureInventory.lean::derive
  - external/rzk-lean-core/RzkCore/Certificate.lean::CertificateReference.schemaChecks_eq
  - external/rzk-lean-core/RzkCore/Certificate.lean::checkSchemaReferences_levels_iff
  - external/rzk-lean-core/RzkCore/Certificate.lean::checkSchemaReferences_checks
  - external/rzk-lean-core/Bridge/RzkBridge/ReplayHeight.lean::bounds
  - external/rzk-lean-core/Bridge/RzkBridge/ReplayHeight.lean::classifier
  - external/rzk-lean-core/Bridge/RzkBridge/ReplayHeight.lean::lift_subst_lower
  - external/rzk-lean-core/Bridge/RzkBridge/ReplayHeight.lean::decode_subst_lower
  - external/rzk-lean-core/Bridge/RzkBridge/ReplayHeight.lean::comparison
  - external/rzk-lean-core/Semantics/HistoryHeight.lean::valid_selected_iff
  - external/rzk-lean-core/Semantics/HeightComparison.lean::valid_prefix_iff
  - external/rzk-lean-core/Semantics/HeightComparison.lean::prefix_reindex_lift
  - external/rzk-lean-core/Bridge/RzkBridge/HeightComparison.lean::decoded_prefix
  - external/rzk-lean-core/Semantics/LowerCoherence.lean::normalizeLower
  - external/rzk-lean-core/Semantics/LowerCoherence.lean::coherentLower_iff
  - external/rzk-lean-core/Semantics/LowerCoherence.lean::normalizeLower_prefix
  - external/rzk-lean-core/Bridge/RzkBridge/LowerCoherence.lean::lift_lower
  - external/rzk-lean-core/Bridge/RzkBridge/LowerCoherence.lean::coherentLower
  - external/rzk-lean-core/Bridge/RzkBridge/LowerCoherence.lean::reindex_lift_lower
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSplit.lean::ordinalComprehension
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSections.lean::sections_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSections.lean::sections_lift
  - external/rzk-lean-core/Bridge/RzkBridge/GeneratorExtension.lean::extendsSmallReedyDisplays
  - external/rzk-lean-core/Bridge/RzkBridge/GeneratorExtension.lean::ordinalCodes_fibrant
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::ofBounds
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::standard
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::classifier
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::lower_isPullback
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::decode_lower
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalHierarchy.lean::decoded
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalLift.lean::ordinalInclusion_comp
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalLift.lean::ordinalInclusion_isPullback
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSelected.lean::ordinalDecode_classify
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalBound.lean::mk_ordinalCodes_le
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalLower.lean::lowerCode_classifies
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalComparison.lean::realizable_of_bisimplex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalGeneric.lean::ordinalCodeEquiv
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalGeneric.lean::ordinalGeneric
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalGeneric.lean::OrdinalCharts.classifies
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalExtension.lean::ordinalCodes_fibrant_iff
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyLocality.lean::smallReedyDisplay_iff_cartesianBisimplex
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::sigmaFiber_natural
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::sigma_small
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::sigma
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::sigmaBaseChange
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::sigmaSections
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::pair_precompose
  - external/rzk-lean-core/Bridge/RzkBridge/ReedyClosure.lean::projections_precompose
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::sigma
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::sigmaComparison_pullback
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::sigma_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::bound_regular
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::sigmaName
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::decode_sigmaName
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalSigma.lean::subst_sigmaName
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalPairs.lean::sigmaComparison_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalPairs.lean::sigmaSections_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalPairs.lean::ordinalDependentSums
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalPairs.lean::OrdinalHierarchy.decode_pair_form
  - external/rzk-lean-core/Bridge/RzkBridge/TypedBoundary.lean::TypedBoundary
  - external/rzk-lean-core/Bridge/RzkBridge/TypedBoundary.lean::small
  - external/rzk-lean-core/Bridge/RzkBridge/TypedBoundary.lean::cartesian
  - external/rzk-lean-core/Bridge/RzkBridge/TypedBoundary.lean::sections
  - external/rzk-lean-core/Bridge/RzkBridge/HorizontalFace.lean::ReflectsVertical.horizontal
  - external/rzk-lean-core/Bridge/RzkBridge/HorizontalRestriction.lean::horizontal_reedy
  - external/rzk-lean-core/Bridge/RzkBridge/HorizontalRestriction.lean::horizontalDisplay
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryCover.lean::Covers.isPushout
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryCover.lean::glue_iff
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryCover.lean::coveredSections
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryCover.lean::horizontalSections
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryBaseChange.lean::pull_agrees_iff
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryBaseChange.lean::value_of_comparison
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryBaseChange.lean::pull_forget_cartesian
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryBaseChange.lean::pull_cartesian
  - external/rzk-lean-core/Bridge/RzkBridge/BoundaryBaseChange.lean::horizontalBaseChange
  - external/rzk-lean-core/Bridge/RzkBridge/RangeChart.lean::ofRange_comap
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalRestriction.lean::restrictionComparison_isIso
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalRestriction.lean::restriction_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalRestriction.lean::decode_restrictionName
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalRestriction.lean::subst_horizontalRestrictionName
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalRestrictionTerms.lean::restrictionSections_reindex
  - external/rzk-lean-core/Bridge/RzkBridge/DependentProduct.lean::fiberEquiv_natural
  - external/rzk-lean-core/Bridge/RzkBridge/DependentProduct.lean::small
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalCharts.lean::extend_graph
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalTables.lean::ordinalTablePresheaf
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalCodes.lean::RealizedTable.code_injective
  - external/rzk-lean-core/Bridge/RzkBridge/OrdinalCodes.lean::RealizedTable.code_extend
  - external/rzk-lean-core/Semantics/Soundness.lean::ModelInterpretation
  - external/rzk-lean-core/Semantics/Soundness.lean::IsSoundModel
  - external/rzk-lean-core/Semantics/Fundamental.lean::fundamental
  - external/rzk-lean-core/Semantics/CoreSoundness.lean::sound
  - external/rzk-lean-core/Semantics/Validity.lean::term_eq_of_valid
  - external/rzk-lean-core/Semantics/Bisimplicial.lean::BisimplicialSet
---

# 05. Stratified Rzk Core, Path 2 CCTT Semantics & Transport Bridge

## Purpose & Target Repository

[Soundness of stratified Rzk (#530)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530), the [standalone Lean 4 compiler (#1090)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) and [the first theorem transports (#31)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) share a kernel. Each has its own completion criteria.

宇宙階層を備えた Rzk の健全性証明、Lean 4 製の独立したコンパイラ、解析側への定理の移送をそれぞれ目標とする。コンパイラはソースと依存先を自ら読み、構文解析、名前解決、精緻化、型検査を行う。受理したとき、元の宣言に対応する判断が、記録した仮定のもとで導出できることを Lean で証明する。

The reviewed specification defines the language. The J0.1 decision below fixes the roles of level, schematic and object binders. Lane C can implement the explicit J0.1 example while Lane D settles level inference (#1101) and the reviewed grammar (#1102). The correspondence proof must address the same running checker and the adopted syntax. Model construction proceeds independently. [#1100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100) · [#1101](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1101) · [#1102](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1102)

新言語の正しさは、採用した仕様と健全性証明で判断する。旧コンパイラとの構文、受理判定、推論、警告の一致は求めない。既存の証明は命題、仮定、宇宙の一般性を保ちながら、少ない修正で移せるかを代表例で調べる（[#1103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1103)）。変更量を減らすために型規則を緩めない。

| Result | Evidence required |
|---|---|
| Initial core | [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5) proves the fundamental theorem for the bounded rules under the evaluation and realization laws below. |
| Standalone compiler | Install a Lean 4 CLI that reads ordinary and literate Rzk projects, resolves imports, elaborates terms and checks the full admitted profile without external parsers, elaborators or prepared certificates. Prove that success on the actual input yields a derivation of the written claim with its checked dependencies and assumptions. Demonstrate the new language on real source files and report source locations for failures. |
| First transports | BR-1 checks a bounded derivation and its dependencies. BR-2 supplies the concrete interpretation. BR-3 identifies the checked source judgment with an analytic final-object or Yoneda statement. Each result records its assumptions. |
| Full language | For every admitted rule of the versioned new language, connect source elaboration, certificate replay and validity in a compatible model at the same judgment. Include level lifts, data and path constructors, patterns, modalities and both intervals. Report exclusions and residual trust. |
| Library use | Check the mathematical ports of the two libraries separately. Trace each result to its original and ported revisions, checked imports and assumptions. Record corrections and outstanding gaps. Export validated HTT and HA statements to downstream Lean consumers. |

Track [compiler coverage](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) separately from [model validity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530). A replay with trusted source capture or a supplied elaboration plan leaves the corresponding compiler step open. Once a feature runs on a valid input, replay the relevant historical cases before claiming coverage of that rule. A parser failure or unsupported rule leaves the corresponding soundness test open.

### J0.1 source claims and binder roles

A module fixes the source bytes, repository and revision, path, logical options, selected blocks, and ordered imports and commands. A definition claim fixes its qualified identity, telescopes, constraints, context, asserted type, and body. Preserve written names and spans through resolution. A checked import needs a verified earlier export and a checked use matching the exact source key, level values, height, resolved prefix arguments and expected judgment. Record proof and conversion dependencies and authorized assumptions. [Reviewed design](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100#issuecomment-7666320238)

In `E ; Δ ; P ⊢ Ξ | Φ | Γ ⊢ J`, `E` is the earlier checked environment and `Δ` is the scoped telescope of natural-number level parameters and constraints. The schematic slots in `P` range externally over checked syntax or families of judgments with a specified context and dependencies. Ordinary binders extend the internal contexts. Cube points in `Ξ` and topes in `Φ` cannot acquire a dependency on `Γ` through schematic substitution. Close sections over their declared parameters in order. After separating levels, `P` ends at the last schematic slot, retaining any ordinary binders on which later slots depend. Abstract the remaining ordinary suffix by Π and λ. At a use, instantiate levels, then check and substitute prefix arguments in order. Saturation precedes the resulting object judgment. `SchemaInstance.check` validates structural admissibility. Typed arguments and linkage to the actual declaration and source remain separate obligations. Silent resizing, same-level universe self-typing, unsaturated schemas as object values and unchecked holes are excluded. [Binder decision and examples](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100#issuecomment-7666320238) · [Structural instance check](https://github.com/higher-category-formalization/rzk-lean-core/blob/b620c78815243fd4aa3d08a6dfcfe324623f0172/RzkCore/Instantiation.lean#L131-L171)

The first parser target is a single complete annotated definition ending at end of input. The identity has one level parameter `i`, an empty schematic prefix, and ordinary `A : Uᵢ` and `x : A`. Its type is `Π (A : Uᵢ). Π (x : A). A` and its body is `λ (A : Uᵢ). λ (x : A). x`. A renamed copy resolves to the same expressions. A body changed to `A` resolves to a term of `Uᵢ`, where `A` was required. The reviewed manual replays succeed at `(i, height) = (0, 2)` and `(1, 3)`, and the latter level fails at height two. The structural self-classification control passes the instance check, while rule replay rejects the proposed `Uᵢ : Uᵢ` because universe formation gives `Uᵢ` a type at `i+1`. In the marking example, the outer `Σ (W : Uᵢ)` of the marking type is object quantification and raises the result to `i+1` under the stated hom formation assumptions. These examples fix abstract inputs and expected judgments. [Worked judgments and independent controls](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100#issuecomment-7666320238) · [Pinned marking source](https://github.com/higher-category-formalization/rzk-formalizations/blob/f09b66e0d50d26ce458480f6d4edd0762a268089/src/categories/34-descent-of-classifying-maps.rzk.md#L19-L26)

J0.1 supplies the binder prerequisite for #1101. That decision supplies the level rules for #1102. The parser (#1091) can start with a documented spelling of explicit annotations. Reconcile the implementation with the adopted grammar for the proof in #1374. `FullVerify.same` still requires an exact level vector and height across the dependency keys it checks. Uses with a different vector or height need checked specialization or reindexing. Restrictions, coercions, modalities, data and paths remain in the language obligations with their own rules and soundness evidence. [#1101](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1101) · [#1102](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1102) · [Exact dependency checks](https://github.com/higher-category-formalization/rzk-lean-core/blob/b620c78815243fd4aa3d08a6dfcfe324623f0172/RzkCore/FullVerify.lean#L239-L266)

## Layered Architecture (`rzk-lean-core`)

1. **`RzkCore` (strictly Mathlib-free — fast build, minimal TCB)**:
   - **Universe layer**: Predicative universe-level expressions (`zero`, `succ`, `max`, `var`) and a batch checker for level scope, constraint satisfaction at a fixed valuation, and strict bounds on the supplied levels. Universe formation uses the successor level as well. [rzk-lean-core#4](https://github.com/higher-category-formalization/rzk-lean-core/pull/4)
   - **Cube layer ($\Xi$)**: Directed interval `2` (the auxiliary lattice interval `𝕀` is a separate extension), unit cube `1`, cube products, executable typechecking (`checkCubeTyping_sound` / completeness / uniqueness), and well-typed cube substitution (`CubeSubst`, `CubeTyping.subst`).
   - **Tope layer ($\Phi$)**: Declarative tope entailment $\Xi \mid \Phi \vdash \psi$, cube-substitution preservation (`TopeEntails.subst`), and executable certificate checker `verifyTopeCert` covering all 16 rules including interval endpoints (`leZero`, `leOne`) with soundness proof `verifyTopeCert_sound` (aligned with Ahrens's tope certificate research).
   - **Core syntax & judgments**: 3-layer contexts $\Xi \mid \Phi \mid \Gamma$, $\Pi/\Sigma/\mathrm{Id}$, `shapePi`, Rzk's free-standing restrictions $A[\phi \mapsto a]$, explicit coercion witnesses for Path 2, optional `♭`/`ᵒᵖ` modality hooks, and `CertifyingChecker` contract (`verify j c = true → Derivable j`). The raw cube action lifts substitutions through shape extents and bodies, and preserves identity and composition. [rzk-lean-core#2](https://github.com/higher-category-formalization/rzk-lean-core/pull/2)
   - **Structural scope and substitution** check tope formulas over the cube context and telescope annotations over preceding entries. Ordinary substitution avoids capture in both binder classes, preserves raw scope with scoped images, and interchanges with cube substitution by reindexing the images. [rzk-lean-core#3](https://github.com/higher-category-formalization/rzk-lean-core/pull/3) · [rzk-lean-core#5](https://github.com/higher-category-formalization/rzk-lean-core/pull/5)
   - **Initial bounded kernel** checks telescope annotations over their prefixes. Ordinary variables use weakened annotations, and universe formation and cumulativity check the classifier against the fixed valuation and height. The checker and soundness contracts share these bounds. [rzk-lean-core#6](https://github.com/higher-category-formalization/rzk-lean-core/pull/6)
   - **Dependent sums** form at the maximum of the domain and family levels. The second projection has type $B[\pi_1p]$. On a pair, congruence along the first β equation converts the second component into that fiber. Both β judgments are stable under ordinary substitution and reindexing along cubes. [rzk-lean-core#22](https://github.com/higher-category-formalization/rzk-lean-core/pull/22)
   - **Shape diagrams and tope inclusions** interpret sorted terms as natural maps and tope contexts as stable subobjects. The horizontal interval uses the pointwise order on monotone maps into $[1]$. Checked tope entailments hold at every degree, and cube substitution pulls back guarded domains. The link to an interpreted telescope requires a shape realization in the comprehension model. [rzk-lean-core#23](https://github.com/higher-category-formalization/rzk-lean-core/pull/23)
   - **Single-face restrictions** check the boundary under its ambient face and permit introduction with typed agreement there. An explicit forgetful application computes to the boundary when the face is entailed. The formation and computation judgments are stable under ordinary and cube substitution. [rzk-lean-core#24](https://github.com/higher-category-formalization/rzk-lean-core/pull/24)
   - **Ordinary Unit and empty-face elimination** give a bounded Unit classifier, its canonical inhabitant and its typed uniqueness equation. A recBOT term checks at the formed expected type using a contradiction in the local topes. Both substitutions preserve the rules and the local contradiction. [rzk-lean-core#27](https://github.com/higher-category-formalization/rzk-lean-core/pull/27)
   - **Two-branch tope elimination** checks coverage of the ambient domain, each branch under its guard, and typed agreement on the intersection. The branch equations apply under an entailed guard and persist under substitution and local refinement. [rzk-lean-core#28](https://github.com/higher-category-formalization/rzk-lean-core/pull/28)
   - **Based homogeneous identity elimination** checks the motive over an endpoint and a path from the fixed base point. Its reflexivity equation computes at the jointly instantiated motive and survives ordinary and cube substitution. [rzk-lean-core#29](https://github.com/higher-category-formalization/rzk-lean-core/pull/29)
   - **Typed invariant conversion** compares types at a common classifier and terms at a common checked type, including at the highest permitted classifier. Both restriction-face entailments and the typed equality on their overlap survive reindexing. Explicit casts implement type and context conversion, including under dependent binders. The trace checker recomputes the compared endpoints, validates the actual premise references at the same bounds, and reports conversion dependencies. [rzk-lean-core#31](https://github.com/higher-category-formalization/rzk-lean-core/pull/31) · [rzk-lean-core#33](https://github.com/higher-category-formalization/rzk-lean-core/pull/33)
   - **Specified boundary displays** constrain each bisimplex whenever a restriction of its base enters the face. The section correspondence holds over each test context. Pulling back the display, face and section gives an isomorphic restriction over the new base, with a commuting forgetful square. Reedy closure of this display is a further proof obligation. [rzk-lean-core#25](https://github.com/higher-category-formalization/rzk-lean-core/pull/25)

2. **`Semantics` (Path 2 — CCTT Direct Semantics + Bisimplicial Model)**:
   - **Abstract model**: `SplitComprehensionCat` (`CCTTsplit`, Najmaei–van der Weide–Ahrens–North POPL 2026) extended to `CCTTWithShapes` capturing the fibration tower $A \twoheadrightarrow \Gamma \twoheadrightarrow \Phi \hookrightarrow I$, free-standing restriction types, forgetful coercions, and strict reindexing.
   - **Terms and substitution** interpret terms as sections in split cartesian comprehension. Pairing and its inverse use the actual context projection. The generic variable recovers the paired section after substitution, with explicit transports for identity and composition. [rzk-lean-core#7](https://github.com/higher-category-formalization/rzk-lean-core/pull/7)
   - **Universes**: The finite-height stack has a decoding interface for sections of the code types. The model laws give strict agreement of lifting, decoding and reindexing, and code a universe at a strictly higher level. The concrete classifier construction and closure proofs are tracked separately. [rzk-lean-core#9](https://github.com/higher-category-formalization/rzk-lean-core/pull/9) · [Concrete size and stability specification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/552#issuecomment-7627182917)
   - **Explicit restriction forgetting** composes the boundary inclusions as maps of displays over the context. For a fixed chain, reassociation and inserted identities preserve the map. Base change preserves the composite by comparing each pulled-back restriction with the restriction at its reindexed boundary. [rzk-lean-core#30](https://github.com/higher-category-formalization/rzk-lean-core/pull/30)
   - **Guarded products and tope elimination** interpret guarded abstraction and application on actual bisimplicial displays. Evaluation satisfies typed beta, and the product comparison over a substituted base has inverse maps. Compatible sections on a cover glue uniquely, compute on each face and commute with substitution. The empty locus has a unique section. The moving-guard and two-face examples exercise endpoint specialization and conflicting branches. Relative Reedy fibrancy and classifier closure are tracked in [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696). [rzk-lean-core#35](https://github.com/higher-category-formalization/rzk-lean-core/pull/35)
   - **Dependent types in a split comprehension category** use stable product and sum section correspondences, a terminal family and a stable based identity extension with its reflexivity equation. At fixed limits, local validity depends on the specified decoding, smallness and interpretation equations. Explicit examples cover dependent evaluation, second projection with varying fibers and identity elimination at reflexivity. The uniform interpretation remains in [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5). [rzk-lean-core#37](https://github.com/higher-category-formalization/rzk-lean-core/pull/37)

   - **Implicit coercions on guarded universe codes** commute with substitution. All permitted paths with common endpoints give the same map, including lift followed by forgetting and the reverse order. Shape variance is restricted to guard inclusion on fixed coordinates. The parsed variable example uses an independent source interpretation. General dependent function variance and arbitrary display representations remain open. [rzk-lean-core#39](https://github.com/higher-category-formalization/rzk-lean-core/pull/39)

   - **Invariant transport** checks an unchanged term at an equal type with a substitution-stable head. The replay requires both typing and type equality and collects their support. A directional forget alone is insufficient. The tests check functions and pairs against β-redex types. The complete declaration replay including the inverse methods remains in [#697](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/697). [rzk-lean-core#44](https://github.com/higher-category-formalization/rzk-lean-core/pull/44)

   - **Typed product η** checks both functions at a common ordinary or guarded product and compares applications at the fresh variable. The initial model requires `ProductComparison` on the full domain or guard. Endpoint agreement is insufficient. Interpreting these tests in the concrete model remains [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703). [rzk-lean-core#46](https://github.com/higher-category-formalization/rzk-lean-core/pull/46)

   - **Initial soundness** follows by induction over the 68 original bounded rules, invariant transport and both product η rules at one valuation and height. The theorem uses admissible binder functions, a pointwise evaluation and a realization by actual telescope values, decoded classifiers and sections. The explicit forgetful map computes on an entailed face. Comparing the resulting section after substitution with its pullback requires type and value stability on scoped expressions. A terminal ordinary model with the horizontal interval witnesses these assumptions. General natural families over the Reedy model remain open in [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703). [rzk-lean-core#43](https://github.com/higher-category-formalization/rzk-lean-core/pull/43)

   - **Ordinary indexed data** now checks small uniform type parameters, an optional natural index and directly recursive point fields at height at least two. Projection past inserted induction hypotheses preserves dependent fields. The intrinsically typed Lean tree uses natural indices and lifted equality. It supports small elimination and point computation under substitution. Resolved signatures and normalized ascriptions are inputs. Source elaboration and compatible model witnesses remain open. [rzk-lean-core#45](https://github.com/higher-category-formalization/rzk-lean-core/pull/45)

   - **Ordinary shape realization** presents the small type freely generated by the points of an externally guarded cube. Point computation for a supplied method follows from guarded β and respects face restrictions and substitutions. Neutral source matches, modal variants and the common display interpretation remain open. [rzk-lean-core#47](https://github.com/higher-category-formalization/rzk-lean-core/pull/47)

   - **Restriction comparison** now checks guarded application congruence, forgetting, reintroduction and extensionality. The fundamental lemma uses the existing interpretation of coercion and restriction membership. Computing at a boundary still requires its face. This supplies component steps for [#697](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/697). Full replay and concrete realization remain open. [rzk-lean-core#48](https://github.com/higher-category-formalization/rzk-lean-core/pull/48)

   - **Unindexed path constructors** now check one path over a small point prefix with type and map parameters. Endpoint images, dependent transport and recursion hypotheses commute with substitution. With checked realization premises including point conversion, J gives the type of the opaque computation law. Circle, pushout and truncation still need stable model witnesses in [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704). Multiple paths and full source elaboration remain open. [rzk-lean-core#49](https://github.com/higher-category-formalization/rzk-lean-core/pull/49)

   - **Two interval sorts** check the directed inclusion into the auxiliary bounded distributive lattice. Inequalities, equalities and directed cover are valid under typed substitutions in each pointwise interpretation with a totally ordered bounded sublattice. The Boolean square separates unrestricted auxiliary cover. Modal integration, naturality and tininess remain open. [rzk-lean-core#50](https://github.com/higher-category-formalization/rzk-lean-core/pull/50)

   - **Ordered modal locks** now check local accessibility across the three layers and reverse directed comparisons. Explicit motives for modal lets distinguish the boxed argument from its content. Admissible substitution respects all future locks and preserves typed head computation. No unrestricted projection of modal sum fields is available. General tope entailment, full conversion and stable modal displays remain open. [rzk-lean-core#51](https://github.com/higher-category-formalization/rzk-lean-core/pull/51)

   - **Ordinary patterns**. Check dependent tuple projections and compile complete constructor permutations at a fixed resolved family instance. Named methods receive fields and recursive hypotheses in generated order. Indexed dependent motives are explicit. Guarded point methods use the Shape interface and path methods remain explicit. Combined source replay remains open. [rzk-lean-core#53](https://github.com/higher-category-formalization/rzk-lean-core/pull/53)

   - **Locked case analysis** derives methods for resolved nonrecursive point signatures, checks the dependent total Shape consumer and verifies two-branch coverage and overlap equations. A split inside sharp cannot be reused on the outer edge. Signed coordinates require the appropriate opposite access. Indexed modal families and a stable display model remain open. [rzk-lean-core#54](https://github.com/higher-category-formalization/rzk-lean-core/pull/54)

   - **Target concrete model** — Reedy-fibrant bisimplicial sets $\mathsf{ssSet}_u = \mathrm{Fun}(\Delta^{\mathrm{op}} \times \Delta^{\mathrm{op}}, \mathrm{Type}_u)$, aligning with the Complete Segal Space definitions in `lean-formalizations`.

3. **Transport Bridge**
   - The downstream Lake package in `rzk-lean-core/Bridge` imports the core and a compatible pinned `lean-formalizations`. Its smoke checks exercise the simplicial functor laws, Reedy pullback theorem, and split comprehension interface. Lane B supplies reusable CSS APIs in the analytic foundation. Lane C assembles the concrete semantics and transport proofs downstream. [Bridge package](https://github.com/higher-category-formalization/rzk-lean-core/tree/3f873470525d9dd7a3ca81a918da12b8fc26ff21/Bridge)
   - **Small Reedy displays** preserve their cardinal bound under actual base change. Evaluation at a bidegree identifies the new projection fiber with the original fiber at the image point. Both legs determine the inverse, and the comparison is natural in both simplicial directions. The resulting display retains the Reedy fibration, lifted bound and cartesian square. [rzk-lean-core#26](https://github.com/higher-category-formalization/rzk-lean-core/pull/26)
   - **Dependent sums of small Reedy displays** compose the actual display projections. At each bidegree the composite fiber is equivalent to a dependent sum over the actual intermediate fiber, naturally in both simplicial directions. Composition preserves relative Reedy fibrancy, and regularity of the common bound gives strict smallness of the composite with the universe lifts in place. Pasting the two cartesian base-change squares gives a cartesian square for the composite. [Composition and base change](https://github.com/higher-category-formalization/rzk-lean-core/blob/b696609902be4c20d737a761cff442669b66be8a/Bridge/RzkBridge/ReedyClosure.lean#L25-L74)
     Generalized sections over any substitution correspond to dependent pairs whose second section lies over the actual first section. Pairing and projections are inverse and commute with precomposition. The Boolean fixture composes two two-element fiber stages to give a four-element fiber and verifies its base change at the true vertex. The strict bound three fits both stages and fails for the composite. [Generalized sections](https://github.com/higher-category-formalization/rzk-lean-core/blob/b696609902be4c20d737a761cff442669b66be8a/Bridge/RzkBridge/ReedyClosure.lean#L76-L116) · [Boolean fixtures](https://github.com/higher-category-formalization/rzk-lean-core/blob/b696609902be4c20d737a761cff442669b66be8a/Bridge/tests/ReedyClosure.lean#L55-L145) · [#1313](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1313)
   - **Selected ordinal tables for dependent sums** enumerate the pairs of local labels given by the first table's cut and the second table's cuts over those labels. The comparison from the actual composite total to the selected total is an isomorphism over the base. Reindexing along any substitution gives equality of the whole selected table, including its action graphs, using the actual canonical extension map for the first table to reindex the second. A regular ambient bound permits the selection. Each regular inner bound is inherited when both inputs are small at that bound. [Selected tables and comparison](https://github.com/higher-category-formalization/rzk-lean-core/blob/f59cc53fa21e26f654834129aefb92a755d4a917/Bridge/RzkBridge/OrdinalSigma.lean#L14-L95)
     At an eligible hierarchy level, the selected sum has a code whose decoding is the selected table, and substitution commutes with forming that code before decoding. The standard finite hierarchy has regular bounds. The fixtures verify the four selected labels, equality of tables after substituting the true vertex and naming in a standard hierarchy with distinct inner and ambient bounds. [Hierarchy and level codes](https://github.com/higher-category-formalization/rzk-lean-core/blob/f59cc53fa21e26f654834129aefb92a755d4a917/Bridge/RzkBridge/OrdinalSigma.lean#L99-L129) · [Selected-table fixtures](https://github.com/higher-category-formalization/rzk-lean-core/blob/f59cc53fa21e26f654834129aefb92a755d4a917/Bridge/tests/OrdinalSigma.lean#L47-L129) · [#1317](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1317)
   - **Dependent pair terms in ordinal comprehension** use the actual selected total and the pullback of the second display along its own first term. For regular ambient μ, the comparison with the iterated total commutes with the two canonical extension maps after transport along reindexing of the selected sum table. Pairing and the two projections satisfy both inverse laws and commute with substitution, with the second projection transported along the equation for the first. When both inputs are small at the same regular level, decoding the selected code gives this formation. [Pair operations and level decoding](https://github.com/higher-category-formalization/rzk-lean-core/blob/ebcbe7006e2b458b0ebb2f02487eb68b452a2c17/Bridge/RzkBridge/OrdinalPairs.lean#L35-L122)
     At the true vertex in the Boolean fixture, the second term retains its false label. Its arrow lies over the selected true first coordinate, which differs from the alternate false coordinate above the same vertex. [Boolean fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/ebcbe7006e2b458b0ebb2f02487eb68b452a2c17/Bridge/tests/OrdinalPairs.lean#L54-L134) · [#1321](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1321) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696)
   - **Restrictions to a typed boundary** prescribe an actual section of the given display over a face. The forgetful map is monic, so injection into the ambient fiber preserves any strict componentwise cardinal bound, including with independent cell and size universes. For a monic face, the restriction pulls back to the identity over the face. Over any test map its sections correspond to ambient sections agreeing on the pullback of the face. Both directions commute with precomposition. [Typed restriction and smallness](https://github.com/higher-category-formalization/rzk-lean-core/blob/a96700f8478b76b1584134a6d77a90070195b5fd/Bridge/RzkBridge/TypedBoundary.lean#L22-L94) · [Section equivalence](https://github.com/higher-category-formalization/rzk-lean-core/blob/a96700f8478b76b1584134a6d77a90070195b5fd/Bridge/RzkBridge/TypedBoundary.lean#L96-L137)
     The Boolean fixture prescribes false over the true face. Two sections differ away from it, the identity label cannot lift, and substitution along the face recovers the prescribed value. [Boolean face fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/a96700f8478b76b1584134a6d77a90070195b5fd/Bridge/tests/TypedBoundary.lean#L16-L71) · [#1324](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1324)
   - **Relative Reedy lifting for horizontal faces** applies to the same typed restriction. A horizontal face pulls back a simplicial monomorphism embedded as a map of vertically discrete bisimplicial sets. The face is monic and reflects vertical restrictions. If the original projection is relative Reedy, the restricted projection is relative Reedy as well. The filler is the prescribed section when the whole test factors through the face. In the other case the generating domain already contains every constrained cell, so the ambient Reedy lift gives a restricted section. The actual restricted display inherits the original strict fiber bound, including at singular bounds. [Horizontal face criterion](https://github.com/higher-category-formalization/rzk-lean-core/blob/34f2ed20f88b6b9d31ea76783b93ee213871845b/Bridge/RzkBridge/HorizontalFace.lean#L22-L58) · [Relative lifting and smallness](https://github.com/higher-category-formalization/rzk-lean-core/blob/34f2ed20f88b6b9d31ea76783b93ee213871845b/Bridge/RzkBridge/HorizontalRestriction.lean#L118-L156)
     The proper horizontal vertex fixture retains relative lifting and smallness for the Boolean display. A vertical vertex mono fails reflection, so the negative control concerns the sufficient hypothesis for lifting. [Horizontal and vertical fixtures](https://github.com/higher-category-formalization/rzk-lean-core/blob/34f2ed20f88b6b9d31ea76783b93ee213871845b/Bridge/tests/HorizontalRestriction.lean#L70-L94) · [#1328](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1328)
   - **Gluing typed boundary values on a covered union** uses two monic pieces that cover each bidegree. The union is the pushout of their actual pullback intersection. Two prescriptions for the same display glue to a unique prescription over the union exactly when they agree on that intersection. For any test map, sections of the glued restriction correspond to ambient sections satisfying both local prescriptions. The equivalence commutes with precomposition and applies to the actual small relative Reedy display for a horizontal union. [Union and unique gluing](https://github.com/higher-category-formalization/rzk-lean-core/blob/eeddc14adec49083f3e65fe02f217d743181eece/Bridge/RzkBridge/BoundaryCover.lean#L21-L88) · [Sections on arbitrary tests](https://github.com/higher-category-formalization/rzk-lean-core/blob/eeddc14adec49083f3e65fe02f217d743181eece/Bridge/RzkBridge/BoundaryCover.lean#L115-L161)
     Two proper pieces of the three-point fixture intersect at one point. The compatible values glue uniquely and changing that point's value on one piece rules out gluing. Precomposition to a piece is checked on an inhabited section type. The prescription is over the union. [Three-point fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/eeddc14adec49083f3e65fe02f217d743181eece/Bridge/tests/BoundaryCover.lean#L55-L88) · [#1332](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1332)
   - **Cartesian base change of typed restrictions** uses the supplied pullbacks of the face and ambient display to lift the specified boundary value. The new boundary condition agrees with the original one after composition on any test. When the face is monic, the map of actual constrained totals gives pullback squares for both forgetful inclusions and family projections and carries the new boundary to the old one. Commuting with forgetting already forces the equation on prescribed values. For horizontal faces, the resulting cartesian display retains the original relative Reedy fibration and strict fiber bound. [Pullback of the prescribed value](https://github.com/higher-category-formalization/rzk-lean-core/blob/f43a669ea33155bca96923d2c4c2d1f7b812a9c8/Bridge/RzkBridge/BoundaryBaseChange.lean#L19-L62) · [Cartesian comparisons](https://github.com/higher-category-formalization/rzk-lean-core/blob/f43a669ea33155bca96923d2c4c2d1f7b812a9c8/Bridge/RzkBridge/BoundaryBaseChange.lean#L89-L143)
     In the Boolean swap fixture, the false label over true pulls back to the false label over false. The constrained fiber there is an inhabited singleton, and changing the label prevents a comparison over the same ambient map. [Boolean swap fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/f43a669ea33155bca96923d2c4c2d1f7b812a9c8/Bridge/tests/BoundaryBaseChange.lean#L51-L90) · [#1335](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1335)
   - **Selected ordinal tables and level codes for typed restrictions** enumerate the subset of ambient ordinal labels that survive the constraint at each bisimplex. The selected total compares isomorphically over the base with the actual restricted total and inherits any strict fiber bound of the input table. A cartesian face pullback along an arbitrary substitution preserves the subset of labels, giving equality of the entire selected table, including its action graphs. The corresponding level code decodes to that table and commutes with substitution as an equality of code sections. The general statements use relative Reedy fibrations for the original and pulled restrictions, supplied by horizontal lifting in the horizontal case. [Range chart](https://github.com/higher-category-formalization/rzk-lean-core/blob/b620c78815243fd4aa3d08a6dfcfe324623f0172/Bridge/RzkBridge/RangeChart.lean#L16-L44) · [Table and level-code laws](https://github.com/higher-category-formalization/rzk-lean-core/blob/b620c78815243fd4aa3d08a6dfcfe324623f0172/Bridge/RzkBridge/OrdinalRestriction.lean#L25-L129)
   - **Terms and dependent products (#696).** The [selected restriction comparison](https://github.com/higher-category-formalization/rzk-lean-core/pull/136) transports sections, forgetting, boundary computation and introduction under reindexing. The [dependent product on representables](https://github.com/higher-category-formalization/rzk-lean-core/pull/137) identifies its fibers naturally with sections over the pulled-back indexing family. Two maps with small fibers at the same inaccessible cardinal give a product with small fibers there, without a monicity premise. This size bound leaves Reedy closure and the full interpretation open.
     The Boolean fixture prescribes false over true. The selected fiber there has one label, and the fiber over false retains both. Substitution along the face gives the singleton fiber. The strict bound three holds and bound one fails. Selected term operations and their laws remain in #1347. Products, identities and shape products remain open in #696. [Selected fibers and substitution](https://github.com/higher-category-formalization/rzk-lean-core/blob/b620c78815243fd4aa3d08a6dfcfe324623f0172/Bridge/tests/OrdinalRestriction.lean#L67-L148) · [#1342](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1342) · [#1347](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1347) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696)
   - **Split Reedy comprehension** names small relative Reedy displays and acts on names by precomposition. Context extension and pairing are defined using the actual geometric pullback. Both pullback coordinates give the strict square equations after transport. The generic variable recovers the paired section after two successive changes of base. [rzk-lean-core#32](https://github.com/higher-category-formalization/rzk-lean-core/pull/32)
   - **Ordinal presentations of Reedy displays** transport actual small displays over the same base, preserving the two simplicial actions, relative fibrancy, and the fiber bounds. A bounded classifier with exact decoding cannot distinguish the full family of raw names for one singleton display when the number of names reaches the classifier's bound. The selected tables now give fibrant classifiers and strict nested decoding by the generator extension theorem below. [rzk-lean-core#34](https://github.com/higher-category-formalization/rzk-lean-core/pull/34) · [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690)
   - Prove definition correspondences (`is-segal` ↔ Segal space, `is-rezk` ↔ Complete Segal space, `is-final`, `is-covariant`, pointwise Kan extensions) so synthetic proofs verified by `RzkCore` yield analytic theorems in CSS and (via Track 00 Joyal–Tierney comparison) in Mathlib Quasicategories.

### Source-to-model boundary

| Boundary | Pinned evidence | Required for source-to-model coverage |
|---|---|---|
| Source and MPL | Historical evidence from Rzk v0.11.4 (`fbd8b267`), `rzk-1`, and the separately pinned organizational sHoTT corpus at `76c5b0c`. The supplied-instance checker validates fixed level assignments, exact schema arguments and raw object scope. The ordered environment checks earlier references and reports the transitive assumptions in certified proof and conversion dependencies. | Bind each new-language claim and its elaboration to the checked instance and its certified footprint. Historical runs establish no compatibility requirement. |
| Bounded core | Structural scope and substitution, finite level batches, tope certificates, and checked initial universe and variable rules. | Complete typed rules and checked conversion and coercions. Include levels from all premises and dependencies. |
| Model and extensions | CCTT contracts, sections with split substitution, a finite hierarchy of selected ordinal classifiers at explicit cardinal gaps, and the initial model's guarded point comparison under `ProductComparison.pointEq`. The language profile also records data and path constructors, patterns, locks, and the auxiliary interval. | Construct a model with the rules and stability laws for each admitted feature. Record all assumptions and coverage gaps. |

For named locals, transparent nullary imports and dependent applications, the source checker reconstructs the declared type and body in a fixed typed prefix. It checks the qualified key, level assignment, ordered occurrences and exact judgment against an independent derivation. The application witness uses cumulative membership. The bounded variable example also rejects a fabricated higher kind for a real term import. [#698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/698) tracks file and parsing provenance. General schema elaboration and executable application certificates remain open. [rzk-lean-core#36](https://github.com/higher-category-formalization/rzk-lean-core/pull/36)

The pinned release parser and Git adapter supply separate inputs for the formalizations project with vendored sHoTT (243 modules) and organizational sHoTT (33 modules). Lean checks the ordered import digests, scopes, generated slots and absence of reported holes. It links an open application fragment to the bounded replay above. Parsing, hashing, annotation elaboration and section generalization remain external or open. [rzk-lean-core#38](https://github.com/higher-category-formalization/rzk-lean-core/pull/38)

For BR-1, `run_sound` connects executable replay to the prepared judgments and their checked support, including conversion lookups. At valuation `[0]` and height three, all 37 declarations of the pinned constant-final-object slice replay with no external assumptions. The final theorem takes FunExt explicitly. Source capture, finite elaboration including consultation completeness, and CLI decoding remain trusted. Concrete interpretation and analytic transport remain open. [#697](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/697) · [rzk-lean-core#52](https://github.com/higher-category-formalization/rzk-lean-core/pull/52)

定値関手の終対象に関する例では、宇宙レベルの評価 `[0]`、高さ 3 で 37 宣言すべての導出と変換時の参照を検査した。FunExt は定理の引数に残る。ソースの取得、参照の網羅性を含む有限の精緻化、入力の復号を信頼する。具体的モデルでの解釈と解析側への移送は未解決である。

Ordinary certificate replay now discharges earlier proof and conversion dependencies at each declaration’s own valuation and height. Allowed external assumptions still require derivations. A checked ordinary prefix constrains the names of generated point declarations used by subsequent modal matches. The modal checker tests finite formation levels under the actual locks, including intermediate expressions, and checks splits relative to explicit local hypotheses. General interaction between the fragments remains open in [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705). [Core #55](https://github.com/higher-category-formalization/rzk-lean-core/pull/55) · [Core #56](https://github.com/higher-category-formalization/rzk-lean-core/pull/56)

通常の証明書では、宣言ごとの宇宙レベル評価と高さで証明・変換の依存を検査する。外部仮定には別途導出が必要である。モダリティ付きの照合では、既存の宣言と生成名の衝突を防ぎ、中間式の型の形成に必要な高さと、局所仮定の下での被覆・重なりを検査する。断片をまたぐ一般の規則は未解決である。

[Core #57](https://github.com/higher-category-formalization/rzk-lean-core/pull/57) checks local splits with mixed interval comparisons. It tests coverage, both branch domains and overlap at the enclosing lock and at a vertex with multiple Boolean factors. Directed coordinates form a chain. Flat binders supply an endpoint choice. Local sharp hypotheses are weakened to truth in a separate pass. This conservative check assumes resolved terms and explicit local equations. Full coverage remains open in [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705).

混合区間の比較を含む分岐では、被覆、各枝の適用条件、重なりでの等式を検査する。1頂点に複数のブール成分を許し、有向区間の全順序と flat 変数の端点条件を区別する。局所的に導入した sharp 仮定を真に弱めても各条件が成立することを確認する。項の解決と局所等式の明示を前提とし、全規則の検証は残る。

[Core #60](https://github.com/higher-category-formalization/rzk-lean-core/pull/60) checks those mixed splits alongside generated declarations, matches and comparisons. It recovers the same ordinary history and the same lowered command result. The order of generated lookups includes repetitions. Even when two source formulas produce the same guard, each must pass its own sort, access and uniformity checks.

混合区間の分岐を、生成される宣言、パターン照合、比較とともに検査する。検査結果から通常宣言の履歴と変換後のコマンド列の結果を復元でき、生成名の参照順と重複も保存される。同じガードに変換される式でも、元の式ごとに区間の種別、変数へのアクセス、一様性を検査する。

[Core #58](https://github.com/higher-category-formalization/rzk-lean-core/pull/58) checks formation of a specialized path computation type. Both method images must agree with the corresponding section applications by typed conversion. This formation rule supplies no inhabitant of that type. [Core #59](https://github.com/higher-category-formalization/rzk-lean-core/pull/59) derives guarded beta at a realized Shape point. Recursion requires the generic family to be the weakening of a checked ambient type. Both checks use local presentations fresh for the earlier ordinary names. Neither installs a global family.

パスの計算則について、両端のメソッドの像と切断の適用結果を型付き変換で比較し、計算則の型形成までを検証する。この型形成規則自体は証明項を与えない。Shape の点での計算はガード付きのベータ則から導く。再帰では、変数を追加する前の型を弱化したものと型族が一致することも検査する。どちらも先行する通常宣言と名前が衝突しない局所的な表示を使う。この二つの規則自体は大域的な宣言を登録しない。

[Core #61](https://github.com/higher-category-formalization/rzk-lean-core/pull/61) reconstructs dependent projections from one checked scrutinee. Its unit and tuple patterns require the corresponding type structure even when unused. [Core #62](https://github.com/higher-category-formalization/rzk-lean-core/pull/62) compiles nonempty ordinary recOR lists to binary cases. Checking each first branch against the remaining case on their overlap gives computation at any active arm and agreement of every pair on its intersection. Each source guard needs a closed witness in the supplied context unless that context is contradictory. Later refinements can exclude previously checked siblings.

依存対の第2射影の型には、検査済みの組の第1射影を代入する。使わない単位型や組のパターンにも型の構造を要求する。通常の recOR は空でない分岐列を二分岐に変換し、各段階で先頭の枝と残りの分岐を共通部分で比較する。これにより、有効な任意の枝での計算と任意の2枝の共通部分での一致が従う。元の文脈が矛盾していなければ、各ガードと元の仮定を満たす閉じた代入も検査する。後で仮定を追加した結果、他の枝が使えなくなることは許す。

[Core #63](https://github.com/higher-category-formalization/rzk-lean-core/pull/63) derives the compiled comparisons from the individual pairwise equations. A finite nonempty family of prescriptions gives one restriction on their union. Forming the type or computing an existing section at an active face allows disjoint siblings. Checking a fresh section requires each prescription to meet the supplied site unless that site is contradictory.

[Core #63](https://github.com/higher-category-formalization/rzk-lean-core/pull/63) では各対の等式から二分岐で必要な等式を導く。空でない有限個の境界条件を、それらの和集合上の一つの制限にまとめる。型の形成と既存の切断の計算では、文脈と交わらない別の面があってもよい。新しい切断の検査では、文脈が矛盾していない限り各面がその文脈と交わることを確認する。

[Core #64](https://github.com/higher-category-formalization/rzk-lean-core/pull/64) checks a recOR against a finite restriction. Each branch and prescription pair needs either an equation on the intersection with admission there or a proof of empty intersection. The result retains the full restriction. A common syntactic branch value with ambient typing computes on the joint cover before choosing any guard.

有限個の境界条件を持つ型で recOR を検査する。枝と境界条件の各対について、共通部分での等式とそこでの面の受理証拠、または共通部分が空である証明を求める。結果の型には元の境界条件をすべて残す。全枝の値が構文上同じで元の文脈でも型がつくときは、どの枝が有効かを決める前にその値へ計算できる。

[Core #65](https://github.com/higher-category-formalization/rzk-lean-core/pull/65) compares two finite restrictions at the same underlying type. The source must cover the target prescriptions and agree on every overlap to use a section via an explicit cast. Invariant equality also requires coverage in the other direction.

同じ型に付けた二つの有限な境界指定を比較する。元の指定が移行先の指定を覆い、各共通部分で値が一致すれば、明示的な型変換を通して元の切断を使える。型の等しさを導くときには逆方向の被覆も検査する。

[Core #66](https://github.com/higher-category-formalization/rzk-lean-core/pull/66) checks explicit transformations through ordinary dependent functions and pairs. For functions it transforms an argument of the target domain to one of the source domain and evaluates the source family there. For pairs the new second component uses the transformed first component. The result types the generated term. Erasure of the transformations remains open.

通常の依存関数では、移行先の引数を元の定義域の項に変換し、その値を元の結果の型に代入する。依存対では、変換後の第1成分を使って新しい第2成分の型を検査する。証明したのは変換で生成した項の型付けであり、変換を消去したときの意味の保存は未解決である。

[Core #67](https://github.com/higher-category-formalization/rzk-lean-core/pull/67) checks an explicit transformation between shape functions. Under the target guard, the source function must accept the same fresh cube variable. The comparison of the two result types uses that guard too. Two local tests require the corrected upstream rule at `575d595` and fail on v0.11.4.

図形を定義域とする関数の変換では、移行先の条件の下で、新しいキューブ変数を元の関数にも渡せることを検査する。結果の型の比較にも同じ条件を使う。局所的な条件に依存するテスト2件は上流の修正版 `575d595` では通り、v0.11.4 では失敗する。

[Core #69](https://github.com/higher-category-formalization/rzk-lean-core/pull/69) checks a resolved Shape match at a supplied point. The family and method must refer to the exact earlier instances under the generic guard. Typing records both as proof dependencies. Point computation records both as conversion dependencies. Matching a neutral subject remains open.

図形の点を指定した場合、分岐に書かれた型族とメソッドを、一般の点の条件の下で先に検査した宣言のインスタンスと照合する。型付けでは両方を証明の依存先に、点での計算では変換の依存先に記録する。対象が中立項のままの照合は未解決である。

[Core #70](https://github.com/higher-category-formalization/rzk-lean-core/pull/70) replays an ordinary point match after a closed declaration history. With the resolved instance and typed methods supplied, it checks the generated eliminator and reports the selected methods in constructor order. Permuting whole arms of two accepted matches changes neither the report of methods nor the resulting function. Recursive families follow the corrected namespace at 575d595.

型付け済みのメソッドと解決済みのインスタンスを入力に、外部仮定なしで検査した宣言列に続く通常の点構成子の照合を扱う。生成された除去則を検査し、使用したメソッドを構成子の順に報告する。分岐を丸ごと並べ替えた両方の照合が通れば、メソッドの列と得られる関数は変わらない。再帰的な族の生成名は修正版 575d595 に従う。

[Core #71](https://github.com/higher-category-formalization/rzk-lean-core/pull/71) compares dependent applications at invariantly equal functions and arguments. It checks equality of the right fiber with the left at one classifier. When the fibers differ syntactically, the left fiber must support transport without changing the term. The two substitution lemmas and the fundamental lemma hold with the existing model laws.

依存関数の適用を比較する際、関数同士と引数同士の等しさに加えて、右の結果型から左の結果型への等しさを共通の宇宙で検査する。結果型が構文上異なる場合には、項を変更せず左の型に移せることも要求する。通常の項とキューブの代入および基本補題を、モデルへの仮定を増やさずに証明した。

[Core #72](https://github.com/higher-category-formalization/rzk-lean-core/pull/72) compares first and second projections of equal terms at the same dependent sum. For second projections the right fiber must equal the left at a common classifier. Changing fibers requires a permitted target for unchanged-term transport.

同じ依存和で等しい項の第1射影と第2射影を比較できる。第2射影では、右のファイバーと左のファイバーの等しさを同じ宇宙で確認する。ファイバーを変更するには、項を変えずに移せる型であることが必要になる。

[Core #73](https://github.com/higher-category-formalization/rzk-lean-core/pull/73) checks both written pairs at one sum and compares their second components in the left fiber. Both projections now support unchanged-term transport. In particular, the checker can compare second projections when a pair consists of a type and an element of that type. A proof at the wrong fiber still fails.

同じ依存和に属する二つの組について、各組の型を確認し、第2成分同士を左のファイバーで比較する。第1射影と第2射影のどちらを先頭とする型にも項を変えずに移せるので、型とその要素からなる組の第2射影も比較できる。右のファイバーだけで成り立つ等式を左のファイバーで使うことはできない。

[Core #74](https://github.com/higher-category-formalization/rzk-lean-core/pull/74) proves that any product with a universe as its domain or codomain can inhabit only a strictly higher universe. This rules out closed certificates at the same level for both Hurkens arguments, the predicate type and the quantified type itself. The positive controls raise the outer domain or instantiate the quantified function at Unit. In the identity example both types form and the last endpoint requires equality of codes. A checked forgetful map fails there. These checks work on resolved terms.

定義域または値域が宇宙である依存関数型は、それより真に高い宇宙にしか属せない。このため Hurkens の構成で、述語型も量化された型自身も同じレベルの引数としては検査を通らない。外側の定義域のレベルを上げる場合と Unit への適用は通る。等式型の例では両方の型が形成できても、最後の端点で必要なコードの等しさを一方向の忘却写像で代用することはできない。これらは解決済みの項に対する検査である。

[Core #75](https://github.com/higher-category-formalization/rzk-lean-core/pull/75) checks ordinary and modal point matches against a shared declaration prefix. Uses at the same slot of this prefix resolve to the same family. The ordinary match checks its full signature and generated entry. It reports methods in constructor order and computes with the child results in indexed induction. The typed parameters, scrutinee, motive and method implementations are local inputs. Removing ordinary matches preserves the locked derivation, ordered modal lookups, mixed splits and ordinary dependency reports. The point checker itself has no indexed modal motives.

通常のパターン照合とモーダルな照合で宣言履歴を共有し、同じ時点の同じ位置から同じ型族を参照することを証明した。通常の照合ではシグネチャ全体と生成された除去規則を検査し、コンストラクタ順にメソッドを記録する。添字付き帰納法では各子の計算結果を使う。型付きのパラメータ、照合対象、動機、メソッドの実装はローカルな入力である。通常の照合を取り除いても、ロック付き導出、モーダルな参照順、混合区間の分岐と通常宣言の依存記録が保たれる。点の検査器自体は添字付きのモーダルな動機を扱わない。

[Core #76](https://github.com/higher-category-formalization/rzk-lean-core/pull/76) adds ordered checks for a closed nonrecursive family with one constructor and directed interval fields. Installation fixes the field modalities. Under an opposite match a plain consumer can access the opposite field. A flat match exposes both fields to a flat consumer. Cube and point slots are distinct but share reserved names, including sharp eliminators at the corrected Rzk pin. Cube lookups retain their slot, source, mode and order separately from the point projection.

非再帰的で閉じた型族について、コンストラクタが一つで各フィールドが有向区間に属する場合の検査を追加した。各フィールドのモダリティは登録時に決まる。逆向きの照合では通常の関数が逆向きのフィールドを利用でき、flat の照合では flat の関数が両方を利用できる。点とキューブは別々に位置を数えるが、修正版 Rzk の sharp 除去規則を含め、名前の重複を共通に検査する。キューブの参照は位置、宣言元、モダリティと順序を個別に記録する。

[Core #77](https://github.com/higher-category-formalization/rzk-lean-core/pull/77) checks a fixed parameter instance with one small index and one nullary constructor. The modal motive binds the index and subject. Substitution gives the method type at the constructor and the result type at the actual input. Indexed slots count only indexed declarations and record each lookup with its source, mode and argument in order. Constructor computation in the free one-point family assumes a local interpretation preserving the constructor and motive substitution. General lock semantics and arbitrary parameter instantiation remain open.

パラメータを固定し、小さい型の添字を一つ、引数のないコンストラクタを一つ持つ型族を検査する。モーダルな動機は添字と照合対象を束縛する。代入により、コンストラクタでのメソッドの型と実際の入力での結果型が得られる。添字付き宣言だけで位置を数え、各参照の宣言元、モダリティと引数を順に記録する。自由な一点型族での計算則は、コンストラクタと動機への代入を保つ局所的な解釈を仮定する。一般のロックの意味論と任意のパラメータの具体化は未解決である。

[Core #78](https://github.com/higher-category-formalization/rzk-lean-core/pull/78) compares reflexivity proofs and based identity eliminations by invariant conversion. Both results must type at the left result type. For a fixed carrier, base and motive the checker compares methods at reflexivity, endpoints in the carrier and paths at the left endpoint. Ordinary and cube substitution preserve these judgments. The existing evaluation equations suffice for soundness. The test with a motive depending on both binders retains all five conversion references in order.

反射律の証明と基点を固定した恒等型の除去を、不変な型変換のもとで比較する。両辺に左辺の結果型での型付けを要求する。台となる型、基点と動機を固定し、メソッドは反射律での型、終点は台となる型、経路は左辺の終点での型で比較する。通常の代入とキューブ代入はこれらの判断を保ち、既存の評価の等式から健全性が従う。二つの束縛変数に依存する動機の例で、変換に使った五つの参照が順序どおり残ることを検査した。

[Core #79](https://github.com/higher-category-formalization/rzk-lean-core/pull/79) installs an unindexed signature with one path and checks each supplied local witness against its specialized computation type. Resolution uses the slot, whole signature, qualified entry and exact equation. The proof trees can use the ordinary context but cannot reference earlier declarations or postulates. Path lookups retain their source, entry and mode in order. Computation is propositional. A general model and a shared interpretation of the heads across uses remain open.

添字なしでパスを一つ持つ宣言を登録し、各利用箇所で具体化した計算則の型に対して、提出された証明項を検査する。宣言の位置、シグネチャ全体、修飾された名前と計算式の一致を要求する。証明木には通常の文脈を使えるが、先行宣言や公理への参照は許さない。宣言元、計算則の名前とモードを参照順に記録する。計算則は命題的な等式である。一般モデルと利用箇所をまたいだ記号の解釈の統一は未解決である。

[Core #80](https://github.com/higher-category-formalization/rzk-lean-core/pull/80) fixes the owner, context, cube and guard of a single Shape declaration. Ordinary matches at a supplied point resolve the family and method against their earlier generic judgments. Every finite level value and the height must agree. The checker uses zero outside the declared level arity, as for ordinary schema instances. Application records both references as proof dependencies and computation records both as conversion dependencies, in order. The ordinary history discharges these premises. Modal names are reserved according to the corrected pin, while modal uses at guarded points remain open.

Shape の宣言を一つ登録し、宣言元、文脈、キューブとガードを固定する。指定した点での通常の照合では、型族とメソッドを先行する一般の判断に照らして検査する。すべての宇宙レベルの値と高さが一致する必要があり、宣言した範囲外の値は通常のスキーマの具体化と同様にゼロとする。型族とメソッドの参照をこの順番で、適用時は証明の依存先、計算時は変換の依存先として記録する。これらの前提は通常の宣言履歴から導く。モーダルな除去規則の名前は修正版に合わせて予約するが、ガード付きの点でのモーダルな照合は未対応である。

[Core #81](https://github.com/higher-category-formalization/rzk-lean-core/pull/81) checks explicit modal conversion traces, including intermediate terms and discarded arguments. Two terms can compute to a common reduct, including under a shared lambda or modal let binder. Congruence checks substitution into a typed body at the binder lock. Both results must have the same syntactic type. The underlying comparison respects admissible substitution. A substituted trace needs a fresh height check. The ordered checker retains this evidence separately from the projection to head steps.

モーダルな変換の各段階で、中間項と計算時に消える引数も検査する。同じ束縛条件を持つラムダ式やモーダルな let の本体でも、両辺が共通の項に簡約されることを確認できる。合同性の検査では束縛変数のロックに従って型付きの本体へ代入する。両辺の型は構文上一致する必要がある。比較の判断は許容される代入で保たれるが、代入後の高さは再検査する。順序付き検査器はこの証拠を一段の簡約への射影とは別に保持する。

[Core #82](https://github.com/higher-category-formalization/rzk-lean-core/pull/82) checks explicit modal type annotations and mixed splits with a converted result type. Each branch supplies its own Boolean point satisfying the premise and face. The two terms must agree throughout the locked context at their shared synthesized type. The checker separately compares that type to the requested one at a fixed classifier. Ordered replay retains the original terms and traces. The guard projection alone uses the left representative on both faces. Contradictory premises and agreement valid only on the overlap remain outside this rule.

モーダルな型注釈と、結果型の変換を伴う混合区間の分岐を検査する。各分岐には前提とその面の条件を同時に満たすブール値の割り当てが必要で、分岐ごとに異なる割り当てを使える。両項は共通の推論型のもとでロックされた文脈全体で一致する必要がある。その型と指定された型は同一の宇宙レベルで別に比較する。順序付き検査は元の両項と変換の証拠を保持し、面の条件を調べる射影だけが左の項を両面で使う。矛盾した前提と重なりでのみ成立する一致はこの規則の対象外である。

[Core #83](https://github.com/higher-category-formalization/rzk-lean-core/pull/83) checks ordinary dependent sum η. The checker forms the domain and family and checks the member before reconstructing both projections from that same term. Repeated conversion dependencies remain in order. The initial soundness theorem now requires `ProductComparison.sigma` for actual members over a bounded admissible family. Projection β alone permits distinct members with identical projections. Realization in the Reedy model remains open in #703.

通常の依存和の η 則では、定義域とその上の型族が整形式であることを確認し、型検査した同じ項から両方の射影を取って対を復元する。変換に使った宣言の重複と順序も保持する。射影の β 則だけでは射影が等しい別の要素が存在し得るため、初期健全性定理には、有界な許容型族の依存和の要素に対する復元則 `ProductComparison.sigma` を追加した。Reedy モデルでの実現は #703 に残る。

[Core #84](https://github.com/higher-category-formalization/rzk-lean-core/pull/84) maps the 17 profile rows in #682 and the separate options entry to the pinned grammar. The [audit](https://github.com/higher-category-formalization/rzk-lean-core/blob/main/tests/soundness/README.md#checking-the-pinned-profile) checks 122 primary productions and 47 aliases, representative Lean declaration kinds and registered controls. The paired matrix checks first diagnostics separately. The release fails early on unsupported sharp matching in the generated-name fixtures. Only the corrected pin tests the collisions. The inventory records gaps in source correspondence and models.

#682 の17項目とオプションを固定版の文法に対応付けた。文法規則122件と別名47件、代表的な Lean 宣言の種類と検証例の登録を確認する。最初のエラーの内容と位置は別に実行して照合する。生成名の検証例では、旧版は未対応の sharp 照合で先に止まり、修正版だけが名前の衝突を検査する。原文との対応やモデルに残る課題も記録している。

[Core #85](https://github.com/higher-category-formalization/rzk-lean-core/pull/85) checks the equation that opens a modal box and immediately returns its contents in the same mode. It requires a right adjoint mode (identity, opposite or sharp), the exact weakened constant motive and both typed endpoints. The scrutinee must be available at the outer lock and in the ambient context. For a flat variable the two endpoints can typecheck separately while this η comparison fails. Substitution preserves the unbounded comparison. The checker audits the height of substituted arguments again.

モーダルな箱を開き、取り出した値を同じモードで包み直す η 則を検査する。右随伴をなす恒等・反対・sharp の各モードに限り、弱化した定数動機と両端の型を確認する。対象の項は外側のロックの下と元の文脈の両方で利用できる必要がある。flat では両端を個別に型検査できても、変数に対するこの η 則は成立しない。高さ制限を外した比較は代入で保たれ、検査器は代入後の引数の高さを改めて調べる。

[Core #86](https://github.com/higher-category-formalization/rzk-lean-core/pull/86) checks the use of an ascribed argument by a function. The synthesized type, explicit annotation and inferred domain are compared in two steps under the argument lock. A dependent result must equal the substituted codomain and form independently at its original level. The derived application judgment respects admissible substitution. The ordered checker records the original evidence. Raw synthesis still requires exact domains.

型注釈を付けた引数を関数に渡す際、引数のロックの下で推論型から注釈へ、続いて注釈から関数の定義域へと二段階で比較する。依存する結果型は余域へ引数を代入した式と一致し、元のレベルで独立に整形式である必要がある。導出した適用判断は許容される代入で保たれ、順序付き検査は元の証拠を保持する。基礎の型推論では引き続き定義域の厳密な一致を要求する。

[Core #87](https://github.com/higher-category-formalization/rzk-lean-core/pull/87) compares open codomains of ordinary dependent functions and pairs in the extended context. The mode and domain must be identical and both bodies must have the same universe level. Typed comparison is stable under admissible substitution. Bounded replay checks the locked domain, both endpoints and the inner trace. Transport across a change of domain remains open.

通常の依存関数と依存対について、拡張した文脈で余域を比較する。束縛モードと定義域が同一で、両方の余域が同じ宇宙レベルに属することを要求する。型付きの比較は許容される代入で保たれ、有界検査ではロック下の定義域、両端、内部の比較証跡を確認する。定義域を変えた場合の移送は未対応。

[Core #88](https://github.com/higher-category-formalization/rzk-lean-core/pull/88) checks nonempty finite mixed covers. Each arm has a point meeting its face and the premise, a domain proof throughout that restriction, and a bounded comparison with a common representative under the lock. The original ordered evidence retains the arms. Coverage is checked under the lock, at vertices and with local assumptions. This sufficient condition excludes comparisons valid only on overlaps.

混合区間上の空でない有限被覆を検査する。各枝には前提と面の両方を満たす点、その制限全体での定義域の証明、ロック下での共通の代表項との有界な比較が必要となる。順序付き検査は元の各枝の証拠を保持し、ロック下、頂点、局所仮定の各場合に被覆を確認する。重なりの上だけで成立する比較には未対応。

[Core #89](https://github.com/higher-category-formalization/rzk-lean-core/pull/89) checks uniqueness in the unit cube and both projection computations and reconstruction for products of directed cubes. The whole pair must be sorted, including coordinates discarded during a comparison. The certificates survive cube substitution and are valid at every point of the directed interval model. The pinned solver still need not derive projection congruence from an assumed equality.

単位キューブの一意性、直積の二つの射影の計算と対の再構成を検査する。比較中に捨てる成分も含めて対全体のソートを確認する。証明書はキューブの代入で保たれ、有向区間のモデルの各点で妥当となる。仮定した等式の射影に関する合同性は、固定版のソルバーでは導出できない場合がある。

[Core #90](https://github.com/higher-category-formalization/rzk-lean-core/pull/90) reserves the common point and eliminator names once for a nonempty family of paths after the point constructors. A joint check requires an exact computation and a supplied witness for each path under the same local interpretation. It expands to an ordered declaration and the exact path lookups when other namespaces are fresh. This proves specialized laws only. Arbitrary uses can still instantiate the declaration differently.

点構成子の後に空でないパスの族を宣言するとき、共通の点と除去子の名前を一度だけ確保する。一括検査では、同じ局所解釈の下で各パスに対応する正確な計算則とその証人を要求する。他の名前空間と衝突しなければ、順序付きの宣言と各パスの参照列が得られる。証明の対象は特殊化した計算則で、個々の使用では異なる解釈も選べる。

[Core #91](https://github.com/higher-category-formalization/rzk-lean-core/pull/91) checks identity types, reflexivity and dependent J under modal locks. The motive binds an endpoint and its path. Admissible substitution instantiates both together. Computation requires reflexivity at the exact carrier and point. The height audit revisits the path even when the result ignores it. General implicit conversion and a modal model remain open.

モダリティのロック下で同一視型、反射律、依存する J を検査する。動機は終点とそこへのパスを束縛し、許容される代入は両者を同時に具体化する。計算には型と点が厳密に一致する反射律を要求する。結果でパスを使わない場合も高さの検査に含める。一般の暗黙の変換とモーダルモデルは未完。

[Core #92](https://github.com/higher-category-formalization/rzk-lean-core/pull/92) checks ordinary dependent pair projections inside modal contexts. The second type uses the actual first projection. First projection computation converts the stored and projected fibers in both directions. Raw second projection computation requires exact agreement of the two types. Both projections from nonidentity Σ binders remain excluded in this fragment even when accepted by the pins.

モダリティ付きの文脈で通常の依存対の射影を検査する。第2射影の型には実際の第1射影を代入する。第1射影の計算により格納した成分の型と射影の型を双方向に変換できる。第2射影の直接の計算には型の厳密な一致を要求する。固定版で受理される場合でも、恒等以外のモードで束縛した Σ からの射影はこの断片では扱わない。

[Core #93](https://github.com/higher-category-formalization/rzk-lean-core/pull/93) checks the original faces of a binary ordered split. Each face needs a point in the premise, unless the premise is provably contradictory after forgetting local sharp assumptions. The two points can differ. The guard projection alone still permits empty faces in synthetic covers. General contradiction search remains open.

順序付きの二分岐では、それぞれの面が前提と交わる点を検査する。両者は別の点でもよい。局所的な sharp 仮定を除いても前提が矛盾すると証明できる場合は、点を要求しない。被覆だけを検査する内部の規則では空の面も許す。一般の矛盾探索は未完。

[Core #94](https://github.com/higher-category-formalization/rzk-lean-core/pull/94) checks empty elimination under locks. A local sharp hypothesis remains hidden. An outer sharp contradiction can contribute after the appropriate lock. Structural proofs of bottom or direct endpoint clashes rule out points of mixed interval models and nonempty Boolean probes. The target must still be well formed at the declared height. If a hidden bottom precedes a visible clash, Lean follows the corrected pin. The release drops that clash. A model of modal terms remains open.

ロック下での空の除去を検査する。局所的な sharp 仮定は見えないままだが、外側の sharp 付きの矛盾は適切なロックの下で使える。偽または異なる端点の等式から、混合区間モデルの点と空でないブール値のプローブでの矛盾を証明する。結果型には指定した高さでの型形成を要求する。見えない偽が先に来ると旧版は後続の端点の矛盾を見落とすが、Lean は修正版に従う。モーダルな項のモデルは未完。

[Core #95](https://github.com/higher-category-formalization/rzk-lean-core/pull/95) adds explicit η traces for Unit, functions and ordinary dependent pairs under locks. Function expansion lifts the original function under a fresh binder with the same parameter mode. The pair must use both projections of the same term. Admissible substitution preserves the typed equation. Bounded replay checks the height of both endpoints again. One-step comparison is unchanged.

ロック下の単位型、関数型、通常の依存対に明示的な η 変換を追加。関数の展開では、引数のモードを保った新しい束縛子の下に元の関数を移す。対を復元する両方の射影は同じ項から取る。許容される代入で型付きの等式は保たれ、有限の高さでの再検査では両端点を調べ直す。1段の比較規則は変更していない。

[Core #96](https://github.com/higher-category-formalization/rzk-lean-core/pull/96) allows different terms at the two endpoints of a flat coordinate in either interval. The two arms must check at the same target under the lock. Every nonempty probe satisfying the vertex conditions selects exactly one typed arm. Both arms have singleton witnesses. The rule generates the faces from a single slot and assumes no further restriction.

どちらの区間でも、flat 座標の両端点で異なる項を返せる。両枝にロック下で同じ型を要求する。頂点の条件を満たす空でないプローブでは、型検査を通った枝がただ一つ選ばれる。各枝が成立する一点の証人もある。両面は同じ一つの座標から生成し、追加の制約は扱わない。

[Core #97](https://github.com/higher-category-formalization/rzk-lean-core/pull/97) checks dependent second projection computation at a common ascribed type. The right endpoint must be the stored field. A first projection step converts the fibers. A type conversion can transport an existing equation, and all intermediate expressions must fit the declared height. Raw comparison is unchanged.

共通の型を指定し、依存対の第2射影の計算を検査する。右辺には格納された成分そのものを要求する。第1射影の計算で両者の型を変換する。既存の等式を別の型へ移すときも中間の式を含めて高さを検査する。直接の比較規則は変更していない。

[Core #98](https://github.com/higher-category-formalization/rzk-lean-core/pull/98) instantiates earlier ordinary open definitions under locks. Lookup checks the exact judgment, qualified key, valuation and height. The argument checks produce an admissible dependent substitution. Ordered replay retains repeated uses and gives both the ordinary derivation and the bounded locked typing. Introducing the enclosing box requires one more classifier check. Extracting the open definition from source remains separate.

先行する通常の開いた定義をロック下で具体化する。判断、修飾されたキー、レベル評価、高さの一致を調べ、引数の検査から許容される依存代入を構成する。繰り返しの参照を順に記録し、元の導出とロック下での高さ付きの型付けを得る。外側の箱の導入にはその型の分類子も検査する必要がある。ソースから開いた定義を取り出す処理は別に残る。

[Core #99](https://github.com/higher-category-formalization/rzk-lean-core/pull/99) tests relative Reedy fibrancy and strict fiber bounds on the pullbacks of a fixed projection to bisimplices. For κ ≤ μ in the universe of the cells, charts label each small fiber by an initial interval in the ordinal of μ. A classifying map recovers the cuts and graphs exactly. An existing cartesian extension over a mono admits charts preserving that map on the old base. The display extension used by the chart construction is supplied below.

固定した射影の相対 Reedy 条件とファイバーの大きさの上限を、各双単体への引き戻しで判定する。セルと同じ宇宙で κ ≤ μ とし、小さなファイバーに μ の順序数の始切片を使って座標を与える。分類写像から切断点と作用のグラフを復元できる。モノ射に沿う束の延長と引き戻し正方形が既にあれば、元の分類写像を保って座標を延長できる。束自体の延長は後述の生成射に沿う構成によって得られる。

[Core #100](https://github.com/higher-category-formalization/rzk-lean-core/pull/100) assembles local realizations into a small relative Reedy display. Maps into the codes correspond bijectively to realizable tables and decoding commutes with substitution. Decoding the identity gives a generic projection with an actual pullback for every charted display. For κ ≤ μ the code object is Reedy fibrant exactly when small displays extend with prescribed restriction across the exterior boundary–horn generators. The generator theorem below supplies the extension property at infinite κ.

各双単体の実現を貼り合わせて小さな相対 Reedy ファイブレーションを構成する。分類写像と実現可能な表は一対一に対応し、復号は代入と可換である。恒等写像を復号すると、座標付きの各束を引き戻しとして得られる汎用の射影になる。κ ≤ μ のとき、コードの空間が Reedy ファイブラントになる必要十分条件は、境界と角の外部プッシュアウト積に沿って、指定された制限を保ちながら小さな束を延長できることである。後述の生成射に沿う定理で、無限基数 κ に対する延長が得られる。

[Core #101](https://github.com/higher-category-formalization/rzk-lean-core/pull/101) lifts codes at a common ambient bound μ while preserving the decoded table. The generic projections form a pullback. For infinite κ the number of codes in each bidegree is at most 2^κ, independently of μ. Given 2^κ < ν ≤ μ and the display extension property at κ, the lower classifier has a code at ν. Choosing its charts once gives the same decoded table at all such higher levels. The cardinal estimate does not use the extension property.

共通の上限 μ を固定してコードを持ち上げると、復号した表は変わらず、汎用の射影は引き戻し正方形をなす。無限基数 κ に対し各双次数のコード数は μ によらず 2^κ 以下である。2^κ < ν ≤ μ と κ での束の延長条件を仮定すると、下位の分類空間を ν で分類できる。座標を一度だけ選ぶことで、どの上位レベルで復号しても同じ表を得る。濃度の評価には延長条件を使わない。

[Core #102](https://github.com/higher-category-formalization/rzk-lean-core/pull/102) constructs a finite stack of universes on the split category of selected ordinal tables. Codes are actual sections. Given an extension property at each infinite level κ, with 2^κ strictly below every later level and the ambient bound, the construction supplies DecodedUniverses for any shape and restriction layer on that category. The height-two test assumes the two extension properties. It lifts a singleton code, decodes the lower universe after substitution and rules out a successor above the top. The construction below supplies the extensions. The concrete shape layer is still required.

選んだ順序数の表による分裂内包圏で、実際の切断をコードとする有限の宇宙階層を構成する。各レベルの無限基数 κ で束の延長条件を仮定し、2^κ が後続の各レベルと共通の上限を厳密に下回るとする。この圏に形状と制限の構造を与えれば DecodedUniverses が得られる。高さ2のテストでは両レベルで延長条件を仮定し、1点の族のコードを持ち上げ、代入後に下位宇宙を復号し、最上位に後続がないことを確認した。延長は後述の構成で得られる。具体的な形状と制限の構造は引き続き必要。

**Fibrant classifiers and finite ordinal hierarchies.** For each infinite κ, `extendsSmallReedyDisplays` extends a small relative Reedy display along every exterior boundary–horn generator. The same glued projection has the prescribed pullback along the generator, Reedy lifting and fibers of size strictly less than κ. `ordinalCodes_fibrant` additionally uses κ ≤ μ in the universe of the cells. This is the generator case of the extension problem related to Shulman, Lemma 6.3. [Extension and fibrancy](https://github.com/higher-category-formalization/rzk-lean-core/blob/3e58075d3cd58c89d09210bca4b8794f62fb3067/Bridge/RzkBridge/GeneratorExtension.lean#L39-L68) · [Core #116 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/116#issuecomment-7672416635)

**Historical matching-object diagnostic.** At the earlier Core pin, #1083 isolated the degreewise input for the exterior boundary–horn generators. Nonsurjective horizontal indices contribute unchanged simplex components, and surjective indices contribute the horn components. At horizontal degree zero only the generator with horizontal dimension zero needs extension across the horn. The general degreewise step asks for extension of a κ-small Kan fibration along a horn pulled back along a κ-small Kan fibration, recovering the original by a specified pullback. The diagnostic checks conditional latching and size steps, with regular κ for the composite fiber sum. Its vertical reduction assumes an ordinary fibrant small-Kan classifier and pulls back the extended classifying map. The route still requires that classifier, truncated matching and latching hypotheses, and assembly. Extending ordinal charts takes a cartesian display extension as input. Using fibrancy of the Reedy classifier to construct that extension would be circular. [Reviewed #1083 diagnostic](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1083#issuecomment-7666114349) · [Shulman, Lemma 6.3](https://arxiv.org/pdf/1307.6248v2#page=21)

`OrdinalHierarchy.ofBounds` uses ℵ₀ ≤ κᵢ, 2^κᵢ < κⱼ for every i < j, and 2^κᵢ < μ for every i. `standard` takes successive cardinal successors of 2^κ starting from ℵ₀, with the next bound beyond the finite stack as μ. At each level the fibrant generic display classifies each small input by an actual pullback. Selected tables decode strictly under lifting and substitution. The upper section for the lower classifier itself gives a separate pullback over the point. The height-two fixture checks singleton and two-element Boolean displays, generic lifting and substitution, the lower classifier's upper code and the top boundary. `decoded` still requires shape and restriction structure on the same split category. Type-former closure and universe comparison are tracked in [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696) and [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700). The cardinal assumptions here suffice for classification. [Hierarchy](https://github.com/higher-category-formalization/rzk-lean-core/blob/3e58075d3cd58c89d09210bca4b8794f62fb3067/Bridge/RzkBridge/OrdinalHierarchy.lean#L21-L185) · [Height-two fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/3e58075d3cd58c89d09210bca4b8794f62fb3067/Bridge/tests/OrdinalHierarchy.lean#L9-L132) · [Core #117 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/117#issuecomment-7672564358) · [#690 checklist](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690#issuecomment-7672599844)

**Classifier prerequisites after integration.** The direct generator proof and the finite hierarchy in Hub #1262 supply the three #690 classifier, lift and height-two obligations at the stated sizes. The broader matching-object route remains a historical comparison. #696 can use the mounted classifiers and the selected sum and typed boundary results above. It still needs the common shape and restriction structure and the remaining type-former operations, including dependent products and identities. #700 can use the mounted finite prefix and coherent lower-code comparisons. Its ordinary replay inventory covers the audited fragment at the recorded bounds, with conditional validity under the shared interpretation and original support. Sufficient heights and lift compatibility for the remaining rules and proof trees beyond that audited closure are separate obligations. [Mounted classifier evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690#issuecomment-7673394861) · [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700#issuecomment-7675322843)

無限基数 κ に対し、外部境界–ホーン生成射に沿う小さな相対 Reedy ファイブレーションの延長を構成する。同じ射が元の表示を引き戻しで復元し、Reedy 持ち上げとファイバーの κ 未満の上限を満たす。各レベルの無限性、後続レベルと共通の上限に対する 2^κ の狭義不等式から有限階層を得る。高さ 2 の例では、1 点と 2 点の表示について分類・持ち上げ・代入を確認し、下位分類空間を上位の切断で分類する。同じ分裂内包圏での形状・制限の構造、型形成子の閉性と宇宙の比較は別途必要。

**Validity in a literal finite prefix.** Fix a model, the level-variable arity and valuation, and finite heights $n \le K$. `Derivable.raiseHeight` reconstructs each existing kernel rule at $K$, including guarded point congruence with its conditional invariant conversion. `PartialInterpretation.prefix` retains the interpretation functions and comprehension, restricting the decoded stack along `Fin.castLE`. For a judgment derivable at $n$, `PartialInterpretation.valid_prefix_iff` equates validity in this prefix and at $K$. The short derivation supplies the classifier bound used to reflect type formation and invariant type equality. The height-three to height-two example substitutes through a lower-universe code and computes distinct empty and unit fibers. A judgment requiring classifier 2 has tall validity and fails both short validity and short derivability. [Height monotonicity](https://github.com/higher-category-formalization/rzk-lean-core/blob/dc6dc0504b9e3c30985bb64fa43e2dd29d51b82b/RzkCore/Height.lean#L27-L159) · [Prefix validity](https://github.com/higher-category-formalization/rzk-lean-core/blob/dc6dc0504b9e3c30985bb64fa43e2dd29d51b82b/Semantics/HeightComparison.lean#L65-L108) · [Dependent example](https://github.com/higher-category-formalization/rzk-lean-core/blob/dc6dc0504b9e3c30985bb64fa43e2dd29d51b82b/Semantics/Examples/FiniteUniverses.lean#L574-L649)

`OrdinalHierarchy.decoded_prefix` identifies the entire decoded structures over the same ambient $\mu$ and original split identification. The restriction retains the selected lower codes and agrees with decoding, lifting and reindexing of sections, including a lift after substitution. The result transfers existing validity under the short-derivation hypothesis. The submitted declaration inventory and its remaining replay obligation are described below. [Decoded prefix](https://github.com/higher-category-formalization/rzk-lean-core/blob/dc6dc0504b9e3c30985bb64fa43e2dd29d51b82b/Bridge/RzkBridge/HeightComparison.lean#L17-L37) · [Core #120 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/120#issuecomment-7674055068) · [#1274 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1274#issuecomment-7674078158) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

モデル、レベル変数の個数と評価を固定し、高さ $n$ の導出を $K$（$n \le K$）へ持ち上げる。解釈の各関数は共通とし、復号付き宇宙階層を `Fin.castLE` で制限する。高さ $n$ の導出を持つ判断について、両方の解釈での妥当性が同値となる。低い宇宙のコードを使った代入で空型と単位型のファイバーが得られ、高さ 2 では分類子 2 を必要とする判断は妥当にならない。選んだ下位コードと切断の持ち上げ・再添字付けは保存される。

**Height bounds for a checked declaration history.** Given a successful `FullVerify.run`, `HistoryHeight.selected` takes the requested entry and its reported transitive declaration dependencies, including conversion imports. Selection uses full instance keys, and `covers` recovers the actual entry for every reported key. `required_le_iff` gives the least common height that fits the submitted schema, judgment, telescope and argument inventories at their recorded valuations. Each selected ordinary import shares the root valuation and recorded height, so the conservative maximum `recorded` equals the root's recorded height. The inventory bound is at most this recorded bound. [Selection and least bound](https://github.com/higher-category-formalization/rzk-lean-core/blob/b328e2b33c8349fbc7a3f425d792f79a05f6a85d/RzkCore/HistoryHeight.lean#L25-L76) · [Agreement on imports](https://github.com/higher-category-formalization/rzk-lean-core/blob/b328e2b33c8349fbc7a3f425d792f79a05f6a85d/RzkCore/HistoryHeight.lean#L116-L155)

`HistoryHeight.derive` raises the actual derivations to any height at least the recorded bound. The original keys and evidence for authorized external assumptions are retained. `PartialInterpretation.valid_selected_iff` compares existing validity in one taller interpretation and its literal prefix at the recorded height. A coercion with local inventory height two needs height three when its conversion imports a higher classifier. An unrelated instance at height six is excluded. Inlining the comparison reduces the joint submitted inventory to height two while the checked proof still needs height three. The audit below covers the levels appearing in judgments visited by one ordinary replay. [Derivation bound](https://github.com/higher-category-formalization/rzk-lean-core/blob/b328e2b33c8349fbc7a3f425d792f79a05f6a85d/RzkCore/HistoryHeight.lean#L150-L165) · [Conditional validity](https://github.com/higher-category-formalization/rzk-lean-core/blob/b328e2b33c8349fbc7a3f425d792f79a05f6a85d/Semantics/HistoryHeight.lean#L19-L36) · [Import and inline controls](https://github.com/higher-category-formalization/rzk-lean-core/blob/b328e2b33c8349fbc7a3f425d792f79a05f6a85d/tests/full-verify/HistoryHeight.lean#L65-L101) · [Core #122 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/122#issuecomment-7674376141) · [#1284 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1284#issuecomment-7674388642) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

検査に成功した履歴から、元の宣言と、変換で使うものを含む推移的な依存宣言を完全なキーで取り出す。提出時の各レベル一覧に対する最小の高さと、検査済みの導出を持ち上げるのに十分な記録済みの高さを区別する。許可した外部仮定の証拠は元のキーに対応させたまま、後者の高さで導出を得る。同じ高い解釈とその初期部分で妥当性を比較できる。変換をインライン化する例では提出一覧は高さ 2 で足りても、導出は高さ 3 を必要とする。

**Judgment levels visited by ordinary replay.** `FullVerify.LevelTrace.audit` records an ordered traversal after successful replay. `audit_isSome` gives the same success decision, and `exact_replay` recovers the original footprint and visits to the root, planned premises and reference leaves, preserving conversion context and repeated visits. `derive` still uses `Supports` for that footprint, including evidence for authorized external judgments. `allows` proves that every level appearing in a visited judgment is allowed under the original limits. At the supplied valuation, `Report.height_le_iff` gives the least height for the visited judgment levels, and `height_le` bounds it by the recorded height. [Audit and traversal](https://github.com/higher-category-formalization/rzk-lean-core/blob/d9a8d25644c7c00fc5d267a62103646c26d7e44a/RzkCore/LevelTrace.lean#L32-L74) · [Acceptance, support and height](https://github.com/higher-category-formalization/rzk-lean-core/blob/d9a8d25644c7c00fc5d267a62103646c26d7e44a/RzkCore/LevelTrace.lean#L139-L175)

The inline coercion from #1284 now exposes the comparison at level two. The visited judgments require height three, while the lower comparison fits height two. Unit introduction visits judgments mentioning no levels and still requires height one at its local rule. The rule-local guard audit below accounts for that difference. [Coercion controls](https://github.com/higher-category-formalization/rzk-lean-core/blob/d9a8d25644c7c00fc5d267a62103646c26d7e44a/tests/full-verify/LevelTrace.lean#L58-L80) · [Unit guard](https://github.com/higher-category-formalization/rzk-lean-core/blob/d9a8d25644c7c00fc5d267a62103646c26d7e44a/tests/full-verify/LevelTrace.lean#L116-L125) · [Core #123 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/123#issuecomment-7674522192) · [#1290 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1290#issuecomment-7674547909) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

通常の再検査に成功した証明書について、根の判断、規則が指定する前提と参照葉を順に記録し、変換の文脈と重複を保つ。依存関係は元の再検査と同じで、許可した外部判断の導出は引き続き必要となる。訪れた判断に現れるレベルの最小の高さを計算すると、インラインの型変換では高さ 3 が必要になる。一方、単位型の導入では判断にレベルが現れなくても、規則自体が高さ 1 を要求する。下記の規則固有の条件の監査が、この差を扱う。

**Rule-local universe guards.** `LevelTrace.inspect` keeps the successful replay report and appends the current rule-local level checks to those of the visited judgments. `plan_checks` and `Traversal.guard_checks` verify the listed checks for the successful plans. At fixed arity and valuation, `inspect_height_iff` gives the least height satisfying that combined list. For unit introduction the judgment-level minimum is zero and the combined minimum is one. The local Shape and Path fixtures both move from one to two. These minima characterize the listed checks. The audit below assembles these checks across a checked import closure. Acceptance after replanning at a different height remains open in #700. [Guard audit](https://github.com/higher-category-formalization/rzk-lean-core/blob/12068d4b6fce330e85d4b0914053ac43b93f93c9/RzkCore/RuleGuards.lean#L14-L40) · [Least height for listed checks](https://github.com/higher-category-formalization/rzk-lean-core/blob/12068d4b6fce330e85d4b0914053ac43b93f93c9/RzkCore/RuleGuards.lean#L78-L139) · [Unit fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/12068d4b6fce330e85d4b0914053ac43b93f93c9/tests/full-verify/RuleGuards.lean#L15-L33) · [Shape fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/12068d4b6fce330e85d4b0914053ac43b93f93c9/tests/full-verify/Shape.lean#L97-L102) · [Path fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/12068d4b6fce330e85d4b0914053ac43b93f93c9/tests/full-verify/Path.lean#L87-L90) · [Core #124 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/124#issuecomment-7674671491) · [#1293 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1293#issuecomment-7674681980)

`LevelTrace.inspect` は訪れた判断のレベルに、成功した規則が局所的に検査するレベルを加える。両者を合わせた最小の高さは、単位型の導入では 0 から 1 に、形状とパスの例では 1 から 2 になる。選んだ参照先の証明木についても下記の監査でこの検査を集める。別の高さでの再検査には、完全なキーや外部仮定の証拠が必要となる。

**Ordinary proof-tree inventories across a checked import closure.** `ClosureInventory.audit` starts from a successful `FullVerify.run`. `exact_run` aligns each submission, checked entry and replay report at its original prefix in the checker's newest-first order. The schema references contribute their dependencies to the proof ledger in order. The conversion ledger, both assumption lists and repeated uses are preserved. Full keys select the root and its transitive imported rows, including dependencies used only in conversion or schema arguments. `height_checks_iff` bounds the submitted inventory together with the visited judgment levels and listed rule checks of those actual proof trees at the original assignments. This least collected bound lies between the least submitted bound and the recorded bound. [Exact alignment](https://github.com/higher-category-formalization/rzk-lean-core/blob/0e522d2a9c41a3e64510931f8dd8db6603390638/RzkCore/ClosureInventory.lean#L13-L96) · [Closure selection and bounds](https://github.com/higher-category-formalization/rzk-lean-core/blob/0e522d2a9c41a3e64510931f8dd8db6603390638/RzkCore/ClosureInventory.lean#L98-L192)

The imported coercion fixture has submitted, collected and recorded bounds of two, three and four. The higher comparison occurs inside an imported proof, and its exact key still records height four. `ClosureInventory.derive` uses the recorded bound and derivations for the authorized assumptions at their original keys. The named-argument audit below supplies the additional schema telescope checks. Replanning at a different height remains open in #700. [Imported control](https://github.com/higher-category-formalization/rzk-lean-core/blob/0e522d2a9c41a3e64510931f8dd8db6603390638/tests/full-verify/HistoryHeight.lean#L125-L145) · [Derivation with support](https://github.com/higher-category-formalization/rzk-lean-core/blob/0e522d2a9c41a3e64510931f8dd8db6603390638/RzkCore/ClosureInventory.lean#L194-L204) · [Core #125 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/125#issuecomment-7674872154) · [#1303](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1303)

検査済み履歴の各宣言について、元の証明書と先行する宣言列から再検査の記録を得る。完全なキーで推移的に参照先を選び、提出時のレベル、訪れた判断と規則固有の条件を合わせる。変換で使う比較が参照先の証明の内部にある例では、提出一覧の高さが 2、集めた検査の高さが 3、キーに記録した高さが 4 となる。実際の導出には記録済みの高さと元の外部仮定の証拠を使う。名前付きスキーマ引数のテレスコープ内部の検査は下記の監査で加える。

**Level checks for named schema arguments.** For a consumed earlier declaration or authorized external parameter, `CertificateReference.schemaLevels` collects the expected judgment levels and the principal classifiers from the bounded telescope scan. A dependent variable is classified against its own earlier telescope prefix. After original successful checking, `schemaChecks_eq` and `checkSchemaReferences_levels_iff` characterize those context and level tests at candidate limits. `checkSchemaReferences_checks` separately recovers the exact recorded key height. The closure audit appends the schema contributions in reference order after the submitted and proof-tree levels. Its exact proof and conversion ledgers remain tied to the ordinary verifier. [Schema-reference checks](https://github.com/higher-category-formalization/rzk-lean-core/blob/191cd4aad41234ff27e151584daa855166573d4e/RzkCore/Certificate.lean#L259-L365) · [Closure row alignment](https://github.com/higher-category-formalization/rzk-lean-core/blob/191cd4aad41234ff27e151584daa855166573d4e/RzkCore/ClosureInventory.lean#L19-L51)

The unit proof tree alone needs height one. With an authorized unit parameter in `X : U₀` the collected minimum is two, and in `X : U₁` it is three. A reference recorded at height four still needs that exact key when its auxiliary checks fit at three. `ClosureInventory.derive` continues to require the recorded bound and original external derivations. These results cover the auxiliary checks in ordinary replay. Retargeting at another height, other certificate families and interpretation in the concrete model remain open in #700. [Height controls](https://github.com/higher-category-formalization/rzk-lean-core/blob/191cd4aad41234ff27e151584daa855166573d4e/tests/full-verify/SchemaHeight.lean#L54-L75) · [Derivation bound](https://github.com/higher-category-formalization/rzk-lean-core/blob/191cd4aad41234ff27e151584daa855166573d4e/RzkCore/ClosureInventory.lean#L188-L210) · [Core #126 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/126#issuecomment-7675006869) · [#1303 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1303#issuecomment-7675020045) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

名前付きスキーマ引数について、期待する判断のレベルと、有界なテレスコープ検査が読む主分類子を参照順に記録する。依存変数はその宣言より前の部分で分類する。単位元の証明木の高さは 1 で足りるが、外部引数のテレスコープに `X : U₀` があれば 2、`X : U₁` があれば 3 が必要となる。元のキーの高さと外部仮定の導出は引き続き要求される。

**Finite ordinal classifiers for the audited closure.** `ReplayHeight.Closure.bounds` checks each selected row's arity, constraints and collected levels at the measured height, using its original valuation. `index` assigns each consulted level an index in the measured prefix of one ordinal hierarchy. The finite standard sequence supplies a stack at the recorded height under the explicit cardinal gaps. At each consulted index, including the highest one, `classifier` supplies a fibrant generic base and an actual pullback classifying each corresponding small display. For a consulted successor, `lift_subst_lower` and `decode_subst_lower` compare the selected lower-universe section and its decoding after substitution and lifting at one ambient cardinal. In the imported-formation fixture, the measured height is three and the recorded height is four. Rebuilding at two fails the height checks, and omitting authorization fails at four. [Measured bounds and classifier](https://github.com/higher-category-formalization/rzk-lean-core/blob/218c1d43bd3afa2ebca226f6f8a13cb4f74677a0/Bridge/RzkBridge/ReplayHeight.lean#L47-L115) · [Imported successor and controls](https://github.com/higher-category-formalization/rzk-lean-core/blob/218c1d43bd3afa2ebca226f6f8a13cb4f74677a0/Bridge/tests/ReplayHeight.lean#L76-L131)

`ReplayHeight.Closure.comparison` uses the recorded prefix of one taller partial interpretation with compatible comprehension and decoded universes. With the original external derivations it transfers existing validity in both directions for the actual selected judgments. Shape and restriction structure and the compatible interpretation are supplied. A free variable and its successor require height ρ(0)+2 at valuation ρ. A strict cycle fails at every height, and the successor example has no uniform bound over all valuations. General satisfaction, type-former closure, changed-key replay and overall source correspondence remain open. [Compatibility and conditional validity](https://github.com/higher-category-formalization/rzk-lean-core/blob/218c1d43bd3afa2ebca226f6f8a13cb4f74677a0/Bridge/RzkBridge/ReplayHeight.lean#L117-L169) · [Core #127 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/127#issuecomment-7675229575) · [#1308 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1308#issuecomment-7675277807)

監査したレベルは、元の評価のもとで測定高さの有限階層に添字を持つ。参照した各段階で、選択した汎用束が小さな束を引き戻しとして分類する。参照した後続レベルでは、共通の上限のもとで下位宇宙の切断を代入して持ち上げると、上位で直接選んだ切断と一致する。妥当性の比較は記録済みの高さへの制限について行い、整合する解釈と元の外部証拠を前提とする。

**Coherence of lower-universe sections.** In a three-level prefix, the direct and lifted codes for the same lower universe can decode equally while a family depending on the code distinguishes them. The finite example gives empty and unit fibers after substitution along the two sections. `DecodedUniverses.normalizeLower` takes the selected code at the immediate successor and lifts it to each higher level. The choice agrees with the original at the successor, decodes to the lower universe, commutes with substitution and literal prefixes, and satisfies the triangle for successive lifts. It preserves every original lower code exactly when `CoherentLower` holds. This is a construction of coherent choices for the same decoded stack. [Counterexample and normalization](https://github.com/higher-category-formalization/rzk-lean-core/blob/549a4237c5121c155825d56fed4995cc117cd3f2/Semantics/Examples/FiniteUniverses.lean#L708-L754) · [Coherence criterion](https://github.com/higher-category-formalization/rzk-lean-core/blob/549a4237c5121c155825d56fed4995cc117cd3f2/Semantics/LowerCoherence.lean#L18-L94)

For the existing selected ordinal hierarchy, `decode_injective` compares full selected tables, including labels, at the same level and ambient $\mu$. `lift_lower` identifies the already chosen direct section with its lifted counterpart, and `reindex_lift_lower` identifies dependent substitution along the two sections. The decoded hierarchy satisfies `CoherentLower` with the original split identification on the shape and restriction layer. A complete replay height bound and comparison beyond these choices remain open in #700. [Selected section triangle](https://github.com/higher-category-formalization/rzk-lean-core/blob/549a4237c5121c155825d56fed4995cc117cd3f2/Bridge/RzkBridge/LowerCoherence.lean#L18-L51) · [Core #121 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/121#issuecomment-7674213650) · [#1280 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1280#issuecomment-7674243769) · [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700)

低い宇宙を表す二つの切断は同じ型に復号されても、コードに依存する型族を代入すると空型と単位型に分かれることがある。直後のレベルにあるコードを順に持ち上げる選択は、代入と有限の初期部分への制限を保ち、持ち上げの三角形を満たす。選択済みの順序数階層では、ラベルを含む表の等しさから元の二つの切断が一致し、依存代入も一致する。

**Guarded point comparisons.** `Comparison.Valid.termEq` proves `Derivable L c.termEqJudgment` using `Derivable.shapeAppCongrAt`. The judgment equates `.shapeApp c.fn c.left` and `.shapeApp c.fn c.right` at `c.result`, the left fiber. A resolved comparison supplies one typed function, a scoped guard, two points of the same sort, both instantiated guard entailments and a certified local point equation. A moving fiber uses checked invariant type equality from right to left at an admissible transport target. The rule is stable under cube reindexing and admissible ordinary substitution. `ShapePointReplay.run_termEq` projects the equality given a checked declaration history and derivations for the authorized external judgments. The diagonal swap and the moving restriction examples pass. Order alone, an unavailable guard and missing or reversed conversion fail in separate tests. [Kernel equality](https://github.com/higher-category-formalization/rzk-lean-core/blob/2a19cd6078b59a08d966770acb499d3d96619d94/RzkCore/ShapePoints.lean#L135-L150) · [Checked history replay](https://github.com/higher-category-formalization/rzk-lean-core/blob/2a19cd6078b59a08d966770acb499d3d96619d94/RzkCore/ShapePointReplay.lean#L298-L305) · [Core #118 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/118#issuecomment-7673509626) · [#1164 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1164#issuecomment-7673529828)

`ProductComparison.pointEq` identifies the values of two points of the same sort whose equation holds at a satisfying assignment. Under the initial evaluation and presentation contracts, `shapeAppAt` identifies the computed applications, instantiated fibers and guarded assignments. `Presentation.shapePoints` realizes both applications in their native fibers. Transport along any identification of the right fiber with the left recovers the left section. The horizontal interval example establishes the point law with terminal ordinary values. Revised source acceptance, the general Reedy presentation and full source-to-model transfer remain open. [Point agreement](https://github.com/higher-category-formalization/rzk-lean-core/blob/2a19cd6078b59a08d966770acb499d3d96619d94/Semantics/ProductComparison.lean#L34-L36) · [Section interpretation](https://github.com/higher-category-formalization/rzk-lean-core/blob/2a19cd6078b59a08d966770acb499d3d96619d94/Semantics/ShapePoints.lean#L75-L108) · [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705)

同じソートの二点について、両方でガードが成立し、局所的な点の等式が得られるとき、元の二つの適用の等式を左側のファイバーで導出する。ファイバーが異なる場合は、許容される対象への右から左への型の移送を検査する。初期モデルでは `ProductComparison.pointEq` の下で、両方の適用をそれぞれのファイバーの切断として実現し、右側の切断を移送すると左側の切断に一致する。改訂言語での受理と一般の Reedy 表示は引き続き必要。

**Ordered replay of guarded point comparisons.** `Ordered.Command.replayPoints` runs the same resolved comparison against the checked ordinary prefix using `Shapes.values L`, `L.height` and empty external authorization. The existing local `shapePoints` command is preserved. `CheckedAt.replayed` recovers the successful replay and exact footprint. `CheckedAt.pointDependencies` equates the ordered lookup audit with recomputation at that prefix. The audit retains the proof and conversion slot lists, both dependency lists and both assumption lists, in order and with repetitions. A named function and a repeated dependency consulted under conversion exercise that audit. Stale slots, omitted or misclassified conversion uses and unauthorized external assumptions fail. [Run at the prefix](https://github.com/higher-category-formalization/rzk-lean-core/blob/ca70f8b080fb8310677ebf5d86c2f61be0eefa03/RzkCore/OrderedReplay.lean#L797-L806) · [Replay and audit](https://github.com/higher-category-formalization/rzk-lean-core/blob/ca70f8b080fb8310677ebf5d86c2f61be0eefa03/RzkCore/OrderedReplay.lean#L466-L528) · [Audit fixture](https://github.com/higher-category-formalization/rzk-lean-core/blob/ca70f8b080fb8310677ebf5d86c2f61be0eefa03/tests/full-verify/ShapePointReplay.lean#L190-L249)

`Sound.replayPointEquality` and `Sound.replayPointTerms` give the exact equality and both application typings at the left fiber under `Shapes.bounds L`. The standalone adapter still requires explicit derivations for authorized external judgments. Replay yields a syntactic `Derivable` judgment via the kernel rule above. Interpreting that judgment uses the model contract above under its stated assumptions. Interleaving new ordinary declarations in the ordered stream and elaborating source commands remain open. [Soundness projections](https://github.com/higher-category-formalization/rzk-lean-core/blob/ca70f8b080fb8310677ebf5d86c2f61be0eefa03/RzkCore/OrderedReplay.lean#L886-L900) · [Core #119 review](https://github.com/higher-category-formalization/rzk-lean-core/pull/119#issuecomment-7673854667) · [#1270 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1270#issuecomment-7673881200)

順序付きコマンドは、検査済みの通常宣言の接頭部を用いて、外部参照の許可を空にして比較を再検査する。監査は証明と変換の宣言参照、仮定、スロットをそれぞれ記録し、順序と重複を保つ。既存の局所コマンドも使える。再検査から左側のファイバーでの等式と両方の適用の型付けを得る。コマンド列への通常宣言の挿入やソースからの精緻化は引き続き必要。

[Rzk #115](https://github.com/higher-category-formalization/rzk-formalizations/pull/115) passes the witnesses for cofinality and square exactness directly to their schematic parameters. The [regressions](https://github.com/higher-category-formalization/rzk-formalizations/tree/34dc6e2677b2b473c32b411e5eefb3f2948f40e9/scripts/regressions) distinguish six eliminated prefix warnings from four intentional restrictions in upstream sHoTT. The simplex order cuts out the designated horn faces, and each restricted leg selects the common corner.

共終性と正方形の完全性の証明で、証人をスキーマ引数として直接渡し、定理の仮定を保ったまま6件の警告を解消した。上流の sHoTT の4件については、定義域との共通部分が指定されたホーンの面と両脚の共有頂点をそれぞれ選ぶことを確認した。

The profile records the pinned grammar, flags, trust boundaries, and rule-by-rule coverage. The corpus scan reports source-level dependency witnesses and flags missing elaboration and conversion evidence. [Source profile and evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/532#issuecomment-7626460266) · [Corpus dependency report](https://github.com/higher-category-formalization/rzk-lean-core/tree/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies) · [Ordered dependency and assumption checks](https://github.com/higher-category-formalization/rzk-lean-core/pull/10)

The matched optimized Rzk comparison recorded a stall at module 115 after the invariant-conversion fix. The explicit diagonal-chart retraction proof allowed that checker to finish all 243 formalizations modules. An experimental build sharing invariant comparisons passed the original 243 formalizations modules and 33 organizational sHoTT modules, with output identical to v0.11.4 and the expected decisions on the pinned variance and modal controls. CI uses the published v0.11.4 binary. [Comparison](https://github.com/higher-category-formalization/rzk-formalizations/pull/105) · [Retraction proof](https://github.com/higher-category-formalization/rzk-formalizations/pull/106) · [Candidate build and results](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/760#issuecomment-7636701638)

The pinned source crosswalk records which Core rules and model witnesses exist for each release feature. Matched fixture runs isolate the invariant conversion fix and the modal eliminator and coverage changes. Both modal Lean suites now run. All 22 manifest cases match, including distinct post-fix errors for recursive matching, sharp coverage and sharp conversion. The organizational fork and the vendored sHoTT keep separate pins and assumption ledgers. [Source crosswalk and reproduction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/682#issuecomment-7638456687)

### Covariant Yoneda evaluation in complete Segal spaces

[Source comparison #1085](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1085#issuecomment-7665984181) isolates the first gap at organizational sHoTT `76c5b0c`. At Core `f367bb5` a manually expanded certificate checks `φ a (id-hom A a) : C a`. The historical variable/application projection loses the dependent product and lambda. [#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131) must tie the interval, endpoint restrictions, identity and evaluation to their source under the adopted language rules. The inverse laws and the comparison in every vertical degree remain open.

| Synthetic declaration | Analytic target | Model and hypotheses |
|---|---|---|
| `yoneda-lemma` proves `is-equiv ((z : A) → hom A a z → C z) (C a) (evid A a C)`, where `evid(φ) = φ a (id-hom A a)`. [RS17, Theorem 9.1 and the checked Rzk declaration](https://github.com/higher-category-formalization/rzk-shott/blob/8c509958c68246af44bc82c2a6d132c4612bc57a/src/simplicial-hott/09-yoneda.rzk.md#L198-L209) | Evaluation at the identity point of the representable gives a weak equivalence of Kan complexes $\operatorname{Map}^{h}_{/X}(X_{a/},E)\to E_a$. [Rasekh, *Yoneda Lemma for Simplicial Spaces*](https://arxiv.org/abs/1711.03160) | The source assumes a Segal type $A$, a point $a$, a covariant family $C$ and function extensionality. The chosen target has a Reedy-fibrant complete Segal space $X$, a vertex $a\in (X_0)_0$, and a Reedy left fibration $E\to X$. Completeness comes from the choice of [Track 00 CSS](00-foundations-and-models.md) as the target model. |

Use a fixed universe of small simplicial sets for the horizontal levels of $X$ and $E$, and take the Rzk universe interpreting $A$ and the fibers of $C$ at a level that classifies those types and supports the dependent products in the statement. A Reedy left fibration is a Reedy fibration whose initial-vertex comparison $E_n\to X_n\times_{X_0}E_0$ is a weak equivalence for each $n$. Define $(X_{a/})_n=\{a\}\times_{X_0}X_{n+1}$ using the first vertex, with simplicial operators on the remaining vertices and projection to $X_n$ along the last $n+1$ vertices. Reedy fibrancy gives the relative matching fibrations by restriction along the horizontal boundaries. The Segal maps give the left-fibration comparisons by restricting to the first edge and the remaining $n$-simplex. The point $F[0]\to X_{a/}$ over $a$ is induced by the degeneracy $s_0(a)$, where $F[0]$ is the horizontal representable at $[0]$ with discrete vertical levels.

Compute the derived mapping space by the vertical simplicial enrichment of the Reedy slice. Its $k$-simplices are maps $X_{a/}\times\Delta[k]\to E$ over $X$, using the vertical simplex $\Delta[k]$. The source is Reedy cofibrant since Reedy cofibrations of simplicial spaces are monomorphisms, and the target is Reedy fibrant in the slice by the left-fibration hypothesis. Restrict along $F[0]\times\Delta[k]\to X_{a/}\times\Delta[k]$ to evaluate. The result is $\operatorname{Map}_{/X}(F[0],E)\cong \{a\}\times_{X_0}E_0=E_a$, the strict Kan fiber computing the homotopy fiber of $E_0\to X_0$.

The comparison must identify the interpreted context extension for $C$ with $E\to X$ and the interpreted total family $\sum_z\operatorname{hom}(a,z)$ with $X_{a/}\to X$. The latter identification must carry $(a,\operatorname{id}_a)$ to the degeneracy point. The comparison of the interpreted dependent function type with the slice mapping space must be compatible with simplicial parameters and application, so the square formed by the interpreted `evid` and the displayed restriction map commutes. This is the map-level obligation for transporting the equivalence.

The Lean API constructs the covariant representable and proves its projection is a Reedy left fibration. It evaluates vertical families at the degenerate identity into the strict Kan fiber and proves the identity equation. The comparison with the interpreted Rzk application is tracked in [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706). [lean-formalizations#458](https://github.com/higher-category-formalization/lean-formalizations/pull/458) · [#684](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/684)

| Direct unresolved dependency | Owner and evidence |
|---|---|
| Derivation and sound interpretation of the evaluation term | Lane C, [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5) then the checker and model work in [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). The target is the actual application in `evid`, with `id-hom` inhabiting the endpoint-restricted shape function. The kernel has dependent and guarded shape applications, typed β and substitution. The bounded checker replays universe formation and variable typing with explicit declaration dependencies. Replay of the actual evaluation and the fundamental soundness theorem remain open. |
| Interpretation of the inverse and its homotopies | Lane C must cover `yon` (covariant transport), `evid-yon` (identity transport), and `yon-evid` (automatic covariant naturality and the Segal left-unit law, followed by two applications of function extensionality). This uses identity types and the Segal and covariant extension-type data. Lane A supplies the checked source and its proof dependencies. [Rzk proof](https://github.com/higher-category-formalization/rzk-shott/blob/8c509958c68246af44bc82c2a6d132c4612bc57a/src/simplicial-hott/09-yoneda.rzk.md) |
| Identification of evaluation in the concrete model | Lanes B and C must establish the comparison square for the same interpreted judgment, after the definitions and interpreted terms above are available. |

For the walking arrow $0\to1$, regarded as a horizontally simplicial nerve with discrete vertical levels, take the left fibration specified by $\varnothing\to *$. The undercategory of $0$ is the whole arrow category over the base, so it has no map over the base to this left fibration. The undercategory of $1$ is the point over $1$, and the unique map evaluates at its identity to the point in the fiber over vertex $1$. For the terminal base, take a Kan complex $K$ of type $B\mathbb Z$ and the left fibration with levels $K^{\Delta[n]}$. Then $X_{a/}=F[0]$ and evaluation identifies the mapping space with $K$, retaining $\pi_1\cong\mathbb Z$.

The shared [Track 02 Yoneda milestone](02-fibrations-and-straightening.md) uses this covariant form. Contravariant presheaves in Track 03 require the opposite-category construction that converts the representable left fibration to a representable right fibration. Riehl–Verity’s Theorem 5.7.1, in its dual form, provides a comparison in an ∞-cosmos. Martini–Wolf internal Yoneda also requires an ambient ∞-topos and change of base. [Riehl–Verity #8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) · [Martini–Wolf #10](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10)

### Zero objects in complete Segal spaces

| Synthetic declaration | Analytic target | Model and hypotheses |
|---|---|---|
| `is-zero-object A z` pairs `is-initial A z` with `is-final A z`. These require contractibility of `hom A z x` and `hom A x z`, respectively, for every `x : A`. [Rzk declaration](https://github.com/higher-category-formalization/rzk-formalizations/blob/8b8c288b080c2d8ae34a73cc64c0a0d56ca147ea/src/categories/99t-zero-morphisms.rzk.md#L17-L21) | A vertex $z$ of the object space is zero if $\operatorname{Map}_X(z,x)$ and $\operatorname{Map}_X(x,z)$ are contractible for every vertex $x$ of that space. [Lurie, *Higher Algebra*, Definition 1.1.1.1](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=18) | The Rzk predicate binds a type $A$ and a point $z$, with no Segal, Rezk, function-extensionality or extension-extensionality argument. Interpret $A$ as a Segal type in the bisimplicial model, with a Reedy-fibrant complete Segal space $X$ as the analytic target in the universe conventions above. Reedy fibrancy supplies the mapping-space model. Completeness belongs to the choice of target. |

With horizontal face maps $d_1$ for source and $d_0$ for target, the Reedy matching map at degree one is $(d_1,d_0)\colon X_1\to X_0\times X_0$. In the vertical simplicial direction this map is a Kan fibration, and the fiber over $(a,b)$ computes the homotopy fiber $\operatorname{Map}_X(a,b)$. The two fibers for $z$ are thus over $(z,x)$ for initiality and $(x,z)$ for finality.

The analytic API constructs these ordered Kan fibers and the point represented by the actual constant map in the ambient functor object. The resulting finality predicate uses the incoming fibers, with Reedy fibrancy needed for their Kan interpretation. The walking-arrow regression distinguishes both endpoints. [lean-formalizations#450](https://github.com/higher-category-formalization/lean-formalizations/pull/450) · [#683](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/683)

The future comparison must identify the interpreted object space with $X_0$, take the distinguished point to $z$, and give equivalences of spaces from the interpreted two hom-types to the corresponding ordered fibers. Those equivalences must preserve and reflect contractibility and cover the universal quantification over objects on both sides. The comparison uses the public CSS API from [#3](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3) and depends on [#5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5), and the model-soundness and transport stages BR-2/BR-3 in [#31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). The [quasicategory predicate in #49](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/49) and the [internal Rzk isomorphism criterion in #50](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/50) concern their respective models. Zero morphisms and exactness require subsequent correspondence entries.

For the walking arrow $0\to1$ with discrete vertical levels, the $0\to1$ mapping space is a point and the $1\to0$ mapping space is empty. Both endomorphism spaces are points. Thus $0$ is initial and $1$ is final, and each fails the other condition. In a complete Segal space presenting the ordinary category of finite pointed sets, the mapping spaces have the weak homotopy types of the discrete sets of based maps. The singleton pointed set has exactly one based map to and from every object, including pointed sets with more than one element. Both fibers are contractible, so the singleton is zero.

## Tracked Open Problems on the Critical Path

- [Direct Restriction Semantics, Coercion Coherence & RSTT Conservativity](../open-problems/direct-restriction-and-coercion-coherence.md)
- [Universe Hierarchy, MPL Separation & Strict Stability](../open-problems/universe-hierarchy-and-strict-stability.md)
- [Triangulated Modalities (`♭`, `ᵒᵖ`), Tiny Interval & Directed Univalence](../open-problems/triangulated-modalities-and-directed-univalence.md)
- [Multi-Layer Normalization, Boundary Conversion & Injectivity Without Axioms](../open-problems/normalization-and-tope-conversion.md)
