---
type: blueprint-topic
title: 03. Presentability & Higher Topos Theory (HTT)
description: Roadmap for Lurie's Higher Topos Theory (Ch. 5–7): presheaves, Ind-completion, accessible and presentable ∞-categories, Adjoint Functor Theorem, localizations, Giraud axioms, ∞-topoi, descent, and object classifiers.
track: htt
status: rzk-seeded
tags:
  - higher-topos-theory
  - presentable-categories
  - infty-topoi
  - giraud-axioms
  - localization
updated: "2026-12-21"
rzk_refs:
  - external/rzk-formalizations/src/categories/34-descent-of-classifying-maps.rzk.md::is-homotopy-cartesian-classified-family-comparison
  - external/rzk-formalizations/src/categories/34-descent-of-classifying-maps.rzk.md::descend-classified-cocartesian-family
  - external/rzk-formalizations/src/categories/38-localization-of-total-spaces.rzk.md::localization-total-type-at-lifted-marks
  - external/rzk-formalizations/src/categories/46-descent-over-grothendieck-colimits.rzk.md::grothendieck-localization-of-descent-total
  - external/rzk-formalizations/src/categories/54-exponentiable-descent.rzk.md::grothendieck-localization-of-descent-total-over-discrete-base
  - external/rzk-formalizations/src/categories/66-flattening-homotopy-pushouts.rzk.md::is-equiv-flattening-comparison
  - external/rzk-formalizations/src/categories/67-fibers-of-covariant-triangle-comparison.rzk.md::is-equiv-restrict-maps-to-covariant-horn-from-contractible-fiber-joins
  - external/rzk-formalizations/src/categories/82-flattening-sequential-colimits.rzk.md::is-equiv-flattening-sequential-colimit-comparison
  - external/rzk-formalizations/src/categories/96-rezk-target-criteria-for-cocartesian-descent.rzk.md::grothendieck-localization-of-descent-total-from-representable-rezk-target-tests
  - external/rzk-formalizations/src/categories/99e-pushout-base-change-and-descent.rzk.md::is-equiv-gap-of-canonical-pushout-descent-left
  - external/rzk-formalizations/src/categories/99x-pushout-descent-apex.rzk.md::is-equiv-gap-of-canonical-pushout-descent-apex-left
  - external/rzk-formalizations/src/categories/99x-pushout-descent-apex.rzk.md::is-equiv-gap-of-canonical-pushout-descent-apex-right
  - external/rzk-formalizations/src/categories/99xb-pushout-descent-glue.rzk.md::triangle-of-canonical-pushout-descent-apex
  - external/rzk-formalizations/src/categories/99f-artin-gluing-adjunctions.rzk.md::is-rezk-artin-gluing
  - external/rzk-formalizations/src/categories/99i-descent-of-artin-gluing-colimits.rzk.md::artin-gluing-into-arrows-preserves-colimits
  - external/rzk-formalizations/src/categories/99m-locality-of-reflective-sequential-colimits.rzk.md::realised-reflective-sequential-colimit-has-reflection-property
  - external/rzk-formalizations/src/categories/99xa-diagonal-cofinality.rzk.md::is-final-diagonal-iff-weakly-contractible-cocones
  - external/rzk-formalizations/src/categories/99xa-diagonal-cofinality.rzk.md::is-colimit-iff-restrict-slice-diagonal-cocone-is-colimit
  - external/rzk-formalizations/src/categories/99xc-diagonal-fubini-colimit.rzk.md::diagonal-fubini-colimit-leg
  - external/rzk-formalizations/src/categories/99xd-nullary-product-colimit.rzk.md::nullary-product-colimit
  - external/rzk-formalizations/src/categories/99xe-final-binary-diagonal.rzk.md::is-weakly-contractible-from-inhabited-final-diagonal
  - external/rzk-formalizations/src/categories/99xg-finite-diagonals.rzk.md::is-final-positive-finite-diagonal
  - external/rzk-formalizations/src/categories/99zja-binary-coproduct-diagonal.rzk.md::is-final-binary-diagonal-from-coproducts
lean_refs:
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CardinalSmallness.lean::isKappaSmall_aleph0_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CardinalSmallness.lean::IsKappaSmall.vertexRange
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalVertices.lean::homOrderHomEquiv_tensor_surjective_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/AugmentedOrdinalVertices.lean::epi_tensorHomOf
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDegeneracies.lean::isDegenerate_iff_mem_degenerate
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDegeneracies.lean::simplicialJoinDegreeEquiv_mem_degenerate
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSmallness.lean::simplicialJoinNondegenerateEmbedding
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinSmallness.lean::IsKappaSmall.join
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinAssociativity.lean::simplicialJoinInl_comp_associator
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::IsKappaFiltered
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::isFiltered_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::isKappaFiltered_of_retract
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::IsKappaFiltered.of_retract
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::IsKappaFiltered.of_le
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredDiagrams.lean::isKappaFiltered_iff_of_iso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredCategoricalEquivalence.lean::isKappaFiltered_iff_of_categoricalEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredCategoricalEquivalence.lean::exists_extension_of_functionSpaceIsoClass_eq
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredSimplicialSets.lean::IsKappaFilteredSimplicialSet
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredSimplicialSets.lean::isKappaFilteredSimplicialSet_iff_quasicategoryReplacement
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredSimplicialSets.lean::isKappaFilteredSimplicialSet_iff_of_categoricalEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricallySmallDiagramCones.lean::exists_rightCone_iff_precomp_of_categoricalEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricallySmallDiagramCones.lean::forall_exists_rightCone_iff_of_categoricalEquivalence
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricallySmallDiagramCones.lean::IsKappaFiltered.extend_of_categoricallySmall
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredQuasicategoryColimits.lean::quasicategory_of_filtered_isColimit
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredQuasicategoryColimits.lean::isFiltered_of_filtered_isColimit
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredQuasicategoryColimits.lean::isKappaFiltered_of_cardinalFiltered_isColimit
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredQuasicategoryColimits.lean::isKappaFilteredSimplicialSet_of_cardinalFiltered_isColimit
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialCardinalPresentability.lean::isCardinalPresentable_of_isKappaSmall
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialCardinalPresentability.lean::exists_factor_of_isKappaSmall
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredVertexCones.lean::IsKappaFiltered.exists_commonTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/DiscreteDiagrams.lean::isKappaSmall_const_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/DiscreteDiagrams.lean::constHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredPosets.lean::exists_upperBound_of_isKappaFiltered_nerve
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredPosets.lean::isKappaFiltered_nerve_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredUndercategories.lean::isKappaFiltered_iff_nonempty_joinExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredUndercategories.lean::IsKappaFiltered.extend_in_joinExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredUndercategories.lean::IsKappaFiltered.joinExtensions
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredUndercategories.lean::IsKappaFiltered.joinExtensions_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalVertexFilteredness.lean::exists_rightCone_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FinalVertexFilteredness.lean::isKappaFiltered_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExact.lean::IsKappaRightExact
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaFilteredProducts.lean::IsKappaFiltered.prod
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaFilteredProducts.lean::isKappaRightExact_prodFst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaFilteredProducts.lean::isKappaRightExact_prodFst_iff
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExact.lean::isKappaLeftExact_iff_op_rightExact
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExactPoints.lean::isKappaCofiltered_pointUndercategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExactPoints.lean::IsKappaLeftExact.pointUndercategoryPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExactFinalVertices.lean::IsKappaLeftExact.comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExactFinalVertices.lean::isKappaLeftExact_of_isIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaLeftExactFinalVertices.lean::IsKappaLeftExact.isFinal_image
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredRightFibrationInitialFiber.lean::lastHornBoundary_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredRightFibrationInitialFiber.lean::rlp_monomorphisms_initialFiber_of_isKappaFiltered
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightExactInitialMappingSpaces.lean::pointOvercategoryPullbackVertexFiberIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightExactInitialMappingSpaces.lean::IsKappaRightExact.rlp_monomorphisms_rightMappingSpace_of_isInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightExactInitialVertices.lean::isInitial_iff_rlp_monomorphisms_rightMappingSpace
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightExactInitialVertices.lean::IsKappaRightExact.isInitial_image
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExact.lean::IsKappaRightExact.comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExact.lean::isKappaRightExact_of_isIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinBoundaryPushout.lean::suffixPointJoinBoundaryIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FilteredBoundaryCones.lean::IsKappaFiltered.extend_boundaryToLastHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointOvercategoryFinal.lean::isFinal_pointOvercategoryIdentity
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExact.lean::isKappaFiltered_pointOvercategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExact.lean::IsKappaRightExact.pointOvercategoryPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/KappaRightExactPointTest.lean::isKappaRightExact_iff_pointOvercategoryPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/WalkingIdempotent.lean::Idem
  - external/lean-formalizations/LeanFormalizations/Quasicategories/WalkingIdempotent.lean::walkingIdempotentCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IdempotentSimplexAppend.lean::appendIdempotentBlock_map_cross
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IdempotentNerveCone.lean::isKappaFiltered_idem
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PosetSimplexAppend.lean::appendUpperBound
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PosetNerveCones.lean::isKappaFiltered_nerve_of_orderTop
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PosetNerveSubsets.lean::exists_lift_nerveSubset
---

# 03. Presentability & Higher Topos Theory (HTT)

## Mathematical Scope (Lurie HTT Ch. 5–7)

Target large-scale formalization track for both Analytic Lean (`lean-formalizations` / future `lean-htt`) and Synthetic Rzk (`rzk-formalizations`):

1. **Presheaves & Free Cocompletion (HTT §5.1)**: Universal property of $\mathcal{P}(\mathcal{C}) = \mathrm{Fun}(\mathcal{C}^{\mathrm{op}}, \mathcal{S})$, left Kan extensions along Yoneda.
2. **Filtered Colimits & $\mathrm{Ind}_\kappa$-Completion (HTT §5.3)**: Compact objects, $\kappa$-filtered diagrams, $\mathrm{Ind}_\kappa(\mathcal{C})$ universal property.
3. **Accessible & Presentable $\infty$-Categories (HTT §§5.4–5.5)**:
   - Characterization of presentable $\infty$-categories (Simpson / Lurie)
   - **Adjoint Functor Theorem** (HTT Cor. 5.5.2.9)
   - Accessible localizations and reflective subcategories
   - Presentable $\infty$-categories as $\mathrm{Pr}^L$ / $\mathrm{Pr}^R$
4. **$\infty$-Topoi & Giraud's Axioms (HTT §§6.1–6.2)**:
   - Left-exact accessible localizations of $\mathcal{P}(\mathcal{C})$
   - Descent / universality of colimits / effectiveness of groupoid objects
   - **Object classifiers** (univalent universes inside $\infty$-topoi, directly echoing synthetic univalence)
   - Čech nerves, effective epimorphisms, $n$-truncated objects, Postnikov towers, hypercompleteness (HTT §6.5)
5. **Geometric Morphisms & Shape Theory (HTT §§6.3, 7)**: Etale morphisms, proper/smooth base change, shape of an $\infty$-topos.

## Milestone Staging

| Stage | Target Theorems | Synthetic (Rzk) Path | Analytic (Lean 4) Path |
|---|---|---|---|
| **HTT-1** | Universal property of $\mathcal{P}(\mathcal{C})$ (HTT Theorem 5.1.5.6) | Open. Check the inputs to `pointwise-left-kan` and the interpretation of `S-is-rezk-II` before combining them with `yoneda-lemma`. | Restriction along the original printed Yoneda map gives a categorical equivalence from small-colimit-preserving functors out of presheaves to functors out of the small simplicial set. The ambient universe can vary with the smallness bound fixed. |
| **HTT-1** | Universal property of idempotent completion (HTT Proposition 5.1.4.9) | Open. | Restriction along the original idempotent completion induces a categorical equivalence into each idempotent-complete target. Restriction along the full inclusion is a trivial Kan fibration. |
| **HTT-2** | $\mathrm{Ind}_\kappa$, accessible & presentable $\infty$-categories, AFT | Requires stratified universes (`okf/open-problems/universe-hierarchy-and-strict-stability.md`) | The simplicial diagram bound counts nondegenerate simplices across all degrees, agrees with finiteness at $\aleph_0$, and descends to simplicial subsets. `IsKappaFiltered` asks for right-cone extensions of every small diagram in the target universe. At $\aleph_0$ the shapes are finite, and a retraction of the right-cone inclusion supplies the extensions. Filteredness descends to simplicial retracts and smaller regular cardinals. Every family of fewer than $\kappa$ vertices has a common target with directed edges from all members. A poset nerve is $\kappa$-filtered exactly when each subset of cardinality less than $\kappa$ has a common upper bound (HTT Example 5.3.1.8). The walking idempotent is $\kappa$-filtered for every regular $\kappa$ by its right-cone retraction (HTT Lemma 4.4.5.9 and Example 5.3.1.9). |
| **HTT-2** | Ordinal maps in join simplices (HTT Def. 1.2.8.1 and Lem. 5.3.1.21) | The join sizes are measured on nondegenerate simplices. | The vertex map of an ordered sum is surjective exactly when both block maps are surjective, including empty blocks. The ordered sum of two ordinary epimorphisms is an epimorphism. |
| **HTT-2** | Degenerate blocks in joins (HTT Def. 1.2.8.1 and Lem. 5.3.1.21) | Ordinary block degeneracy is Mathlib simplicial-set degeneracy. | A degeneration in either factor of a cut makes the corresponding simplex of the actual join degenerate. The other block can be empty. |
| **HTT-2** | Join smallness (HTT Lem. 5.3.1.21) | The size counts nondegenerate simplices in all degrees and is strictly less than an infinite $\kappa$. | A nondegenerate join simplex is determined by two blocks, each empty or carrying a nondegenerate simplex. The resulting injection proves `IsKappaSmall.join`. |
| **HTT-2** | Join reassociation and slice inclusions (HTT Lem. 5.3.1.21) | The two bracketings use the actual joins. | The associator carries the left pair inclusion to the join of the identity of the first factor and the inclusion of the middle factor. |
| **HTT-2** | Categorical invariance of filteredness (HTT Remark 5.3.1.11) | A categorical equivalence of quasicategories, with the cardinal and simplicial sizes in independent universes. | It preserves and reflects $\kappa$-filteredness. Lifting a coherent isomorphism along restriction adjusts the cone to agree exactly on the original diagram. |
| **HTT-2** | Filteredness of simplicial sets (HTT Remark 5.3.1.13) | The source may be any simplicial set. | A categorical equivalence to a $\kappa$-filtered quasicategory witnesses the predicate. The functorial inner-horn replacement and every specified categorically equivalent quasicategory give the same test. |
| **HTT-2** | Cones over categorically small diagrams (HTT Remark 5.3.1.16) | The target is $\kappa$-filtered and the shape is connected to a $\kappa$-small simplicial set by categorical equivalences. | Every such diagram extends over its actual right cone. Precomposition along a categorical equivalence preserves and reflects cone existence with the prescribed boundary. |
| **HTT-2** | Strict filtered colimits at $\aleph_0$ (HTT Proposition 5.3.1.19, one step of (2) to (1)) | An essentially small ordinary filtered index and a colimit cocone in simplicial sets. | Quasicategorical stages give a quasicategorical colimit. Filtered stages give a filtered colimit. Finite diagram maps factor through an actual cocone leg, which carries the stage cone to the colimit. |
| **HTT-2** | Presentability and factorization of small simplicial diagrams (HTT Proposition 5.3.1.19 proof) | The regular cardinal $\kappa$ and the simplicial sets share a universe. The ordinary $\kappa$-filtered index is essentially small in that universe, with independent object and hom universes for its given presentation. | A $\kappa$-small simplicial set is $\kappa$-presentable. Maps from that shape into an actual $\kappa$-filtered colimit factor through a cocone leg. |
| **HTT-2** | Strict κ-filtered colimits (HTT Proposition 5.3.1.19, step from (2) to (1) after replacement) | The regular cardinal κ shares the simplicial universe. The ordinary κ-filtered index is essentially small in that universe and can have independent object and hom universes. Each stage is a κ-filtered quasicategory. | The colimit is a κ-filtered quasicategory. The stage cone maps along the actual cocone leg with exact restriction to the original diagram. A specified categorical equivalence to the colimit also gives κ-filteredness of an arbitrary simplicial source. |
| **HTT-2** | Filteredness of small-diagram undercategories (HTT Lem. 5.3.1.21) | The base diagram is $\kappa$-small in a $\kappa$-filtered quasicategory. | The actual simplicial undercategory is a quasicategory and its $\kappa$-small diagrams admit right-cone extensions. It is $\kappa$-filtered at the same cardinal. |
| **HTT-2** | Internal fixed-shape diagonal test. **Conditional** toward HTT 5.3.1.22. Comparison across all κ-small simplicial sets **Unverified** ([#1395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1395#issuecomment-7699602049)) | An indexing type `I` and a Segal type `C` in `U`, with explicit `FunExt` and `ExtExt`. The final-object case for diagonal finality uses only `FunExt`. | The actual constant-diagram functor is final exactly when each cocone type is weakly contractible. A final object makes the diagonal final. In a slice the identity supplies that object, and restricting the cocone along the diagonal preserves and reflects its colimit property at the same apex. |
| **HTT-R1** | **Conditional** steps toward HTT 5.5.8.6–7 and 5.5.8.11. Compare internal finality and choices before [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088) ([#1395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1395#issuecomment-7699602049)) | With `FunExt` and `ExtExt`, chosen binary coproducts in a Segal type give a final binary diagonal. With `FunExt`, binary finality extends to all positive finite diagonals. Adding a point gives weak contractibility against discrete targets and finality at arity zero. The colimit results use `ExtExt` and a Segal target. | Over a weakly contractible index the constant final object computes the nullary product colimit. For a final binary diagonal on a Segal index K, a single ordinary K-colimit operation supplies every row and the outer colimit in 99xc. Restriction composes the two legs at each diagonal point. [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088) remains blocked. Match the sifted index at a common size and use separate preservation to identify both apex and legs with the product cocone. |
| **HTT-2** | Boundary diagrams in filtered quasicategories (HTT Lemma 5.3.1.14, forward implication) | The target is `κ`-filtered. | Every standard boundary diagram extends over the actual last outer horn of the next simplex with equality on its base boundary. This includes the empty boundary. |
| **HTT-2** | Filteredness from a final object (HTT Remark 5.3.1.17) | A quasicategory has a specified final vertex and $\kappa$ is regular. | Every diagram extends over its actual right cone with the specified apex. The quasicategory is $\kappa$-filtered at every regular cardinal. |
| **HTT-2** | $\kappa$-right exact functors (HTT Def. 5.3.2.1 and Prop. 5.3.2.4) | Functors between quasicategories and a regular $\kappa$. | The predicate tests the actual pullback along each right fibration with $\kappa$-filtered domain. It is closed under composition and holds for simplicial isomorphisms. |
| **HTT-2** | Filtered products and right exact projections (HTT Definitions 5.3.1.7 and 5.3.2.1) | The two factors are κ-filtered for product closure. For the projection criterion the first factor is a quasicategory, with a specified vertex for necessity. The cardinal and simplicial universes are independent. | Products fill horns and small cones in both factors. The first projection is κ-right exact when the second factor is κ-filtered. Over a specified vertex, the point-overcategory identity gives a retract that proves necessity. |
| **HTT-2** | κ-left exactness (HTT Remark 5.3.2.2) | Functors between quasicategories and a regular cardinal κ. | Left exactness tests the actual pullback along each left fibration with κ-cofiltered domain. It is equivalent to right exactness of the simplicial opposite. |
| **HTT-2** | Point-overcategory test for right exactness (HTT Prop. 5.3.2.5) | A map of quasicategories and a regular cardinal κ in an independent universe. | The shared Lean equivalence compares actual pullbacks of point overcategories with all right-fibration tests for right exactness. The converse chooses a cone in the filtered total space and lifts the resulting slice cone. The Book equivalence uses its own point-overcategory projections via the pullback comparison. [Lean #723](https://github.com/higher-category-formalization/lean-formalizations/pull/723) · [Book #275](https://github.com/higher-category-formalization/higher-topos-theory/pull/275) |
| **HTT-2** | Point undercategories for left exactness (dual of HTT Proposition 5.3.2.5, forward implication) | The functor is κ-left exact. The regular cardinal and simplicial sets can inhabit independent universes. | The point undercategory is κ-cofiltered by opposition and projects by a left fibration. The actual pullback of the functor along that projection is κ-cofiltered. |
| **HTT-2** | Initial fiber of a filtered right fibration (right-fibration case of HTT Lemma 5.3.2.6) | The total quasicategory is κ-filtered and the base has a specified initial vertex. The simplicial and cardinal universes are independent. | The terminal map of the strict fiber lifts against every simplicial monomorphism. A cone passes to the last horn and supplies a filler with the prescribed boundary, including the empty boundary. |
| **HTT-2** | Mapping spaces at right exact images of initial vertices (HTT Lemma 5.3.2.7 proof) | The functor is κ-right exact and the chosen source vertex is initial. The simplicial and cardinal universes are independent. | The iterated fiber of the point overcategory identifies with the actual right mapping space and preserves both projections. Its terminal map lifts against every simplicial monomorphism. |
| **HTT-2** | Preservation of initial vertices (HTT Lemma 5.3.2.7) | The functor is κ-right exact and the source has a specified initial vertex. The simplicial and cardinal universes are independent. | Contractibility of all right mapping spaces from a vertex detects initiality. A right-exact functor sends the specified vertex to an initial vertex. |
| **HTT-2** | Left exact composition and preservation of final vertices (HTT Remark 5.3.2.10) | The source and target are quasicategories and κ is regular. The simplicial and cardinal universes are independent. | κ-left exact maps compose and preserve specified final vertices. Simplicial isomorphisms are κ-left exact. The double-opposite comparison identifies the preserved vertex with its actual image. |
| **HTT-2** | Universe transfer for κ-filteredness and lifted right-fibration tests (HTT §§5.3.1–5.3.2) | `X : SSet.{u}` lifted to `max u v`, with independent cardinal universe `w` ([Lean #691](https://github.com/higher-category-formalization/lean-formalizations/pull/691)). | Proves `hasCardinalLT_nonDegenerate_of_epi`, `isKappaFiltered_iff_subcomplex`, `isKappaFiltered_ulift_iff`, join/undercategory universe comparisons, cardinal lowering for 5.3.1.19, and reflection/lifted-test preservation for κ-right exactness. Arbitrary large-test preservation still requires comparison of point-overcategory projections along the lift. [Scoped universe audit #1936](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1936#issuecomment-7769682720) |
| **HTT-3** | Pushout descent at the common apex (HTT §6.1.3) | In the type model, the two fiber equivalences, family path, transport law and `FunExt` give the two gap equivalences. Postcomposition by the base glue fixes both projections. The total glue at fixed apex and the recursor computation identify the images in the right pullback (`99xb`). | General descent in presentable categories remains open. |
| **HTT-3** | $\infty$-Topoi, Giraud axioms, descent, flattening, reflective colimits, Artin gluing & marked localization | Deeply seeded in `rzk-formalizations`: `descend-classified-cocartesian-family` (`34`), `localization-total-type-at-lifted-marks` (`38`), `grothendieck-localization-of-descent-total` (`46`), `is-equiv-flattening-comparison` (`66`), `is-equiv-flattening-sequential-colimit-comparison` (`82`), `grothendieck-localization-of-descent-total-from-representable-rezk-target-tests` (`96`), `is-equiv-gap-of-canonical-pushout-descent-left` (`99e`), common-apex pullbacks for the canonical projection along both composites (`99x`), `is-rezk-artin-gluing` (`99f`), `artin-gluing-into-arrows-preserves-colimits` (`99i`), `realised-reflective-sequential-colimit-has-reflection-property` (`99m`) | Left-exact localizations of $\mathcal{P}(\mathcal{C})$ + Čech descent |

For HTT Proposition 5.3.1.19, [Lean #557](https://github.com/higher-category-formalization/lean-formalizations/pull/557) uses Yoneda density to present a simplicial set as a colimit of standard simplices. Reindexing along the equivalence from the opposite category of elements preserves the bound on arrows in the indexing category. The same proof checks with the foundation and Book dependency versions.

**Gluing and reflective sequences.** The [reviewed calculations](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1398#issuecomment-7702217919) are **Conditional**. In 99i projected colimits transfer the supplied arrow descent and interchange laws. Stability of pushouts alone leaves leg descent open. The reflection argument in 99m takes one X-colimit, all realized sequence colimits in Y and preservation by R and V. To use closure under existing colimits, first transport the one interleaved image colimit along the diagram comparison and justify the image witness.

**Horn descent.** The [horn audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1399#issuecomment-7701083048) retains the obstruction in 99b to the stronger uniform discrete test. The identity triangle does not factor through its inner horn. General descent remains **Unverified** pending the representable comparison for the whole horn, independently of the Quillen A comparison.

## HTT Book filteredness and right exactness

Book `da6219f441e4adc48c81073f89f7facd19e04b9a` records six reused items at the printed statements of HTT 5.3.1.7–9, 5.3.1.21 and 5.3.2.1–2. The comparisons use the actual right cone, undercategory and pullbacks along right fibrations. Their simplicial diagrams and test fibrations live in a fixed simplicial universe, while the regular cardinal can live in an independent universe. The source ledger retains ten planned comparisons with their missing implications, including the comparison with HTT 1.1.5.14. The Book wrapper now uses the shared converse to record both directions of HTT 5.3.2.5 at the fixed simplicial universe. [Book #275](https://github.com/higher-category-formalization/higher-topos-theory/pull/275) · [Filteredness](https://github.com/higher-category-formalization/higher-topos-theory/blob/da6219f441e4adc48c81073f89f7facd19e04b9a/HigherToposTheory/Chapter5/Filtered.lean) · [Right exactness](https://github.com/higher-category-formalization/higher-topos-theory/blob/da6219f441e4adc48c81073f89f7facd19e04b9a/HigherToposTheory/Chapter5/RightExact.lean) · [#1689 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1689#issuecomment-7728648183).

The source-index checker at this pin validates each CSV record against the eight-field header before matching the checksum-pinned April 2017 source. Its regression covers missing and surplus fields while retaining quoted commas and empty notes. This change supplies the verification gate in #1697. [Checker and regression](https://github.com/higher-category-formalization/higher-topos-theory/pull/195) · [#1697 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1697#issuecomment-7728115218).

## Idempotent completion

[HTT 5.1.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/1142ef0260d3eb930aabe4bcfc892fc68f47c49b/docs/ledger.csv) gives an idempotent completion of a quasicategory via the Yoneda embedding. The Book verifies the completion property for this map and derives the existence statement.

## Completely compact presheaves

[HTT 5.1.6.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/c84fcf136c16fa29f12f73e398f792d4fc729a49/docs/ledger.csv) characterizes completely compact presheaves as retracts of representables. The Book records both the retract and the explicit triangle formulation for the Yoneda embedding.

## Čech nerves and covering spaces

[Book #1101](https://github.com/higher-category-formalization/higher-topos-theory/pull/1101) completes the Čech nerve truncation result in HTT 6.2.3.4. For HTT 7.1.3.13, the projection from the realized covering nerve is a homotopy equivalence for a linearly ordered basis cover of a paracompact Hausdorff open. The [Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/278488a57f0190ad80304b1af5d6f04fbaec783d/docs/ledger.csv) records the hypotheses and Lean declarations.

## Classification of 0-topoi

The Book proves both directions of [HTT 6.4.2.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/be6782570a231977e28158bbb57113167828d717/docs/ledger.csv). An ∞-category is a 0-topos exactly when it is categorically equivalent to the nerve of a small locale.

## Dependencies

- **Depends on**: [01. Basic $(\infty,1)$-Categories](01-infty-categories-basics.md), [02. Fibrations & Straightening](02-fibrations-and-straightening.md)
- **Feeds into**: [04. Higher Algebra](04-higher-algebra.md) ($\mathrm{Pr}^L$ tensor product, presentable stable $\infty$-categories)
- **Optional external Lean prior art**: [External Lean 4 $(\infty,1)$-Category & HTT Prior Art](../references/lean-infty-prior-art.md) (`unaoya/SerrePositivity` HTT coverage summary & Adjoint Functor Theorem HTT Cor. 5.5.2.9).
