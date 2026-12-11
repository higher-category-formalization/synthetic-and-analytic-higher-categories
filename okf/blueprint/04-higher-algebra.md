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
  - external/rzk-formalizations/src/categories/99y-stable-structures.rzk.md::has-chosen-stable-structure
  - external/rzk-formalizations/src/categories/99y-stable-structures.rzk.md::extend-morphism-to-exact-triangles
  - external/rzk-formalizations/src/categories/99z-loop-of-suspension.rzk.md::iso-to-loop-of-suspension
  - external/rzk-formalizations/src/categories/99za-suspension-of-loop.rzk.md::iso-from-suspension-of-loop
  - external/rzk-formalizations/src/categories/99zb-stable-suspension-equivalence.rzk.md::is-equiv-suspension-chosen-stable-rezk
  - external/rzk-formalizations/src/categories/99zc-pointed-functors.rzk.md::ap-hom-zero-morphism
  - external/rzk-formalizations/src/categories/99zd-pointed-nullhomotopies.rzk.md::ap-hom-nullhomotopy
  - external/rzk-formalizations/src/categories/99ze-preservation-of-exact-triangles.rzk.md::preserves-fiber-squares-with-zero-object
  - external/rzk-formalizations/src/categories/99ze-preservation-of-exact-triangles.rzk.md::preserves-cofiber-squares-with-zero-object
  - external/rzk-formalizations/src/categories/99ze-preservation-of-exact-triangles.rzk.md::preserves-exact-triangles
  - external/rzk-formalizations/src/categories/99ze-preservation-of-exact-triangles.rzk.md::iff-preserves-fiber-squares-exact-triangles
  - external/rzk-formalizations/src/categories/99ze-preservation-of-exact-triangles.rzk.md::iff-preserves-cofiber-squares-exact-triangles
  - external/rzk-formalizations/src/categories/99zf-stability-of-zero-corner-squares.rzk.md::iff-pullback-pushout-at-zero-corner
  - external/rzk-formalizations/src/categories/99zg-bicartesian-square-structures.rzk.md::has-chosen-pullback-squares
  - external/rzk-formalizations/src/categories/99zg-bicartesian-square-structures.rzk.md::has-chosen-pushout-squares
  - external/rzk-formalizations/src/categories/99zg-bicartesian-square-structures.rzk.md::has-chosen-bicartesian-square-structure
  - external/rzk-formalizations/src/categories/99zg-bicartesian-square-structures.rzk.md::has-chosen-stable-structure-from-bicartesian-squares
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::chosen-suspension-square-from-stability
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::chosen-loop-square-from-stability
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::chosen-suspension-equivalence-from-stability
  - external/rzk-formalizations/src/categories/99zi-products-and-coproducts.rzk.md::equiv-homotopy-pullback-over-contractible
  - external/rzk-formalizations/src/categories/99zi-products-and-coproducts.rzk.md::has-binary-product-hom-mapping-property
  - external/rzk-formalizations/src/categories/99zi-products-and-coproducts.rzk.md::has-binary-coproduct-hom-mapping-property
  - external/rzk-formalizations/src/categories/99zi-products-and-coproducts.rzk.md::has-binary-product-from-pullback-over-final
  - external/rzk-formalizations/src/categories/99zi-products-and-coproducts.rzk.md::has-binary-coproduct-from-pushout-under-initial
  - external/rzk-formalizations/src/categories/99zj-coproduct-to-product.rzk.md::restrict-to-binary-coproduct-legs
  - external/rzk-formalizations/src/categories/99zj-coproduct-to-product.rzk.md::coproduct-to-product-comparison
  - external/rzk-formalizations/src/categories/99zk-product-coordinate-pullbacks.rzk.md::is-contr-homotopy-pullback-of-coordinate-inclusions
  - external/rzk-formalizations/src/categories/99zk-product-coordinate-pullbacks.rzk.md::is-contr-homotopy-pullback-from-coordinate-inclusions
  - external/rzk-formalizations/src/categories/99zl-product-coordinate-squares.rzk.md::product-coordinate-square-is-pullback-and-stable-pushout
  - external/rzk-formalizations/src/categories/99zm-binary-semiadditivity.rzk.md::is-iso-coproduct-to-product-comparison
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::ap-hom-square-path
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::preserves-square-property
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::preserves-zero-objects-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::preserves-pullback-squares-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::preserves-pushout-squares-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::is-square-exact-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::iff-preserves-pullback-pushout-squares-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::iff-square-exact-preserves-pullbacks-segal-map
  - external/rzk-formalizations/src/categories/99zn-exact-functors.rzk.md::iff-square-exact-preserves-pushouts-segal-map
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::left-pasting-homotopy-pullback-comparison
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::outer-pasting-homotopy-pullback-comparison
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::change-right-pasting-homotopy-pullback
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::factor-outer-pasting-homotopy-pullback-comparison
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::is-equiv-change-right-pasting-homotopy-pullback
  - external/rzk-formalizations/src/categories/99zo-homotopy-pullback-pasting.rzk.md::iff-is-equiv-left-outer-pasting-homotopy-pullback-comparison
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::chosen-suspension-square-from-cofibers
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::chosen-loop-square-from-fibers
  - external/rzk-formalizations/src/categories/99zh-chosen-suspension-and-loop.rzk.md::is-transposing-adj-chosen-suspension-loop
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::preserves-initial-objects-segal-map
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::preserves-final-objects-segal-map
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::is-right-square-exact-segal-map
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::is-left-square-exact-segal-map
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::iff-square-exact-right-square-exact-segal-map
  - external/rzk-formalizations/src/categories/99zp-left-and-right-exact.rzk.md::iff-square-exact-left-square-exact-segal-map
  - external/rzk-formalizations/src/categories/99zq-homotopy-pullback-equivalences.rzk.md::map-fiber-of-cospan
  - external/rzk-formalizations/src/categories/99zq-homotopy-pullback-equivalences.rzk.md::map-homotopy-pullback-of-cospans
  - external/rzk-formalizations/src/categories/99zq-homotopy-pullback-equivalences.rzk.md::is-equiv-map-fiber-of-equivalent-cospan
  - external/rzk-formalizations/src/categories/99zq-homotopy-pullback-equivalences.rzk.md::is-equiv-map-homotopy-pullback-of-equivalent-cospans
  - external/rzk-formalizations/src/categories/99zr-zero-objects-under-equivalences.rzk.md::iff-is-initial-image-is-equiv
  - external/rzk-formalizations/src/categories/99zr-zero-objects-under-equivalences.rzk.md::iff-is-final-image-is-equiv
  - external/rzk-formalizations/src/categories/99zr-zero-objects-under-equivalences.rzk.md::iff-is-zero-object-image-is-equiv
  - external/rzk-formalizations/src/categories/99zs-pullback-cones-under-equivalences.rzk.md::ap-hom-pullback-cone-composition
  - external/rzk-formalizations/src/categories/99zs-pullback-cones-under-equivalences.rzk.md::pullback-hom-cones-image
  - external/rzk-formalizations/src/categories/99zs-pullback-cones-under-equivalences.rzk.md::ap-pullback-hom-cones
  - external/rzk-formalizations/src/categories/99zs-pullback-cones-under-equivalences.rzk.md::is-equiv-ap-pullback-hom-cones-is-equiv
  - external/rzk-formalizations/src/categories/99zt-segal-comparison-naturality.rzk.md::naturality-uniqueness-comp-is-segal
  - external/rzk-formalizations/src/categories/99zu-tetrahedron-associators.rzk.md::uniqueness-comp-is-segal-chosen-is-refl
  - external/rzk-formalizations/src/categories/99zu-tetrahedron-associators.rzk.md::spine-left-bracketing
  - external/rzk-formalizations/src/categories/99zu-tetrahedron-associators.rzk.md::spine-right-bracketing
  - external/rzk-formalizations/src/categories/99zu-tetrahedron-associators.rzk.md::associativity-path-from-tetrahedron
  - external/rzk-formalizations/src/categories/99zu-tetrahedron-associators.rzk.md::eq-associativity-path-from-tetrahedron
  - external/rzk-formalizations/src/categories/99zv-segal-associator-naturality.rzk.md::segal-associator-naturality
  - external/rzk-formalizations/src/categories/99zw-homotopy-pullback-paths.rzk.md::compatible-homotopy-pullback-leg-paths
  - external/rzk-formalizations/src/categories/99zw-homotopy-pullback-paths.rzk.md::homotopy-pullback-path-with-leg-paths
  - external/rzk-formalizations/src/categories/99zw-homotopy-pullback-paths.rzk.md::construct-homotopy-pullback-path-with-leg-paths
  - external/rzk-formalizations/src/categories/99zx-pullback-restriction-naturality.rzk.md::restrict-hom-to-pullback-cone-natural
  - external/rzk-formalizations/src/categories/99zy-pullbacks-under-equivalences.rzk.md::image-pullback-restriction
  - external/rzk-formalizations/src/categories/99zy-pullbacks-under-equivalences.rzk.md::iff-is-equiv-pullback-restriction-at-image
  - external/rzk-formalizations/src/categories/99zy-pullbacks-under-equivalences.rzk.md::iff-has-pullback-hom-mapping-property-image-is-equiv
  - external/rzk-formalizations/src/categories/99zz-pasting-representable-cones.rzk.md::right-pasting-restriction-path
  - external/rzk-formalizations/src/categories/99zz-pasting-representable-cones.rzk.md::outer-pasting-composed-cone-type
  - external/rzk-formalizations/src/categories/99zz-pasting-representable-cones.rzk.md::reassociate-outer-pasting-cone
  - external/rzk-formalizations/src/categories/99zz-pasting-representable-cones.rzk.md::map-left-to-outer-pasting-cones
  - external/rzk-formalizations/src/categories/99zz-pasting-representable-cones.rzk.md::is-equiv-map-left-to-outer-pasting-cones
  - external/rzk-formalizations/src/categories/99zza-segal-four-simplex.rzk.md::four-simplices-on-spine
  - external/rzk-formalizations/src/categories/99zza-segal-four-simplex.rzk.md::four-simplex-on-spine-is-segal
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::compare-composite-with-triangle
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::zig-zag-with-comparison-prefixes
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::tetrahedron-long-edge
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::compare-left-bracketing-to-tetrahedron
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::compare-right-bracketing-to-tetrahedron
  - external/rzk-formalizations/src/categories/99zzb-segal-associator-spine-comparisons.rzk.md::associator-via-tetrahedron-with-spine-comparisons
  - external/rzk-formalizations/src/categories/99zzc-segal-associator-pentagon.rzk.md::fourfold-left-association
  - external/rzk-formalizations/src/categories/99zzc-segal-associator-pentagon.rzk.md::fourfold-right-association
  - external/rzk-formalizations/src/categories/99zzc-segal-associator-pentagon.rzk.md::segal-pentagon-short-path
  - external/rzk-formalizations/src/categories/99zzc-segal-associator-pentagon.rzk.md::segal-pentagon-long-path
  - external/rzk-formalizations/src/categories/99zzc-segal-associator-pentagon.rzk.md::segal-associator-pentagon
  - external/rzk-formalizations/src/categories/99zzd-representable-pullback-pasting.rzk.md::horizontal-pasting-square-path
  - external/rzk-formalizations/src/categories/99zzd-representable-pullback-pasting.rzk.md::horizontal-pasting-restriction-path
  - external/rzk-formalizations/src/categories/99zzd-representable-pullback-pasting.rzk.md::horizontal-pasting-restrictions-with-leg-paths
  - external/rzk-formalizations/src/categories/99zzd-representable-pullback-pasting.rzk.md::iff-left-outer-representable-pullbacks
  - external/rzk-formalizations/src/categories/99zze-pullback-square-recovery.rzk.md::is-equiv-map-left-pasting-data-over-leg
  - external/rzk-formalizations/src/categories/99zze-pullback-square-recovery.rzk.md::paste-left-data-agrees-with-cone-comparison
  - external/rzk-formalizations/src/categories/99zze-pullback-square-recovery.rzk.md::recover-left-representable-pullback
  - external/rzk-formalizations/src/categories/99zzf-fibers-of-composites.rzk.md::transpose-representable-pullback-square
  - external/rzk-formalizations/src/categories/99zzf-fibers-of-composites.rzk.md::chosen-fibers-of-composite-pullback
  - external/rzk-formalizations/src/categories/99zzg-loop-of-fiber-inclusion.rzk.md::chosen-loop-is-fiber-of-fiber-inclusion
  - external/rzk-formalizations/src/categories/99zzh-span-fiber-corners.rzk.md::chosen-span-fiber-corners
  - external/rzk-formalizations/src/categories/99zzg-loop-of-fiber-inclusion.rzk.md::chosen-loop-is-fiber-of-supplied-fiber-inclusion
  - external/rzk-formalizations/src/categories/99zzi-span-loop-corners.rzk.md::chosen-span-loop-corners
  - external/rzk-formalizations/src/categories/99zzj-span-apex-loop.rzk.md::chosen-span-apex-loop-corner
  - external/rzk-formalizations/src/categories/99zzk-span-loop-pullback.rzk.md::chosen-span-loop-pullback
  - external/rzk-formalizations/src/categories/99zzl-loop-nullhomotopy-naturality.rzk.md::chosen-loop-zero-naturality-path
  - external/rzk-formalizations/src/categories/99zzl-loop-nullhomotopy-naturality.rzk.md::chosen-loop-nullhomotopy-naturality
  - external/rzk-formalizations/src/categories/99zzm-represented-loop-path.rzk.md::represented-path-in-loop-square
  - external/rzk-formalizations/src/categories/99zzm-represented-loop-path.rzk.md::represented-path-in-loop-square-computation
  - external/rzk-formalizations/src/categories/99zzm-represented-loop-path.rzk.md::is-equiv-represented-path-in-loop-square
  - external/rzk-formalizations/src/categories/99zzm-represented-loop-path.rzk.md::eq-of-represented-paths-in-loop-square
  - external/rzk-formalizations/src/categories/99zzn-represented-path-loop-map.rzk.md::chosen-loop-map-zero-comparison
  - external/rzk-formalizations/src/categories/99zzn-represented-path-loop-map.rzk.md::represented-path-of-chosen-loop-map
  - external/rzk-formalizations/src/categories/99zzo-lift-span-pullback.rzk.md::span-cocone-data
  - external/rzk-formalizations/src/categories/99zzo-lift-span-pullback.rzk.md::ap-span-cocone
  - external/rzk-formalizations/src/categories/99zzo-lift-span-pullback.rzk.md::is-equiv-ap-span-cocone
  - external/rzk-formalizations/src/categories/99zzo-lift-span-pullback.rzk.md::lift-pullback-span-cocone
  - external/rzk-formalizations/src/categories/99zzp-tetrahedron-long-diagonal.rzk.md::tetrahedron-left-comparison-to-long-diagonal
  - external/rzk-formalizations/src/categories/99zzp-tetrahedron-long-diagonal.rzk.md::tetrahedron-right-comparison-to-long-diagonal
  - external/rzk-formalizations/src/categories/99zzp-tetrahedron-long-diagonal.rzk.md::tetrahedron-comparisons-agree-along-associator
  - external/rzk-formalizations/src/categories/99zzq-naturality-prism.rzk.md::prism-square-path-02
  - external/rzk-formalizations/src/categories/99zzq-naturality-prism.rzk.md::prism-pasting-path
  - external/rzk-formalizations/src/categories/99zzq-naturality-prism.rzk.md::prism-square-path-agrees-with-pasting
  - external/rzk-formalizations/src/categories/99zzr-zero-naturality-factorization.rzk.md::zero-composition-prism
  - external/rzk-formalizations/src/categories/99zzr-zero-naturality-factorization.rzk.md::zero-naturality-path-from-contractions
  - external/rzk-formalizations/src/categories/99zzr-zero-naturality-factorization.rzk.md::zero-naturality-path-agrees-with-contractions
  - external/rzk-formalizations/src/categories/99zzs-zero-naturality-absorption.rzk.md::segal-associator-middle-identity-coherence
  - external/rzk-formalizations/src/categories/99zzs-zero-naturality-absorption.rzk.md::zero-naturality-path-agrees-with-absorption
  - external/rzk-formalizations/src/categories/99zzt-loop-map-by-absorption.rzk.md::chosen-loop-map-zero-comparison-is-reverse-absorption
  - external/rzk-formalizations/src/categories/99zzt-loop-map-by-absorption.rzk.md::represented-path-of-chosen-loop-map-via-absorption
  - external/rzk-formalizations/src/categories/99zzu-pointed-boundary-fiber.rzk.md::pointed-fiber-boundary
  - external/rzk-formalizations/src/categories/99zzu-pointed-boundary-fiber.rzk.md::equiv-pointed-fiber-boundary-to-source-loops
  - external/rzk-formalizations/src/categories/99zzu-pointed-boundary-fiber.rzk.md::source-loop-to-pointed-fiber-boundary-fiber
  - external/rzk-formalizations/src/categories/99zzu-pointed-boundary-fiber.rzk.md::is-equiv-source-loop-to-pointed-fiber-boundary-fiber
  - external/rzk-formalizations/src/categories/99zzv-actual-loop-second-fiber.rzk.md::represented-chosen-loop-map-second-fiber
  - external/rzk-formalizations/src/categories/99zzw-loop-arrow-by-absorption.rzk.md::represented-path-loop-arrow-basepoint-is-reverse-absorption
  - external/rzk-formalizations/src/categories/99zzw-loop-arrow-by-absorption.rzk.md::represented-path-in-loop-square-via-precomposition-absorption
  - external/rzk-formalizations/src/categories/99zzx-composite-precomposition-absorption.rzk.md::zero-factorization-at-canonical-initial-leg
  - external/rzk-formalizations/src/categories/99zzx-composite-precomposition-absorption.rzk.md::whisker-zero-factorization-at-canonical-initial-leg
  - external/rzk-formalizations/src/categories/99zzx-composite-precomposition-absorption.rzk.md::precompose-zero-morphism-composite
  - external/rzk-formalizations/src/categories/99zzy-represented-loop-precomposition.rzk.md::ap-conjugate-loop-along-path
  - external/rzk-formalizations/src/categories/99zzy-represented-loop-precomposition.rzk.md::represented-path-in-loop-square-precomposition
  - external/rzk-formalizations/src/categories/99zzz-zero-absorption-interchange.rzk.md::zero-factorization-at-canonical-terminal-leg
  - external/rzk-formalizations/src/categories/99zzz-zero-absorption-interchange.rzk.md::compare-whiskered-absorption-routes
  - external/rzk-formalizations/src/categories/99zzz-zero-absorption-interchange.rzk.md::zero-absorption-interchange
  - external/rzk-formalizations/src/categories/99zzza-loop-action-at-test.rzk.md::compose-conjugated-ap-loops
  - external/rzk-formalizations/src/categories/99zzza-loop-action-at-test.rzk.md::conjugated-ap-loops-agree-for-homotopy
  - external/rzk-formalizations/src/categories/99zzza-loop-action-at-test.rzk.md::represented-path-of-chosen-loop-map-at-test
  - external/rzk-formalizations/src/categories/99zzzb-realize-pointed-fiber-boundary.rzk.md::first-transport-fiber-over-target
  - external/rzk-formalizations/src/categories/99zzzb-realize-pointed-fiber-boundary.rzk.md::first-equiv-hom-fiber-is-postcomposition
  - external/rzk-formalizations/src/categories/99zzzb-realize-pointed-fiber-boundary.rzk.md::realize-pointed-boundary-in-fiber
  - external/rzk-formalizations/src/categories/99zzzb-realize-pointed-fiber-boundary.rzk.md::realize-chosen-loop-boundary-in-fiber
  - external/rzk-formalizations/src/categories/99zzzc-fiber-classifier-computation.rzk.md::transport-fiber-over-target-computation
  - external/rzk-formalizations/src/categories/99zzzc-fiber-classifier-computation.rzk.md::equiv-hom-fiber-computation-by-absorption
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::path-in-homotopy-fiber-from-source-path
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::precompose-representable-fiber-data
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::equiv-hom-fiber-precomposition
  - external/rzk-formalizations/src/categories/99zzze-boundary-at-test.rzk.md::append-loop-before-basepoint-change
  - external/rzk-formalizations/src/categories/99zzze-boundary-at-test.rzk.md::precompose-pointed-fiber-boundary
  - external/rzk-formalizations/src/categories/99zzze-boundary-at-test.rzk.md::represented-chosen-loop-boundary-at-test
  - external/rzk-formalizations/src/categories/99zzzf-actual-loop-boundary-null.rzk.md::conjugate-reflexive-loop
  - external/rzk-formalizations/src/categories/99zzzf-actual-loop-boundary-null.rzk.md::equiv-hom-fiber-classifies-zero
  - external/rzk-formalizations/src/categories/99zzzf-actual-loop-boundary-null.rzk.md::chosen-loop-map-followed-by-boundary-is-zero
  - external/rzk-formalizations/src/categories/99v-fiber-squares.rzk.md::fiber-square-cone-contraction
  - external/rzk-formalizations/src/categories/99v-fiber-squares.rzk.md::classify-hom-of-zero-square
  - external/rzk-formalizations/src/categories/99v-fiber-squares.rzk.md::iff-fiber-square-and-classifier-equiv
  - external/rzk-formalizations/src/categories/99zzzc-fiber-classifier-computation.rzk.md::classify-hom-of-zero-square-by-absorption
  - external/rzk-formalizations/src/categories/99zzzg-loop-boundary-fiber-tests.rzk.md::equiv-boundary-test-fiber-to-second-fiber
  - external/rzk-formalizations/src/categories/99zzzg-loop-boundary-fiber-tests.rzk.md::equiv-hom-chosen-loop-to-boundary-test-fiber
  - external/rzk-formalizations/src/categories/99zzzg-loop-boundary-fiber-tests.rzk.md::equiv-hom-chosen-loop-to-boundary-test-fiber-projection
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::classify-hom-of-zero-square-precomposition
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::classify-hom-of-zero-square-from-identity
  - external/rzk-formalizations/src/categories/99zzzd-fiber-classifier-precomposition.rzk.md::is-fiber-square-from-representable-comparison-at-identity
  - external/rzk-formalizations/src/categories/99zzzh-zero-square-identity-pair.rzk.md::segal-associator-left-identity-coherence
  - external/rzk-formalizations/src/categories/99zzzh-zero-square-identity-pair.rzk.md::precompose-zero-morphism-at-identity
  - external/rzk-formalizations/src/categories/99zzzh-zero-square-identity-pair.rzk.md::classify-hom-of-zero-square-at-identity
  - external/rzk-formalizations/src/categories/99zzzi-chosen-loop-boundary-generator.rzk.md::chosen-loop-boundary-identity-data
  - external/rzk-formalizations/src/categories/99zzzi-chosen-loop-boundary-generator.rzk.md::chosen-loop-boundary-square-from-identity-determined-tests
  - external/rzk-formalizations/src/categories/99zzzi-chosen-loop-boundary-generator.rzk.md::chosen-loop-boundary-tests-are-identity-determined
  - external/rzk-formalizations/src/categories/99zzzi-chosen-loop-boundary-generator.rzk.md::chosen-loop-boundary-fiber-square
  - external/rzk-formalizations/src/categories/99zzzj-actual-boundary-test-inclusion.rzk.md::equiv-family-to-first-projection-fiber
  - external/rzk-formalizations/src/categories/99zzzj-actual-boundary-test-inclusion.rzk.md::equiv-fiber-inclusion-at-test-to-first-projection
  - external/rzk-formalizations/src/categories/99zzzj-actual-boundary-test-inclusion.rzk.md::equiv-hom-chosen-loop-to-inclusion-test-fiber
  - external/rzk-formalizations/src/categories/99zzzj-actual-boundary-test-inclusion.rzk.md::equiv-hom-chosen-loop-to-inclusion-test-fiber-projection
  - external/rzk-formalizations/src/categories/99zzzk-boundary-fiber-of-inclusion.rzk.md::zero-square-test-fiber
  - external/rzk-formalizations/src/categories/99zzzk-boundary-fiber-of-inclusion.rzk.md::zero-square-test-equivalence-identity-data
  - external/rzk-formalizations/src/categories/99zzzk-boundary-fiber-of-inclusion.rzk.md::zero-square-test-equivalence-determined-by-identity
  - external/rzk-formalizations/src/categories/99zzzk-boundary-fiber-of-inclusion.rzk.md::fiber-square-from-test-equivalence-with-actual-leg
  - external/rzk-formalizations/src/categories/99zzzk-boundary-fiber-of-inclusion.rzk.md::realized-chosen-loop-boundary-is-fiber-of-inclusion
  - external/rzk-formalizations/src/categories/99zzzl-contravariant-pullback-cones.rzk.md::is-right-fibration-total-map-between-contravariant-families
  - external/rzk-formalizations/src/categories/99zzzl-contravariant-pullback-cones.rzk.md::is-contravariant-fibers-of-right-fibration
  - external/rzk-formalizations/src/categories/99zzzl-contravariant-pullback-cones.rzk.md::is-contravariant-fiberwise-fibers-over-total-type
  - external/rzk-formalizations/src/categories/99zzzl-contravariant-pullback-cones.rzk.md::is-contravariant-sum-over-contravariant-family
  - external/rzk-formalizations/src/categories/99zzzl-contravariant-pullback-cones.rzk.md::is-contravariant-pullback-hom-cones
  - external/rzk-formalizations/src/categories/99zzzm-pullback-cone-at-identity.rzk.md::path-in-homotopy-pullback-from-leg-paths
  - external/rzk-formalizations/src/categories/99zzzm-pullback-cone-at-identity.rzk.md::restrict-hom-to-pullback-cone-at-identity
  - external/rzk-formalizations/src/categories/99zzzn-recognize-actual-pullbacks.rzk.md::pullback-test-equivalence-identity-data
  - external/rzk-formalizations/src/categories/99zzzn-recognize-actual-pullbacks.rzk.md::pullback-square-from-test-equivalence-with-actual-legs
  - external/rzk-formalizations/src/categories/99zzzo-simultaneous-span-fiber.rzk.md::simultaneous-zero-fiber-tests
  - external/rzk-formalizations/src/categories/99zzzo-simultaneous-span-fiber.rzk.md::equiv-hom-mixed-span-fiber-to-simultaneous-tests
  - external/rzk-formalizations/src/categories/99zzzo-simultaneous-span-fiber.rzk.md::equiv-hom-mixed-span-fiber-first-projection
  - external/rzk-formalizations/src/categories/99zzzp-mixed-span-loop-boundaries.rzk.md::realize-family-in-representable-test-equivalences
  - external/rzk-formalizations/src/categories/99zzzp-mixed-span-loop-boundaries.rzk.md::first-mixed-span-boundary-test
  - external/rzk-formalizations/src/categories/99zzzp-mixed-span-loop-boundaries.rzk.md::second-mixed-span-boundary-test
  - external/rzk-formalizations/src/categories/99zzzp-mixed-span-loop-boundaries.rzk.md::realized-first-mixed-span-boundary
  - external/rzk-formalizations/src/categories/99zzzp-mixed-span-loop-boundaries.rzk.md::realized-second-mixed-span-boundary
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::equiv-component-paths-of-product
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::equiv-transport-component-paths-of-product
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::transport-fiber-source-with-trailing-loop
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-pointed-fiber
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::first-simultaneous-loop-boundary
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::second-simultaneous-loop-boundary
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-loop-boundary-cones
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-loop-first-coordinate
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-loop-second-coordinate
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::equiv-simultaneous-boundary-path-to-coordinates
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::equiv-simultaneous-loop-boundary-cones-to-loops
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-source-loop-coordinate-data
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::source-loop-to-simultaneous-boundary-cone
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::simultaneous-boundary-cone-source-loop-roundtrip
  - external/rzk-formalizations/src/categories/99zzzq-simultaneous-fiber-loop-pullback.rzk.md::is-equiv-source-loop-to-simultaneous-boundary-cone
  - external/rzk-formalizations/src/categories/99zzzr-actual-chosen-loop-span-pullback.rzk.md::equiv-hom-to-chosen-loop-path-at-test
  - external/rzk-formalizations/src/categories/99zzzr-actual-chosen-loop-span-pullback.rzk.md::actual-loop-span-test-equivalence
  - external/rzk-formalizations/src/categories/99zzzr-actual-chosen-loop-span-pullback.rzk.md::actual-chosen-loop-span-pullback
  - external/rzk-formalizations/src/categories/99zzzs-span-completion-from-loop-equivalence.rzk.md::chosen-span-pullback-completion-from-loop-equivalence
  - external/rzk-formalizations/src/categories/99zzzt-mixed-fiber-recovery.rzk.md::equiv-simultaneous-fiber-of-pullback-to-base-path
  - external/rzk-formalizations/src/categories/99zzzt-mixed-fiber-recovery.rzk.md::equiv-hom-mixed-span-fiber-to-loop-tests-of-pullback
  - external/rzk-formalizations/src/categories/99zzzu-mixed-fiber-recovery-isomorphism.rzk.md::isomorphism-from-contravariant-representable-equivalences
  - external/rzk-formalizations/src/categories/99zzzu-mixed-fiber-recovery-isomorphism.rzk.md::mixed-span-fiber-loop-of-pullback-target-isomorphism
  - external/rzk-formalizations/src/categories/99zzzv-postcompose-zero-coherence.rzk.md::postcompose-zero-morphism-by-initial-contraction
  - external/rzk-formalizations/src/categories/99zzzv-postcompose-zero-coherence.rzk.md::postcompose-zero-morphism-path-naturality
  - external/rzk-formalizations/src/categories/99zzzv-postcompose-zero-coherence.rzk.md::postcompose-zero-morphism-composite
  - external/rzk-formalizations/src/categories/99zzzw-pullback-cone-at-zero.rzk.md::concat-zig-zag-with-right-leg
  - external/rzk-formalizations/src/categories/99zzzw-pullback-cone-at-zero.rzk.md::compare-cone-path-along-zero-absorptions
  - external/rzk-formalizations/src/categories/99zzzw-pullback-cone-at-zero.rzk.md::restrict-hom-to-pullback-cone-at-zero
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::simultaneous-fiber-to-base-path-computation
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::recovered-loop-of-simultaneous-test
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::recovered-loop-of-simultaneous-test-agrees
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::recovered-loop-of-zero-test
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::recovered-loop-of-first-mixed-span-boundary-test
  - external/rzk-formalizations/src/categories/99zzzx-simultaneous-base-path.rzk.md::recovered-loop-of-second-mixed-span-boundary-test
  - external/rzk-formalizations/src/categories/99zzzy-oriented-loop-recovery.rzk.md::reverse-conjugate-of-reversed-loop
  - external/rzk-formalizations/src/categories/99zzzy-oriented-loop-recovery.rzk.md::oriented-mixed-span-fiber-loop-of-pullback-target-isomorphism
  - external/rzk-formalizations/src/categories/99zzzy-oriented-loop-recovery.rzk.md::oriented-loop-recovery-agrees-with-leg-at-identity
  - external/rzk-formalizations/src/categories/99zzzy-oriented-loop-recovery.rzk.md::oriented-mixed-span-fiber-loop-of-pullback-target-isomorphism-on-legs
  - external/rzk-formalizations/src/categories/99zzzz-completion-cospan-recovery.rzk.md::path-of-dependent-product-elements
  - external/rzk-formalizations/src/categories/99zzzz-completion-cospan-recovery.rzk.md::transport-hom-along-rezk-isomorphism
  - external/rzk-formalizations/src/categories/99zzzz-completion-cospan-recovery.rzk.md::outgoing-cospan
  - external/rzk-formalizations/src/categories/99zzzz-completion-cospan-recovery.rzk.md::equiv-outgoing-cospan-is-equiv
  - external/rzk-formalizations/src/categories/99zzzz-completion-cospan-recovery.rzk.md::actual-outgoing-cospan-of-chosen-completion-agrees
  - external/rzk-formalizations/src/categories/99zzzzz-completion-equivalence.rzk.md::is-prop-bi-invertibility
  - external/rzk-formalizations/src/categories/99zzzzz-completion-equivalence.rzk.md::actual-pullback-completion-type
  - external/rzk-formalizations/src/categories/99zzzzz-completion-equivalence.rzk.md::is-prop-is-pullback-span-cocone
  - external/rzk-formalizations/src/categories/99zzzzz-completion-equivalence.rzk.md::equiv-actual-pullback-completion-types
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::segal-associator-right-identity-coherence
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::postcompose-span-cocone-with-arrow
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::postcompose-span-cocone-with-identity
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::transport-span-cocone-along-target-path
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::transport-span-cocone-along-rezk-isomorphism
  - external/rzk-formalizations/src/categories/99zzzzzz-square-target-transport.rzk.md::is-pullback-postcompose-span-cocone-along-rezk-isomorphism
  - external/rzk-formalizations/src/categories/99zzzzzzz-normalized-loop-cocone.rzk.md::span-cocone-with-prescribed-transported-legs
  - external/rzk-formalizations/src/categories/99zzzzzzz-normalized-loop-cocone.rzk.md::normalized-supplied-looped-pullback-cocone
lean_refs:
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InternalHomPushout.lean::isPullback_pre_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InternalHomPushout.lean::quasicategoryIsofibrations_pre_of_mono
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCorePullbacks.lean::isPullback_equivalenceCoreMap_of_fibration
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCorePullbacks.lean::isPullback_equivalenceCoreMap_of_quasicategoryIsofibrations
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreIsoClasses.lean::bijective_hoIsoClasses_equivalenceCore_inclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreIsoClasses.lean::bijective_hoIsoClasses_of_rlp_equivalenceCoreMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreCategoricalEquivalence.lean::exists_coherentCylinder_of_functionSpaceIsoClass_eq
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreCategoricalEquivalence.lean::homotopy_equivalenceCoreMap_of_coherentCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreCategoricalEquivalence.lean::hasSimplicialHomotopyInverse_equivalenceCoreMap_of_categoricalEquivalences
  - external/lean-formalizations/LeanFormalizations/Quasicategories/EquivalenceCoreCategoricalEquivalence.lean::rlp_monomorphisms_equivalenceCoreMap_of_categoricalEquivalences
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderLeft
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::fixedSourceArrowsMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::fixedSourceArrowsMap_onCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::fixedSourceArrowsFunctor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderHomEquiv_onCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderAdjunction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderAdjunction_homEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinAdjunction.lean::pointFatJoinUnderLeft_preservesColimits
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardFatPointJoinEquivalence.lean::categoricalEquivalences_of_vertex_constant_deformation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardFatPointJoinEquivalence.lean::categoricalEquivalences_pointFatJoinComparison_stdSimplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/VertexConstantInverseTriangle.lean::exists_leftInverseTriangle_of_vertex_constant_homotopy
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornPrismAttachment.lean::firstOuterTwoHornPrismHornCorner_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/VertexConstantFirstOuterHorn.lean::exists_firstOuterTwoHorn_extension_of_vertex_constant
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornRelativeSkeleton.lean::exists_firstOuterTwoHorn_extension_of_mono_surjective_vertices
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornSkeletalStage.lean::exists_firstOuterTwoHorn_extension_of_attach_family
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornPrismAttachment.lean::firstOuterTwoHornPrismHornCorner
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FirstOuterHornPrismAttachment.lean::exists_firstOuterTwoHorn_extension_of_attach
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::prefixCylinderDeformation_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdSection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdSection_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdDeformation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdDeformation_onCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdDeformation_onPoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinDeformation.lean::pointFatJoinStdDeformation_onVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::prefixPointJoinCylinderSection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::prefixPointJoinCylinderSection_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::prefixCylinderDeformation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::upper_prefixCylinderDeformation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::cylinderToPrefixJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::leftCylinderEndpoint_zero_cylinderToPrefixJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::leftCylinderEndpoint_one_cylinderToPrefixJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::cylinderToPrefixJoin_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::cylinderToPrefixJoin_stdSimplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinPoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinComparison_onCylinder
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinComparison_onPoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PointFatJoinComparison.lean::pointFatJoinComparison_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::cylinderMappingFiberHomEquiv_uncurry
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsHomEquiv_uncurry
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::pointUndercategoryToFixedSourceArrows
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::pointUndercategoryToFixedSourceArrows_computation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::pointUndercategoryToFixedSourceArrows_target
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::fixedSourceTargetFiberIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::pointUndercategoryToFixedSourceArrowsFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::pointUndercategoryToFixedSourceArrowsFiber_comp_iso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiberKan.lean::exists_cylinder_firstHornExtension_fixedSource
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrows
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsInclusion
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsHomEquiv_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::fixedSourceArrowsHomEquiv_target
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::isPullback_fixedSourceArrowsTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FixedSourceArrows.lean::leftFibrations_fixedSourceArrowsTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiberKan.lean::cylinderMappingFiber_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::isSplitEpi_cylinderToSuffixPointJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::isSplitEpi_cylinderToPrefixPointJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::mono_rightMappingSpaceToCylinderFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::mono_leftMappingSpaceToCylinderFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderEndpointInnerFibration.lean::innerFibration_arrowEndpoints
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderEndpointInnerFibration.lean::cylinderMappingFiber_quasicategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::leftMappingSpaceHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::leftMappingSpaceHomEquiv_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::rightMappingSpaceToCylinderFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::leftMappingSpaceToCylinderFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::rightMappingSpaceToCylinderFiber_computation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceCylinderComparison.lean::leftMappingSpaceToCylinderFiber_computation
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToJoinBlocks
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::leftCylinderEndpoint_zero_cylinderToJoinBlocks
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::leftCylinderEndpoint_one_cylinderToJoinBlocks
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToJoinBlocks_precomp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToJoinBlocks_postcomp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToSuffixPointJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToPrefixPointJoin
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToSuffixPointJoin_endpoints
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToPrefixPointJoin_endpoints
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToSuffixPointJoin_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StandardCylinderPointJoin.lean::cylinderToPrefixPointJoin_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::leftCylinderEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::arrowEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::curry_arrowEndpoint
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::arrowEndpoints
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::cylinderMappingFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::cylinderMappingFiberHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CylinderMappingFiber.lean::cylinderMappingFiberHomEquiv_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeToTarget_eq_coneFiberRestrictTo
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::loopCospanConeFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::loopCospanConeFiberToFirst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::loopCospanConeFiberToSecond
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::isPullback_loopCospanConeFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::fibration_loopCospanConeFiberToFirst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::fibration_loopCospanConeFiberToSecond
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::rightMappingSpaceOverEdge_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::loopCospanConeFiber_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LoopCospanConeFibers.lean::exists_loopConeRepresentableKanPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneOvercategoryRestriction.lean::rightFibrations_leftJoinExtensionsRestrict_of_mono
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightFibrations_rightMappingSpaceOverEdgeToTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdge_terminal_rlp_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightEdgeConeFibrations.lean::fibration_rightMappingSpaceOverEdgeToTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::leftJoinExtensionsRestrictTo
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::leftJoinExtensionsRestrictTo_app_right
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::leftJoinExtensionsRestrictTo_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::isPullback_leftJoinExtensionsRestrictTo_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::coneFiberRestrictTo
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::coneFiberRestrictTo_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::coneFiberRestrictTo_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeFibersPushouts.lean::isPullback_coneFiberRestrictTo_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::fibration_suspensionSpanCoconeFiberToFirst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::fibration_suspensionSpanCoconeFiberToSecond
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::leftMappingSpaceOverEdge_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::suspensionSpanCoconeFiber_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::exists_suspensionCoconeRepresentableKanPullback
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneOvercategoryRestriction.lean::rlp_monomorphisms_joinExtensionsRestrict_of_rightAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::leftMappingSpaceOverEdgeToTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::rlp_monomorphisms_leftMappingSpaceOverEdgeToTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::leftMappingSpaceOverEdge_terminal_rlp_of_isInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftMappingSpaceContractions.lean::leftMappingSpace_terminal_rlp_of_isInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftMappingSpaceContractions.lean::leftMappingSpace_terminal_rlp_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::leftMappingSpaceOverEdge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::leftMappingSpaceOverEdgeToSource
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::fibration_leftMappingSpaceOverEdgeToSource
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::suspensionSpanCoconeFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::suspensionSpanCoconeFiberToFirst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::suspensionSpanCoconeFiberToSecond
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionCoconeFibers.lean::isPullback_suspensionSpanCoconeFiber
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoconeFibersPushouts.lean::isPullback_joinExtensionsRestrictTo_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoconeFibersPushouts.lean::coconeFiberRestrictTo_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoconeFibersPushouts.lean::coconeFiberRestrictTo_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoconeFibersPushouts.lean::isPullback_coconeFiberRestrictTo_of_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpacesKan.lean::rightMappingSpace_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpacesKan.lean::leftMappingSpace_kanComplex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceDuality.lean::oppositePointUndercategoryIso_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceDuality.lean::leftMappingSpaceOpIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceDuality.lean::leftMappingSpaceOpIso_hom_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/MappingSpaceDuality.lean::leftMappingSpaceOpIso_hom_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::leftMappingSpace
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::colimitCoconeRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::colimitCoconeApexRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::rlp_colimitCoconeRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::rlp_colimitCoconeApexRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableColimitCocones.lean::exists_colimitCoconeRepresentableComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::undercategoryCoconeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::simplicialJoinInl_undercategoryCoconeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::simplicialJoinInr_undercategoryCoconeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::oppositeConeOfCocone_wholeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::joinExtensionsOpIso_hom_app_right
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::joinExtensionsOpIso_restrict
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::rlp_monomorphisms_joinExtensionsRestrict_of_op
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeVertexFiberIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeVertexFiberIso_hom_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeVertexFiberIso_hom_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeCoconeFiberIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeCoconeFiberIso_hom_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OppositeCoconeFibers.lean::oppositeCoconeFiberIso_hom_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::colimitCoconeApex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::oppositeConeOfCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::isLimitCone_oppositeConeOfCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ColimitConeOpposite.lean::limitConeApex_oppositeConeOfCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::joinExtensionsOpIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/OvercategoryOpposite.lean::joinExtensionsOpIso_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::limitConeApex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::limitConeApexRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::rlp_limitConeApexRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::limitConeApexRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::rlp_limitConeApexRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RepresentableLimitCones.lean::exists_limitConeRepresentableComparison
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneOvercategoryRestriction.lean::leftFibrations_joinExtensionsRestrict_of_mono
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LeftAnodyneOvercategoryRestriction.lean::rlp_monomorphisms_leftJoinExtensionsRestrict_of_leftAnodyne
  - external/lean-formalizations/LeanFormalizations/Quasicategories/JoinedRestrictionLifting.lean::hasLiftingProperty_leftJoinExtensionsRestrict_of_joinExtensionsRestrict
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeApexLeftAnodyne.lean::rlp_joinExtensionsPostcomp_point_of_leftFibration
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ConeApexLeftAnodyne.lean::leftAnodyneExtensions_simplicialJoinInl_point
  - external/lean-formalizations/LeanFormalizations/Quasicategories/PrefixPointJoinHorn.lean::prefixPointJoinBoundaryIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitConeRestriction.lean::limitConeRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitConeRestriction.lean::limitConeRestriction_projection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitConeRestriction.lean::rlp_limitConeRestriction
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitConeRestriction.lean::limitConeRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitConeRestriction.lean::rlp_limitConeRestrictionAtVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategory.lean::overcategoryConeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategory.lean::simplicialJoinInr_overcategoryConeDiagram
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategory.lean::iteratedOvercategoryIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/IteratedOvercategory.lean::iteratedOvercategoryIso_hom_comp_restrict
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFinal.lean::rlp_leftJoinExtensionsProjection_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdge
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeToSource
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeToTarget
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rlp_rightMappingSpaceOverEdgeToSource
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeSection
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeSection_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpacePostcompose
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpaceOverEdgeTriangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpacePostcomposition.lean::rightMappingSpacePostcompose_triangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceZeroContraction.lean::exists_pointedContraction_of_terminal_rlp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceZeroContraction.lean::rightMappingSpace_pointedContraction_fromZero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceZeroContraction.lean::rightMappingSpace_pointedContraction_toZero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFinal.lean::rightMappingSpace_boundaryFilling_of_isInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFinal.lean::rightMappingSpace_terminal_rlp_of_isInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFinal.lean::rightMappingSpace_boundaryFilling_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceFinal.lean::rightMappingSpace_terminal_rlp_of_isFinal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinBoundaryPushout.lean::suffixPointJoinBoundaryToBoundary
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinBoundaryPushout.lean::suffixPointJoinBaseToBoundary
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinBoundaryPushout.lean::suffixPointJoinBoundary_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceEdgeInverses.lean::rightMappingSpaceEdgeInvStruct
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceHorns.lean::rightMappingSpace_rightHornFilling
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHornPushout.lean::suffixPointJoinHornToHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHornPushout.lean::suffixPointJoinBaseToHorn
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHornPushout.lean::suffixPointJoinHorn_isPushout
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHorn.lean::suffixPointJoinStdIso_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHorn.lean::suffixPointJoinStdIso_map_delta
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHorn.lean::suffixPointJoinHorn_image
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuffixPointJoinHorn.lean::suffixPointJoinHorn_sup_base
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroEdges.lean::ZeroEdgeFactorization
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroEdges.lean::zeroEdgeFactorization
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroEdges.lean::rightMappingSpaceZeroVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ZeroEdges.lean::rightMappingSpaceVertexEquiv_zeroVertex
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceProducts.lean::rightMappingSpaceProductIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceProducts.lean::rightMappingSpaceProductIso_hom_fst
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaceProducts.lean::rightMappingSpaceProductIso_hom_snd
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceMap
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceMap_homEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceMap_id
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceMap_comp
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceHomEquiv_naturality
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceVertexEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpace
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::homFiberAtVertexEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/RightMappingSpaces.lean::rightMappingSpaceHomEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionLoopSquares.lean::loopCospan_legs
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionLoopSquares.lean::suspensionSpan_legs
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionLoopSquares.lean::IsStableQuasicategory.exists_loopSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SuspensionLoopSquares.lean::IsStableQuasicategory.exists_suspensionSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::PreservesZeroVertices
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::PreservesPullbackSquares
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::PreservesPushoutSquares
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::IsExactFunctor
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::isExactFunctor_iff_preservesPullbacks
  - external/lean-formalizations/LeanFormalizations/Quasicategories/ExactFunctors.lean::isExactFunctor_iff_preservesPushouts
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StableQuasicategories.lean::IsStableQuasicategory
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StableQuasicategories.lean::IsStableQuasicategory.exists_bicartesianCone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/StableQuasicategories.lean::IsStableQuasicategory.exists_bicartesianCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::squareConeEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::squareCoconeEquiv
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::IsPullbackSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::IsPushoutSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::isPullbackSquare_iff_isLimitCone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareLimits.lean::isPushoutSquare_iff_isColimitCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareShapes.lean::isPushout_cospanCone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareShapes.lean::isPushout_spanCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareShapes.lean::fiberCofiberSquareShapeIso
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareShapes.lean::fiberCofiberSquareShapeIso_first_triangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CoherentSquareShapes.lean::fiberCofiberSquareShapeIso_second_triangle
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDiagonals.lean::simplicialJoinPoint_target_diagonal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinDiagonals.lean::simplicialJoinSource_point_diagonal
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinPushouts.lean::simplicialJoinRight_preservesPushouts
  - external/lean-formalizations/LeanFormalizations/Quasicategories/SimplicialJoinPushouts.lean::simplicialJoinLeft_preservesPushouts
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsInitial
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::isInitial_iff_boundary
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsZero
  - external/lean-formalizations/LeanFormalizations/Quasicategories/InitialObjects.lean::IsPointed
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitCones.lean::IsLimitCone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/LimitCones.lean::IsColimitCocone
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FiberSquares.lean::IsFiberSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/FiberSquares.lean::IsCofiberSquare
  - external/lean-formalizations/LeanFormalizations/Quasicategories/CategoricalAnodynePushouts.lean::categoricalAnodyneExtensions_of_isPushout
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
| Fiber squares and the representable fiber condition. Lurie, *Higher Algebra*, Definitions 1.1.1.4 and 1.1.1.6. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 4.1.5. | `is-fiber-square-with-zero-object` tests the pullback against all representables. `equiv-hom-fiber-is-fiber-square` identifies each hom type into the fiber with the homotopy fiber of postcomposition over the canonical zero morphism. [rzk-formalizations#4](https://github.com/higher-category-formalization/rzk-formalizations/pull/4) | `IsFiberSquare` specializes `IsLimitCone` to the outer horn with common target and fixes the lower-left vertex to be zero. `IsFiberSquare.exists_comparison` produces an edge to the fiber cone in the slice. [lean-formalizations#51](https://github.com/higher-category-formalization/lean-formalizations/pull/51) | Rzk uses a Segal type, explicit `ExtExt`, a chosen zero object, a specified nullhomotopy and the pullback condition for the square. Lean uses the coherent join cone of a horn in the same universe as the ambient simplicial set, with the categorical interpretation on quasicategories. |
| Cofiber squares. Lurie, *Higher Algebra*, Definitions 1.1.1.4 and 1.1.1.6. Cnossen, *Stable Homotopy Theory and Higher Algebra*, Definition 4.1.5. | `is-cofiber-square-with-zero-object` uses the shared representable pushout condition. `equiv-hom-cofiber-is-cofiber-square` identifies each hom type out of the cofiber with the homotopy fiber of precomposition over the canonical zero morphism. [rzk-formalizations#6](https://github.com/higher-category-formalization/rzk-formalizations/pull/6) | `IsCofiberSquare` specializes `IsColimitCocone` to the outer horn with common source and fixes the lower-left vertex to be zero. `IsCofiberSquare.exists_comparison` produces an edge from the cofiber cocone in the slice. [lean-formalizations#51](https://github.com/higher-category-formalization/lean-formalizations/pull/51) | Rzk uses a Segal type, explicit `ExtExt`, a chosen zero object, a specified nullhomotopy and the pushout condition for the square. Lean uses the dual join cocone formulation with the same universe convention. |

For chosen suspension and loop squares at every object, `is-transposing-adj-suspension-loop` identifies the two hom types by reducing both to the loops at the canonical zero morphism. Its inputs are a Segal type, `ExtExt`, a chosen zero object and both families of square witnesses, including their specified nullhomotopies. Cnossen, Definition 4.1.6 and Lemmas 2.4.8 and 4.1.7. [rzk-formalizations#7](https://github.com/higher-category-formalization/rzk-formalizations/pull/7)

The Rzk `has-chosen-stable-structure` packages choices of fiber and cofiber squares for each arrow in a Segal type with `ExtExt` and a chosen zero object. It includes both implications between the two universal properties for the same specified nullhomotopy. `extend-morphism-to-exact-triangles` constructs exact triangles with the prescribed arrow as right leg and as top leg. Lurie HA, Definition 1.1.1.9. Cnossen, Definition 4.2.1. [rzk-formalizations#8](https://github.com/higher-category-formalization/rzk-formalizations/pull/8) · [Chosen-data comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/104)

For the HA-W2 stability-to-equivalence direction, `iso-to-loop-of-suspension` and `iso-from-suspension-of-loop` prove the objectwise isomorphisms $X\cong\Omega\Sigma X$ and $\Sigma\Omega Y\cong Y$. Each uses a Segal type with `ExtExt`, a chosen zero object and stable structure, and the specified suspension and loop squares. Stability preserves both squares’ coherence. Contravariant Yoneda identifies the represented loop objects, and covariant Yoneda identifies the representing suspension objects. Cnossen, Theorem 4.2.2. [rzk-formalizations#9](https://github.com/higher-category-formalization/rzk-formalizations/pull/9) · [rzk-formalizations#10](https://github.com/higher-category-formalization/rzk-formalizations/pull/10)

`is-equiv-suspension-chosen-stable-rezk` turns the two objectwise isomorphisms into inverse homotopies by Rezk completeness. It proves that the chosen suspension $S$ is an equivalence with the supplied loop function $O$ as inverse, assuming `ExtExt`, a Rezk type with a chosen zero object and chosen stable structure, and chosen suspension and loop squares at every object. Cnossen, Theorem 4.2.2. Lurie HA §1.1.2. [rzk-formalizations#11](https://github.com/higher-category-formalization/rzk-formalizations/pull/11)

For the exactness part of HA-W2, `ap-hom-zero-morphism` shows that a map of Segal types taking a specified zero object $z$ to a zero object $Fz$ sends each canonical zero morphism through $z$ to the canonical zero morphism through $Fz$. It uses the target Segal composition witness and zero-morphism factorization without additional extensionality or completeness premises. This supplies the comparison for image nullhomotopies. Cnossen, Proposition 4.2.5. Lurie HA, Proposition 1.1.4.1. [rzk-formalizations#12](https://github.com/higher-category-formalization/rzk-formalizations/pull/12)

`ap-hom-nullhomotopy` takes the specified path from a composite to zero to a path between the target composite and the zero through the image zero object. It applies the induced map on homs to the supplied path and uses the composite and zero comparisons at its endpoints. It needs Segal structures and the zero-object witnesses in the source and target. Cnossen, Definition 4.1.5 and Proposition 4.2.5. Lurie HA, Definitions 1.1.1.6 and 1.1.1.9 and Proposition 1.1.4.1. [rzk-formalizations#13](https://github.com/higher-category-formalization/rzk-formalizations/pull/13)

`iff-preserves-fiber-squares-exact-triangles` and `iff-preserves-cofiber-squares-exact-triangles` relate the zero-corner preservation conditions. The map carries the chosen source zero to the image zero. Both types are Segal with `ExtExt` and chosen stable structures. Each comparison uses the actual source path and its image from `ap-hom-nullhomotopy`. This gives the zero-corner part of Cnossen, Proposition 4.2.5 and Lurie HA, Proposition 1.1.4.1. [rzk-formalizations#14](https://github.com/higher-category-formalization/rzk-formalizations/pull/14)

`iff-pullback-pushout-at-zero-corner` extends the chosen stability comparison to arbitrary incident legs at the chosen lower-left zero object in a Segal type with `ExtExt`. It transports the family of comparisons along the path of leg pairs, using contractibility of the two hom types, and evaluates at the supplied commutativity path. Both properties concern that square. Lurie HA, Definition 1.1.1.9. Cnossen, Definition 4.2.1. [rzk-formalizations#15](https://github.com/higher-category-formalization/rzk-formalizations/pull/15)

`has-chosen-bicartesian-square-structure` packages chosen pullbacks and pushouts of every cospan and span and agreement of the two properties on each coherent square, for a Segal type with `ExtExt`. With a chosen zero, `has-chosen-stable-structure-from-bicartesian-squares` obtains the chosen stable structure, transporting each incident zero leg with the dependent path and universal property. This is the chosen-data direction of Cnossen, Theorem 4.2.2(1) to (2), and Lurie HA, Proposition 1.1.3.4. [rzk-formalizations#16](https://github.com/higher-category-formalization/rzk-formalizations/pull/16)

`chosen-suspension-square-from-stability` and `chosen-loop-square-from-stability` use the canonical arrows into and out of the chosen zero and transport the dependent coherence and universal property to the other canonical leg. For a Rezk type with `ExtExt` and chosen stability, `chosen-suspension-equivalence-from-stability` constructs both functions and proves suspension is an equivalence. Its two inverse maps are the constructed loop. Cnossen, Definition 4.1.6 and Theorem 4.2.2. Lurie HA §1.1.2. [rzk-formalizations#17](https://github.com/higher-category-formalization/rzk-formalizations/pull/17)

For the HA-W2 semiadditivity prerequisites, `has-binary-product-from-pullback-over-final` and `has-binary-coproduct-from-pushout-under-initial` identify the actual projection and inclusion comparisons on hom types. In a Segal type with `ExtExt`, the common terminal or initial corner gives contractible equality fibers, and forgetting the supplied path recovers the binary product or coproduct property. Both apply at the chosen zero. Cnossen, Lemma 4.2.17. Lurie HA, Proposition 1.1.3.4. [rzk-formalizations#18](https://github.com/higher-category-formalization/rzk-formalizations/pull/18)

`coproduct-to-product-comparison` constructs the comparison in a Segal type with a chosen zero and supplied binary product and coproduct hom comparisons. The section homotopies identify the diagonal components with identity morphisms and the off-diagonal components with the canonical zero morphisms. Cnossen, Definition 4.2.15 and Lemma 4.2.17. [rzk-formalizations#19](https://github.com/higher-category-formalization/rzk-formalizations/pull/19)

The homotopy pullback of the two coordinate inclusions into a product of pointed types is contractible, and remains contractible when a target equivalence identifies two maps with these inclusions by specified paths. The Rzk proof retains the original path fiber and reduces it to the two oriented based path spaces. This gives the representable type calculation for Cnossen, Lemma 4.2.17. [rzk-formalizations#21](https://github.com/higher-category-formalization/rzk-formalizations/pull/21)

`product-coordinate-square-is-pullback-and-stable-pushout` shows that the square formed by the two coordinate inclusions of a binary product, with zero at the common source, is a pullback in a Segal type with `ExtExt`. It uses the actual representable product comparisons and the four identity and zero component paths. A chosen bicartesian square structure gives the pushout property for the same supplied coherence. Cnossen, Lemma 4.2.17. [rzk-formalizations#22](https://github.com/higher-category-formalization/rzk-formalizations/pull/22)

`is-iso-coproduct-to-product-comparison` proves that the canonical map from an arbitrary supplied binary coproduct to an arbitrary supplied binary product is an isomorphism in a Segal type with `ExtExt`, a chosen zero and a chosen bicartesian square structure. The matrix paths give the two coordinate legs, and the pushout at zero supplies a coproduct universal property on the product. The two coproduct comparisons then show that precomposition by the original map is an equivalence. Cnossen, Definition 4.2.15 and Lemma 4.2.17. [rzk-formalizations#23](https://github.com/higher-category-formalization/rzk-formalizations/pull/23)

`ap-hom-square-path` maps the supplied commutativity path of any four-leg Segal square by the action on hom types and the two Segal composition comparisons. With `ExtExt` and a chosen bicartesian square structure on both sides, preservation of either kind of universal square implies preservation of the other using the same actual image path. The square exactness criteria add preservation of all zero objects explicitly. Lean's `IsExactFunctor` uses the corresponding predicates on images of coherent simplicial squares under the stable quasicategory hypothesis. Cnossen, Proposition 4.2.5. Lurie HA, Proposition 1.1.4.1. [rzk-formalizations#24](https://github.com/higher-category-formalization/rzk-formalizations/pull/24) · [lean-formalizations#82](https://github.com/higher-category-formalization/lean-formalizations/pull/82)

The Rzk homotopy pullback pasting comparison factors the outer rectangle through the actual comparison for the left square and base change of the right square. The pasted path is the supplied right path followed by the image of the supplied left path. When the right gap map is an equivalence, the left and outer maps are equivalences together. The proof is at the level of types and functions using sHoTT total fibers. The application to representable squares is the next step in Cnossen Exercise 1.7.17 and Theorem 4.2.2(3). [rzk-formalizations#25](https://github.com/higher-category-formalization/rzk-formalizations/pull/25)

`chosen-loop-square-from-fibers` uses chosen fibers and `chosen-suspension-square-from-cofibers` uses chosen cofibers in a Segal type with `ExtExt` and a chosen zero. With both types of data, `is-transposing-adj-chosen-suspension-loop` gives the hom equivalence for the two actual selected object maps and coherent squares. The stability constructors recover these same definitions by projection. This gives the loop map used in the weaker hypothesis of Cnossen, Definition 4.1.6, Lemma 4.1.7 and Theorem 4.2.2(3). Lurie HA §1.1.2. [rzk-formalizations#26](https://github.com/higher-category-formalization/rzk-formalizations/pull/26)

`iff-square-exact-right-square-exact-segal-map` and `iff-square-exact-left-square-exact-segal-map` give the initial-object and pushout criterion and the final-object and pullback criterion for square exactness. The source and target are Segal types in the same universe with `ExtExt`, chosen zeros and chosen bicartesian square structures. Zero and initial/final preservation are related by transporting along the actual isomorphisms supplied by the chosen zeros. Cnossen, Proposition 4.2.5. Lurie HA, Proposition 1.1.4.1 for the finite-limit and finite-colimit context. [rzk-formalizations#27](https://github.com/higher-category-formalization/rzk-formalizations/pull/27)

`map-homotopy-pullback-of-cospans` maps the actual nested fiber description of a pullback along maps of all three corners. Its path is the specified left comparison, the image of the input path, and the specified right comparison in that order. If the three corner maps are equivalences, the induced map is an equivalence by the fiberwise and total-space comparisons. This is a result for types in one universe. Cnossen, Exercise 1.3.11, Definition 1.3.13 and Theorem 4.2.2. [rzk-formalizations#28](https://github.com/higher-category-formalization/rzk-formalizations/pull/28)

`iff-is-zero-object-image-is-equiv` proves that an equivalence of same-universe simplicial types with `ExtExt` preserves and reflects zero objects, via the corresponding initial and final statements. For arbitrary target test objects, preservation transports the actual hom contraction along the section path of the given equivalence. This supplies the zero comparison for the loop equivalence. Lurie HA, Definition 1.1.1.1. Cnossen, Definition 4.1.1 and Theorem 4.2.2. [rzk-formalizations#29](https://github.com/higher-category-formalization/rzk-formalizations/pull/29)

`ap-pullback-hom-cones` maps both legs of a representable pullback cone and its supplied path by the actual Segal square action. For an ambient equivalence the three induced hom maps are equivalences using `ExtExt`. The comparison for equivalent cospans then applies, with a reassociation identifying its path with the actual path of the image cone. Cnossen, Exercise 1.3.11 and Theorem 4.2.2. [rzk-formalizations#30](https://github.com/higher-category-formalization/rzk-formalizations/pull/30)

`naturality-uniqueness-comp-is-segal` proves that the chosen-to-diagonal path of the actual image triangle is the canonical composition comparison followed by the image of the original path. Path induction is in the type carrying both the diagonal and its supplied triangle. This provides the triangle-level coherence for the naturality of the representable restriction comparison in Cnossen Exercise 1.3.11 and Theorem 4.2.2. [rzk-formalizations#31](https://github.com/higher-category-formalization/rzk-formalizations/pull/31)

`associativity-path-from-tetrahedron` takes a tetrahedron with specified spine edges and computes the path between the two chosen Segal bracketings from its four actual triangular faces. With `ExtExt`, contractibility of tetrahedra on the fixed spine identifies the result with the existing Segal associator. Riehl–Shulman, Proposition 5.9 and its tetrahedron construction. This is used to compare restriction maps for Cnossen Exercise 1.3.11 and Theorem 4.2.2. [rzk-formalizations#32](https://github.com/higher-category-formalization/rzk-formalizations/pull/32)

`segal-associator-naturality` shows that a map between Segal types preserves the actual associator by the two canonical composition comparisons. The equality uses the image of the chosen tetrahedron and the fixed-spine description of the target associator. Its hypotheses are the two Segal structures and explicit `ExtExt`. This is a coherence input for comparing the restriction maps of Cnossen, Exercise 1.3.11. [rzk-formalizations#33](https://github.com/higher-category-formalization/rzk-formalizations/pull/33)

The actual nested homotopy pullback has paths with both prescribed leg projections when the two leg paths and the two commutativity paths form a commuting square. This uses identity induction for three types and two maps. See Cnossen Axiom C.2 and Remark 1.3.8 for the path data, and Exercise 1.3.11 for the representable use. [rzk-formalizations#34](https://github.com/higher-category-formalization/rzk-formalizations/pull/34)

The actual representable restriction to a pullback cone is natural under an ambient map between Segal types. The path compares the restriction of the image arrow with the image of its restriction and has the canonical composition comparisons as its two projections. The proof uses the supplied square path, the naturality of the two actual associators, and explicit extension extensionality. Cnossen, Exercise 1.3.11 and Theorem 4.2.2. [rzk-formalizations#35](https://github.com/higher-category-formalization/rzk-formalizations/pull/35)

An ambient equivalence between Segal types preserves and reflects the representable pullback property of an arbitrary specified square. The comparison uses the actual image of the square path. It cancels the hom and cone equivalences at image test objects and transports along the section path for arbitrary target tests. This uses explicit extension extensionality and supplies the preservation of pullbacks by the inverse of the loop equivalence in Cnossen Theorem 4.2.2. [rzk-formalizations#36](https://github.com/higher-category-formalization/rzk-formalizations/pull/36)

A right-hand representable pullback induces an equivalence of the actual left and outer cone types for the specified lower arrow. The map keeps the common leg and concatenates the actual right restriction path, the image of the left cone path, and the Segal associator at the lower composite. Comparing this map with restriction for the outer square is the remaining coherence step. Cnossen, Exercise 1.7.17, Lemma 1.3.15, and Theorem 4.2.2. [rzk-formalizations#37](https://github.com/higher-category-formalization/rzk-formalizations/pull/37)

Four composable arrows in a Segal type are the consecutive edges of an actual standard four-simplex. The middle shuffle evaluates a tetrahedron in the Segal arrow type, and all four spine restrictions are part of the extension type. With explicit extension extensionality this gives the actual tetrahedral faces for comparing the associativity routes in horizontal pasting. Riehl–Shulman, Corollary 5.6 and Proposition 5.9. Cnossen, Exercise 1.7.17 and Theorem 4.2.2. [rzk-formalizations#38](https://github.com/higher-category-formalization/rzk-formalizations/pull/38)

Specified paths from three original arrows to the spine of an actual tetrahedron give recursive comparisons from the two Segal bracketings to the tetrahedron’s actual long edge. The existing associator equals the zig-zag of these comparisons. This uses all three supplied paths, the four actual faces, and explicit extension extensionality. Riehl–Shulman Proposition 5.9 and Cnossen Exercise 1.7.17. [rzk-formalizations#39](https://github.com/higher-category-formalization/rzk-formalizations/pull/39)

The actual chosen Segal associator satisfies the pentagon for four specified composable arrows. The two routes, including the two whiskered associators, telescope through the actual long edge of one four-simplex. The proof uses its five actual tetrahedral faces, the Segal structure and explicit extension extensionality. Riehl–Shulman Proposition 5.9, and Cnossen Exercise 1.7.17 and Theorem 4.2.2 for pasting. [rzk-formalizations#40](https://github.com/higher-category-formalization/rzk-formalizations/pull/40)

Horizontal pasting of representable pullback squares compares the actual restrictions. The outer commutativity path uses both supplied paths. The restriction homotopy projects to the chosen associator on the upper leg and reflexivity on the shared lower leg. If the right square satisfies the representable pullback property, the left and outer ones satisfy it together. The comparison takes a Segal type with explicit extension extensionality and uses the chosen Segal pentagon. Cnossen Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#41](https://github.com/higher-category-formalization/rzk-formalizations/pull/41)

For a Segal type with explicit extension extensionality, the actual horizontal cone comparison is an equivalence on the fiber over the fixed left leg when the right square is a representable pullback. Its inverse recovers the left representable pullback from specified right and outer ones. Pasting returns the original outer arrow and path as a dependent pair. Cnossen Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#42](https://github.com/higher-category-formalization/rzk-formalizations/pull/42)

The actual chosen fibers of a composite and its second arrow form a representable pullback over the first arrow. Transposition reverses the supplied square path and preserves its representable property. Pasting and restoring the original orientation recovers the chosen zero leg and nullhomotopy as a pair. The assumptions are a chosen zero object and fibers in a Segal type with explicit extension extensionality. Cnossen Definition 4.1.5, Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#43](https://github.com/higher-category-formalization/rzk-formalizations/pull/43)

For a chosen fiber inclusion, the actual chosen loop of the target is a fiber of that inclusion. The construction transports the selected map, nullhomotopy and representable pullback property together along the initial-arrow comparison and the terminal-arrow comparison. It assumes a Segal type with explicit extension extensionality, a chosen zero object and chosen fibers. Cnossen Definitions 4.1.5 and 4.1.6 and Theorem 4.2.2. [rzk-formalizations#44](https://github.com/higher-category-formalization/rzk-formalizations/pull/44)

For a specified span, choose both fibers and the fiber of the composite of the first fiber inclusion with the second span arrow. One comparison from that composite fiber to the second fiber exhibits the representable pullback over the span apex and gives a fiber of the composite along the other side. The second proof transposes and pastes the actual paths and transports its nullhomotopy and universal property to the selected zero leg. The assumptions are a chosen zero object and chosen fibers in a Segal type with explicit extension extensionality. Cnossen Definition 4.1.5, Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#45](https://github.com/higher-category-formalization/rzk-formalizations/pull/45)

The loop comparison also accepts an actual supplied fiber square. It uses the chosen fiber of the composite from zero and the supplied square, then transports the map, nullhomotopy, and representable pullback property together to the chosen loop and canonical zero leg. The earlier chosen-fiber comparison is the specialization. Cnossen Definitions 4.1.5 and 4.1.6, Exercise 1.7.17 and Theorem 4.2.2. [rzk-formalizations#46](https://github.com/higher-category-formalization/rzk-formalizations/pull/46)

The chosen loop objects of the two targets of a span give fibers of the two actual legs from its chosen mixed fiber. The middle pullback uses the same comparison leg as the supplied fiber sequence at one loop corner. Both induced nullhomotopies and actual representable pullback properties are retained. This assumes a chosen zero object and chosen fibers in a Segal type with explicit extension extensionality. Cnossen Definitions 4.1.5 and 4.1.6 and Theorem 4.2.2. [rzk-formalizations#47](https://github.com/higher-category-formalization/rzk-formalizations/pull/47)

Pasting the left loop corner of a span with its mixed-fiber pullback gives the actual composite from the chosen loop of the first target through the mixed fiber into the first fiber as a fiber of its inclusion into the span apex. The same composite and the chosen loop square at the span apex then recover the comparison from the loop of the apex as a representable fiber. The construction uses a chosen zero object and chosen fibers in a Segal type with explicit extension extensionality. Cnossen Definitions 4.1.5 and 4.1.6, Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#48](https://github.com/higher-category-formalization/rzk-formalizations/pull/48)

The chosen span data gives an actual representable pullback whose upper, left, and right vertices are the three chosen loop objects and whose lower-right vertex is the chosen mixed fiber. The left leg and the two legs into the mixed fiber are the previously constructed maps. Transposing the actual right and outer squares and invoking fixed-leg recovery supplies the top map and its path. Comparison with the action of the loop functor is a subsequent obligation. Cnossen Definitions 4.1.5 and 4.1.6, Exercise 1.7.17, Lemma 1.3.15 and Theorem 4.2.2. [rzk-formalizations#49](https://github.com/higher-category-formalization/rzk-formalizations/pull/49)

For HA-W2, `chosen-loop-zero-naturality-path` is the actual Segal naturality square of the canonical zero maps from the chosen loops. `chosen-loop-nullhomotopy-naturality` uses extension extensionality on the specified edge to identify the two ways of whiskering the supplied loop nullhomotopies around that square. The assumptions are a Segal type, explicit extension extensionality, a chosen zero object and chosen fibers. Riehl–Shulman, Proposition 6.6. Cnossen, Definition 4.1.6 and Theorem 4.2.2. [Hub #322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/322) · [rzk-formalizations#50](https://github.com/higher-category-formalization/rzk-formalizations/pull/50)

For HA-W2, `represented-path-in-loop-square-computation` identifies the universal loop comparison with whiskering the given nullhomotopy between the associator and its reverse, then conjugating by the contraction of the hom type into zero. `is-equiv-represented-path-in-loop-square` and `eq-of-represented-paths-in-loop-square` make this formula an equivalence and give equality of arrows with equal represented paths. The assumptions are Segal structure, explicit extension extensionality, a chosen zero object and the supplied canonical-leg loop square. Cnossen, Definition 4.1.6, Lemmas 2.4.8 and 4.1.7, and Theorem 4.2.2. [Hub #329](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/329) · [rzk-formalizations#51](https://github.com/higher-category-formalization/rzk-formalizations/pull/51)

For HA-W2, `represented-path-of-chosen-loop-map` computes the represented path of the actual `ap-hom` of the chosen loop object map as postcomposition of the supplied source nullhomotopy. `chosen-loop-map-zero-comparison` gives the change of basepoint by contraction into zero, the Segal associator and the actual naturality square. The assumptions are Segal structure, explicit extension extensionality, a chosen zero object and chosen fibers. Cnossen, Definition 4.1.6, Lemma 4.1.7 and Theorem 4.2.2. [Hub #332](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/332) · [rzk-formalizations#52](https://github.com/higher-category-formalization/rzk-formalizations/pull/52)

For HA-W2, `lift-pullback-span-cocone` lifts a supplied representable pullback of the actual image of a span along an equivalence. The two original legs are fixed, and the dependent image comparison retains the two remaining legs and the specified square path after transport along the returned vertex equality. The assumptions are two Segal types in a common universe, explicit extension extensionality, an equivalence and the supplied pullback. Cnossen, Definition 1.3.13 and Theorem 4.2.2. [Hub #336](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/336) · [rzk-formalizations#53](https://github.com/higher-category-formalization/rzk-formalizations/pull/53)

For HA-W2, `tetrahedron-comparisons-agree-along-associator` identifies the comparison from the left bracketing of a fixed spine to the actual long diagonal with the Segal associator followed by the comparison from the right bracketing. The two comparisons use the actual supplied faces. The coherence assumes a Segal type and explicit extension extensionality. Riehl–Shulman, Propositions 5.9 and 6.6. Cnossen, Exercise 1.3.11 and Theorem 4.2.2. [Hub #337](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/337) · [rzk-formalizations#54](https://github.com/higher-category-formalization/rzk-formalizations/pull/54)

For HA-W2, `prism-square-path-agrees-with-pasting` identifies the actual outer square path of a specified triangular prism with the pasting of its two shorter square paths. The calculation keeps the comparisons from both end triangles, the three associators and the actual common faces of the three tetrahedra. The hypotheses are Segal structure and explicit extension extensionality. Riehl–Shulman, Propositions 5.9 and 6.6. Cnossen, Exercise 1.3.11 and Theorem 4.2.2. [Hub #341](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/341) · [rzk-formalizations#55](https://github.com/higher-category-formalization/rzk-formalizations/pull/55)

For HA-W2, `zero-naturality-path-agrees-with-contractions` computes the actual naturality square of canonical zero maps through the prism of their two factors. The end face comparisons are reflexivity, and the two shorter paths are the contraction paths in the terminal and initial hom types. The assumptions are a Segal type, explicit extension extensionality, a chosen zero, two object maps and the given edge. Riehl–Shulman, Propositions 5.9 and 6.6. Cnossen, Definitions 4.1.1 and 4.1.6 and Theorem 4.2.2. [Hub #345](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/345) · [rzk-formalizations#56](https://github.com/higher-category-formalization/rzk-formalizations/pull/56)

For HA-W2, `zero-naturality-path-agrees-with-absorption` identifies the actual naturality square of the canonical zero maps with precomposition absorption followed by the inverse of postcomposition absorption. `segal-associator-middle-identity-coherence` compares the actual unit paths and associator via a degenerate tetrahedron. The assumptions are Segal structure, explicit extension extensionality, a chosen zero, two object maps and the specified edge. Lurie HA, Definition 1.1.1.1 and Remark 1.1.1.3. Riehl–Shulman, Propositions 5.8–5.9 and 6.6. Cnossen, Definition 4.1.1 and Theorem 4.2.2. [Hub #348](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/348) · [rzk-formalizations#57](https://github.com/higher-category-formalization/rzk-formalizations/pull/57)

For HA-W2, `chosen-loop-map-zero-comparison-is-reverse-absorption` calculates the actual loop-map basepoint comparison as the inverse of the standard postcomposition absorption path. `represented-path-of-chosen-loop-map-via-absorption` uses it to conjugate the postcomposed chosen nullhomotopy, retaining the actual `ap-hom` loop action. The assumptions are Segal structure, explicit extension extensionality, a chosen zero and chosen fibers. Cnossen, Definition 4.1.6, Lemma 4.1.7 and Theorem 4.2.2. [Hub #354](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/354) · [rzk-formalizations#58](https://github.com/higher-category-formalization/rzk-formalizations/pull/58)

For HA-W2, `equiv-pointed-fiber-boundary-to-source-loops` identifies the second fiber of the actual pointed boundary over its distinguished pair with the loops of the source. `source-loop-to-pointed-fiber-boundary-fiber` is the explicit inverse comparison with the loop conjugated by the actual supplied basepoint path and the dependent equation from path induction. This is a type-level result for two types in a common universe with a map and a specified basepoint path. HoTT Book, §2.7. Cnossen, Definition 1.3.13 and Theorem 4.2.2. [Hub #357](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/357) · [rzk-formalizations#59](https://github.com/higher-category-formalization/rzk-formalizations/pull/59)

For HA-W2, `represented-chosen-loop-map-second-fiber` puts the actual represented action of the loop map at the test object `Ωx` in the second homotopy fiber of the pointed boundary. Its basepoint pair uses the canonical postcomposition absorption, and the dependent comparison is obtained from the given source loop nullhomotopy. The assumptions are Segal structure, explicit extension extensionality, a chosen zero and chosen fibers. Cnossen, Definition 4.1.6, Lemma 4.1.7 and Theorem 4.2.2. [Hub #361](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/361) · [rzk-formalizations#60](https://github.com/higher-category-formalization/rzk-formalizations/pull/60)

For HA-W2, `represented-path-in-loop-square-via-precomposition-absorption` expresses the actual represented path of an arbitrary test arrow as the whiskered specified nullhomotopy conjugated by inverse precomposition absorption. The basepoint comparison identifies the contraction followed by the Segal associator with that actual inverse absorption. The calculation assumes Segal structure, explicit extension extensionality, a chosen zero and the supplied square path. The earlier representability theorem compares it with the universal property when the supplied square is a pullback. Riehl–Shulman, Proposition 5.9. Cnossen, Definition 4.1.6, Lemmas 2.4.8 and 4.1.7 and Theorem 4.2.2. [Hub #367](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/367) · [rzk-formalizations#61](https://github.com/higher-category-formalization/rzk-formalizations/pull/61)

For HA-W2, `precompose-zero-morphism-composite` computes the actual absorption for a composite arrow as the Segal associator, the whiskered absorption, and the remaining absorption. It uses the actual associator pentagon and contractibility of the hom types at the chosen zero. The composition and whiskering theorems use explicit extension extensionality for the Segal associator. `zero-factorization-at-canonical-initial-leg` uses Segal structure and the chosen zero. Riehl–Shulman, §4.4 and Proposition 5.9. Cnossen, Definitions 4.1.1 and 4.1.6, Lemma 4.1.7 and Theorem 4.2.2. [Hub #370](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/370) · [rzk-formalizations#62](https://github.com/higher-category-formalization/rzk-formalizations/pull/62)

For HA-W2, `represented-path-in-loop-square-precomposition` identifies the actual represented loop of a composite test arrow with the precomposed represented loop conjugated by the inverse of standard absorption. The actual supplied nullhomotopy is used in both represented paths and in associator naturality. The hypotheses are Segal structure, extension extensionality, a chosen zero, and the specified square path and arrows. Riehl–Shulman, Proposition 5.9. Cnossen, Definition 4.1.6, Lemmas 2.4.8 and 4.1.7 and Theorem 4.2.2. [Hub #375](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/375) · [rzk-formalizations#63](https://github.com/higher-category-formalization/rzk-formalizations/pull/63)

For HA-W2, `zero-absorption-interchange` compares the actual route applying precomposition absorption under postcomposition and then postcomposition absorption with the route through the Segal associator and the opposite order of application. Normalization retains the two contraction paths at the chosen zero, and their path induction reduces the comparison to the actual Segal pentagon. The assumptions are a Segal type, explicit extension extensionality, a chosen zero, and the two arrows. Riehl–Shulman, Propositions 5.9 and 6.6. Cnossen, Definitions 4.1.1 and 4.1.6, Lemma 4.1.7 and Theorem 4.2.2. [Hub #378](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/378) · [rzk-formalizations#64](https://github.com/higher-category-formalization/rzk-formalizations/pull/64)

For HA-W2, `represented-path-of-chosen-loop-map-at-test` computes the action of the actual chosen loop map at every test object and arrow into the source loop. Postcomposition of the actual represented source loop uses the inverse standard absorption path at that test object. The calculation combines actual precomposition naturality, the Segal associator, and mixed zero absorption. It assumes Segal structure, explicit extension extensionality, a chosen zero, and chosen fibers. Riehl–Shulman, Proposition 5.9. Cnossen, Definition 4.1.6, Lemmas 2.4.8 and 4.1.7 and Theorem 4.2.2. [Hub #384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/384) · [rzk-formalizations#65](https://github.com/higher-category-formalization/rzk-formalizations/pull/65)

For HA-W2, `realize-pointed-boundary-in-fiber` uses the inverse of the actual supplied fiber classifier to obtain the arrow whose image is the exact pair of the canonical zero into the source and the absorption followed by a specified representable loop. The computed first projection identifies its composite with the actual supplied fiber leg with the canonical zero. `realize-chosen-loop-boundary-in-fiber` specializes to the actual chosen loop object and its supplied nullhomotopy. The generic realization uses Segal structure, explicit extension extensionality, a chosen zero and the supplied fiber square. The specialization also uses chosen fibers. HoTT Book, §2.7. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. [Hub #386](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/386) · [rzk-formalizations#66](https://github.com/higher-category-formalization/rzk-formalizations/pull/66)

For HA-W2, `equiv-hom-fiber-computation-by-absorption` computes the actual representable classifier of an arbitrary test arrow into a supplied fiber. Its first coordinate is the composite with the supplied fiber leg. Its second coordinate is the Segal associator followed by the whiskered given nullhomotopy and standard precomposition absorption. The equality of the whole pair uses Segal structure, explicit extension extensionality, a chosen zero and the supplied fiber square. HoTT Book, §2.7. Riehl–Shulman, Proposition 5.9. Cnossen, Definitions 1.3.13 and 4.1.5 and Theorem 4.2.2. [Hub #391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/391) · [rzk-formalizations#67](https://github.com/higher-category-formalization/rzk-formalizations/pull/67)

For HA-W2, `equiv-hom-fiber-precomposition` identifies the classifier of the composite test arrow with the actual precomposition of the original classified pair. The first coordinate uses the Segal associator, and the second uses its image under postcomposition, the supplied nullhomotopy, and canonical absorption. The proof takes an actual supplied fiber square, a Segal type with explicit extension extensionality, and a chosen zero. HoTT Book, §2.7. Riehl–Shulman, Proposition 5.9. Cnossen, Definitions 1.3.13 and 4.1.5 and Theorem 4.2.2. [Hub #394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/394) · [rzk-formalizations#68](https://github.com/higher-category-formalization/rzk-formalizations/pull/68)

For HA-W2, `represented-chosen-loop-boundary-at-test` computes the full representable pair for the composite of an arbitrary test arrow and the realized boundary into the supplied fiber. The canonical precomposition absorption transports the actual chosen loop nullhomotopy to the new basepoint. The proof uses a Segal type with explicit extension extensionality, a chosen zero, chosen fibers and a supplied fiber square. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. HoTT Book, §2.7. Riehl–Shulman, Proposition 5.9. [Hub #399](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/399) · [rzk-formalizations#69](https://github.com/higher-category-formalization/rzk-formalizations/pull/69)

For HA-W2, `equiv-hom-fiber-classifies-zero` identifies the actual zero arrow with the canonical basepoint pair of an actual representable fiber. `chosen-loop-map-followed-by-boundary-is-zero` uses the exact second-fiber witness to prove that the actual chosen loop map followed by the realized boundary is a zero arrow. This gives the specified nullhomotopy in a Segal type with explicit extension extensionality, a chosen zero, chosen fibers and a supplied fiber square. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. [Hub #403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/403) · [rzk-formalizations#70](https://github.com/higher-category-formalization/rzk-formalizations/pull/70)

For HA-W2, `classify-hom-of-zero-square` is defined for a specified nullhomotopy before assuming the zero-corner square is a pullback. `iff-fiber-square-and-classifier-equiv` tests the pullback property by asking that this actual comparison be an equivalence at every object. `classify-hom-of-zero-square-by-absorption` computes its path coordinate by associativity, whiskering and zero absorption. The type is Segal with explicit extension extensionality and a chosen zero. Lurie HA, Definitions 1.1.1.4 and 1.1.1.6. Cnossen, Definitions 1.3.13 and 4.1.5. [Hub #406](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/406) · [rzk-formalizations#71](https://github.com/higher-category-formalization/rzk-formalizations/pull/71)

For HA-W2, `equiv-boundary-test-fiber-to-second-fiber` compares the actual test fiber of the realized boundary over the zero arrow with the pointed second fiber. `equiv-hom-chosen-loop-to-boundary-test-fiber` identifies it with arrows into the actual chosen source loop. Its projection formula is postcomposition by the actual chosen loop map. The assumptions are a Segal type, explicit extension extensionality, a chosen zero, chosen fibers and a supplied fiber square. The comparison with the path coordinate of the specified null square is the remaining universal-property step. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. [Hub #409](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/409) · [rzk-formalizations#72](https://github.com/higher-category-formalization/rzk-formalizations/pull/72)

For HA-W2, `classify-hom-of-zero-square-precomposition` gives naturality of the actual specified zero-corner classifier before assuming universality. `classify-hom-of-zero-square-from-identity` computes the full classified pair by precomposing its value at the identity, and `is-fiber-square-from-representable-comparison-at-identity` gives a pullback criterion from a family of test equivalences with this determination property and agreement of the full pair at the identity. The setting is a Segal type with explicit extension extensionality and chosen zero. Cnossen, Definitions 1.3.13 and 4.1.5 and Theorem 4.2.2. Riehl–Shulman, Propositions 5.8 and 5.9. [Hub #415](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/415) · [rzk-formalizations#73](https://github.com/higher-category-formalization/rzk-formalizations/pull/73)

For HA-W2, `classify-hom-of-zero-square-at-identity` identifies exactly the full pair consisting of the specified upper leg and the specified nullhomotopy, before assuming universality. The actual left unit and associator are compared by a degenerate tetrahedron, and the contraction into a chosen zero gives `precompose-zero-morphism-at-identity`. The setting is a Segal type with explicit extension extensionality and a chosen zero. Riehl–Shulman, Propositions 5.8–5.9. HoTT Book, §2.7. Cnossen, Definitions 1.3.13 and 4.1.5. [Hub #418](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/418) · [rzk-formalizations#74](https://github.com/higher-category-formalization/rzk-formalizations/pull/74)

For HA-W2, `chosen-loop-boundary-fiber-square` makes the actual `ap-hom` loop map followed by the realized fiber boundary a fiber square. The specified nullhomotopy comes from the full identity test pair after normalizing its first projection to the actual loop map. The testwise equivalence is determined from this pair by contravariant Yoneda applied to a chosen fiber of the boundary, then the actual classifier recognition gives the base change property. This uses a Segal type, explicit extension extensionality, a chosen zero, chosen fibers and a supplied fiber square. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. Riehl–Shulman, Theorem 9.1 and its contravariant dual. [Hub #421](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/421) · [rzk-formalizations#75](https://github.com/higher-category-formalization/rzk-formalizations/pull/75)

For HA-W2, `equiv-hom-chosen-loop-to-inclusion-test-fiber` identifies arrows into the chosen target loop with the actual test fiber of postcomposition by the supplied fiber inclusion over the zero arrow. It uses the actual representable classifier, its first projection and canonical absorption. Its first projection agrees with postcomposition by the actual realized boundary. The assumptions are a Segal type, explicit extension extensionality, a chosen zero, chosen fibers and a supplied fiber square. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. HoTT Book, §2.7. [Hub #425](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/425) · [rzk-formalizations#76](https://github.com/higher-category-formalization/rzk-formalizations/pull/76)

For HA-W2, `realized-chosen-loop-boundary-is-fiber-of-inclusion` proves the representable fiber square with top leg the actual realized boundary and right leg the actual supplied inclusion. It extracts the specified nullhomotopy from the test equivalence at the identity and uses pointwise contravariant Yoneda to identify the entire comparison. It assumes a Segal type with extension extensionality, a chosen zero and chosen fibers, and the supplied fiber square. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. [Hub #429](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/429) · [rzk-formalizations#77](https://github.com/higher-category-formalization/rzk-formalizations/pull/77)

For HA-W2, `is-contravariant-pullback-hom-cones` proves that the actual test cone family of any Segal cospan is contravariant. It keeps both legs and the path between their composites, with explicit function and extension extensionality and no representing object required. This supports the pointwise Yoneda argument for the loop-span comparison. Cnossen, Definition 1.3.13 and Theorem 4.2.2. Riehl–Shulman, §§8–9. [Hub #432](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/432) · [rzk-formalizations#78](https://github.com/higher-category-formalization/rzk-formalizations/pull/78)

For HA-W2, `restrict-hom-to-pullback-cone-at-identity` computes the full value of the actual restriction of the identity for any supplied Segal square. It returns both original legs and the original path between their composites via the two left-unit coherences and naturality. The statement takes extension extensionality and the Segal structure. Cnossen, Definition 1.3.13 and Theorem 4.2.2. Riehl–Shulman, Propositions 5.8–5.9. [Hub #435](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/435) · [rzk-formalizations#79](https://github.com/higher-category-formalization/rzk-formalizations/pull/79)

For HA-W2, `pullback-square-from-test-equivalence-with-actual-legs` constructs the original square’s commutation witness using the coordinate paths from the identity test to its two prescribed legs. Pointwise contravariant Yoneda transfers the equivalences to the canonical restriction with its full cone path. It needs a Segal type and explicit function and extension extensionality, with no choice of pullbacks required. Cnossen, Definition 1.3.13 and Theorem 4.2.2. Riehl–Shulman, §9. [Hub #438](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/438) · [rzk-formalizations#80](https://github.com/higher-category-formalization/rzk-formalizations/pull/80)

For HA-W2, `equiv-hom-mixed-span-fiber-to-simultaneous-tests` uses the two actual classifiers to express the test hom into the chosen mixed span fiber as an arrow into the span apex equipped with both null paths. Its first projection is postcomposition with the actual composite inclusion. It assumes a Segal type, explicit extension extensionality, a chosen zero and chosen fibers. Cnossen, Definition 4.1.5 and Theorem 4.2.2. HoTT Book, §§2.7 and 4.7. [Hub #441](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/441) · [rzk-formalizations#81](https://github.com/higher-category-formalization/rzk-formalizations/pull/81)

For HA-W2, `realized-first-mixed-span-boundary` and `realized-second-mixed-span-boundary` give actual arrows from both endpoint loop objects into the mixed span fiber. Via pointwise representable Yoneda their simultaneous classifiers are computed at every test arrow, appending the represented loop to the first null path and the reversed loop to the second null path, respectively. The statement uses a Segal type, explicit extension extensionality, a chosen zero and chosen fibers. Cnossen, Definition 4.1.5 and Theorem 4.2.2. Riehl–Shulman, §9. HoTT Book, §2.7. [Hub #445](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/445) · [rzk-formalizations#82](https://github.com/higher-category-formalization/rzk-formalizations/pull/82)

For HA-W2, `equiv-simultaneous-loop-boundary-cones-to-loops` computes the actual homotopy pullback of the two oriented loop boundaries in a simultaneous fiber. A path splits into a source loop and two coordinate transport equations. For each source loop the coordinate witnesses are independently contractible. The explicit inverse has the two positive conjugate loops as its coordinate projections. No Segal structure or extensionality enters this type-level calculation. HoTT Book, §§2.7 and 4.7. Cnossen, Definition 1.3.13 and Theorem 4.2.2. [Hub #447](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/447) · [rzk-formalizations#83](https://github.com/higher-category-formalization/rzk-formalizations/pull/83)

For HA-W2, `actual-chosen-loop-span-pullback` supplies the representable pullback square in the loop-span step for Cnossen’s converse. The top and left legs are the two actual induced maps of the chosen loop function on the original span. The remaining legs are the two actual realized boundaries to the same chosen mixed fiber. The theorem constructs the commutation path and proves the equivalence of the actual canonical comparison at every test. It takes a Segal type, explicit function and extension extensionality, a chosen zero and chosen fibers. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. Riehl–Shulman, §9. [Hub #453](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/453) · [rzk-formalizations#84](https://github.com/higher-category-formalization/rzk-formalizations/pull/84)

For HA-W2, `chosen-span-pullback-completion-from-loop-equivalence` lifts the actual looped pullback to a pullback completing the supplied original span when the actual chosen loop function is an equivalence. Both original arrows stay fixed. It retains the comparison of the looped fourth vertex with the actual mixed fiber and the equality of the full looped cocone after transport, including the commutation path. The assumptions are a Segal type, explicit function and extension extensionality, a chosen zero and chosen fibers, and loop equivalence. Cnossen, Definitions 1.3.13, 4.1.5 and 4.1.6 and Theorem 4.2.2. [Hub #458](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/458) · [rzk-formalizations#85](https://github.com/higher-category-formalization/rzk-formalizations/pull/85)

For HA-W2, `equiv-hom-mixed-span-fiber-to-loop-tests-of-pullback` recovers the loop tests of the fourth vertex of any supplied pullback completion. It computes the simultaneous fiber of the actual cone projections at the two zero arrows and changes both endpoints by actual zero absorption. The hypotheses are a Segal type, extension extensionality, chosen zero and fibers and the actual pullback witness. Cnossen, Definitions 1.3.13 and 4.1.5 and Theorem 4.2.2. HoTT Book, §§2.7 and 4.7. [Hub #461](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/461) · [rzk-formalizations#86](https://github.com/higher-category-formalization/rzk-formalizations/pull/86)

For HA-W2, `mixed-span-fiber-loop-of-pullback-target-isomorphism` realizes those tests by an actual Segal isomorphism from the mixed fiber to the chosen loop of the fourth vertex. Its displayed formula computes postcomposition by the isomorphism at every test arrow. The generic representable criterion uses pointwise contravariant Yoneda and fixes the common inverse at the identity. The specialization takes extension extensionality, chosen zero and fibers and the supplied pullback witness. Cnossen, Definition 1.3.13 and Theorem 4.2.2. Riehl–Shulman, §9 and Proposition 10.11 by duality. [Hub #465](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/465) · [rzk-formalizations#87](https://github.com/higher-category-formalization/rzk-formalizations/pull/87)

For HA-W2, `postcompose-zero-morphism-composite` equates the absorption paths along two actual postcompositions with absorption along the composite through the actual Segal associator. `postcompose-zero-morphism-path-naturality` computes the effect of a specified path between postcomposing arrows. The proofs take a Segal type, extension extensionality and a chosen zero, and use the hom contraction from zero and the Segal pentagon. Cnossen, Definition 4.1.1 and Theorem 4.2.2. Riehl–Shulman, Proposition 5.9. HoTT Book, §§2.1–2.2 and Lemma 2.4.3. [Hub #468](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/468) · [rzk-formalizations#88](https://github.com/higher-category-formalization/rzk-formalizations/pull/88)

For HA-W2, `restrict-hom-to-pullback-cone-at-zero` computes the full actual restriction of the zero arrow to a supplied Segal square. The two coordinates are the canonical zero arrows and the path is absorption along the right leg followed by inverse absorption along the bottom leg. The calculation uses the actual two Segal associators and the specified square path. Its assumptions are Segal structure, extension extensionality, a chosen zero and the supplied square. Cnossen, Definitions 1.3.13 and 4.1.1 and Theorem 4.2.2. Riehl–Shulman, Proposition 5.9. HoTT Book, §§2.1–2.2 and 2.7. [Hub #472](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/472) · [rzk-formalizations#89](https://github.com/higher-category-formalization/rzk-formalizations/pull/89)

For HA-W2, `simultaneous-fiber-to-base-path-computation` computes the actual simultaneous projection fiber decoder using the inverse first leg path and the forward second leg path. `recovered-loop-of-zero-test` computes the zero test as reflexivity. The two represented mixed-span boundaries are carried to the inverses of the postcomposition images of their input loops, transported along the two zero absorption paths. The computation is definitionally the forward loop recovery comparison and assumes a pointed Segal type, extension extensionality, chosen fibers and the supplied pullback witness in the represented case. Cnossen, Definitions 1.3.13 and 4.1.1 and Theorem 4.2.2. HoTT Book, §§2.1–2.2 and 2.7. [Hub #475](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/475) · [rzk-formalizations#90](https://github.com/higher-category-formalization/rzk-formalizations/pull/90)

For HA-W2, `oriented-mixed-span-fiber-loop-of-pullback-target-isomorphism` realizes the reversed loop test by an actual Segal isomorphism from the mixed fiber to the chosen loop of the fourth vertex of a supplied pullback completion. Its `_on-legs` theorem identifies the composites of the two original mixed-span boundary arrows with the actual loop images of the two supplied outgoing arrows. The proof assumes Segal structure, extension extensionality, chosen zero and fibers and the supplied pullback witness. Cnossen, Definitions 1.3.13, 1.7.1, 1.7.16 and 4.1.6 and Theorem 4.2.2 (3)⇒(1). Riehl–Shulman, §9. HoTT Book, §§2.1–2.2. [Hub #480](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/480) · [rzk-formalizations#91](https://github.com/higher-category-formalization/rzk-formalizations/pull/91)

For HA-W2, `actual-outgoing-cospan-of-chosen-completion-agrees` identifies the actual outgoing cospan of the chosen pullback completion with that of any supplied completion of the same upper span. The dependent equality retains the common target and both outgoing arrows. Rezk completeness turns the oriented recovery isomorphism into a target path; equivalence of the chosen loop function reflects the resulting cospan path. The statement takes function and extension extensionality, chosen zero and fibers and the actual supplied pullback witness. Cnossen, Definitions 1.3.13 and 4.1.6 and Theorem 4.2.2. Riehl–Shulman, Lemma 10.7. HoTT Book, §§2.7 and 4.7. [Hub #484](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/484) · [rzk-formalizations#92](https://github.com/higher-category-formalization/rzk-formalizations/pull/92)

For HA-W2, `equiv-actual-pullback-completion-types` carries and reflects whole actual pullback completions under an equivalence of Segal types. The forward map sends the target, both actual outgoing arrows, the specified commutativity path and its representable pullback witness through the equivalence. Function extensionality gives propositionhood of that witness. The proof assumes the two Segal structures, the equivalence, and explicit function and extension extensionality. Cnossen, Definitions 1.7.1 and 1.7.16 and Theorem 4.2.2. Riehl–Shulman, Proposition 5.9. HoTT Book, §§4.2–4.3, 4.7 and 4.9. [Hub #488](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/488) · [rzk-formalizations#93](https://github.com/higher-category-formalization/rzk-formalizations/pull/93)

For HA-W2, `transport-span-cocone-along-target-path` computes transport of the entire supplied Segal cocone by postcomposition. It retains both outgoing arrows and the actual path through the inverse first associator, the image of the supplied square path and the forward second associator. The last-edge-degenerate tetrahedron proves the right-identity coherence. `transport-span-cocone-along-rezk-isomorphism` applies this to a supplied Rezk isomorphism, and the companion theorem transports the representable pullback witness. Cnossen, Definitions 1.3.13 and 1.7.16 and Theorem 4.2.2. Riehl–Shulman, Propositions 5.8–5.9 and Lemma 10.7. HoTT Book, §§2.1–2.2 and 2.7. [Hub #489](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/489) · [rzk-formalizations#94](https://github.com/higher-category-formalization/rzk-formalizations/pull/94)

For HA-W2, `normalized-supplied-looped-pullback-cocone` computes the actual loop image of the supplied pullback square at the two specified mixed-fiber boundaries. The two comparisons identify the entire normalized cocone with the actual image under target transport and under postcomposition by the oriented apex isomorphism. The original representable pullback witness transfers to the normalized cocone. The construction uses extension extensionality, a Rezk Segal type with chosen zero and fibers, and equivalence of its actual loop function. Cnossen, Definitions 1.7.1 and 1.7.16 and Theorem 4.2.2. Riehl–Shulman, Propositions 5.8–5.9 and 10.7. [Hub #494](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/494) · [rzk-formalizations#95](https://github.com/higher-category-formalization/rzk-formalizations/pull/95)

For HA-W4, `simplicialJoinLeft_preservesPushouts` and `simplicialJoinRight_preservesPushouts` prove that join with either fixed factor preserves pushouts in same-universe simplicial sets. Together with Mathlib’s `SSet.horn₂₀.isPushout` and `SSet.horn₂₂.isPushout`, verified in [Hub #110](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/110), they give the two pushout presentations needed to compare the join squares. Lurie HTT, Definition 1.2.8.1 and Remark 1.2.8.2. Cnossen, Convention 1.7.15 and Definition 1.7.16. [lean-formalizations#61](https://github.com/higher-category-formalization/lean-formalizations/pull/61)

For the two cone shapes, `simplicialJoinPoint_target_diagonal` and `simplicialJoinSource_point_diagonal` identify both joined edges with the standard face $\delta_1\colon\Delta[1]\to\Delta[2]$ in same-universe simplicial sets. The endpoints are the first and last vertices. This makes the gluing spans agree. [lean-formalizations#69](https://github.com/higher-category-formalization/lean-formalizations/pull/69)

`isPushout_cospanCone` and `isPushout_spanCocone` express the left cone on the cospan and the right cone on the span as pushouts of the same diagonal. The resulting `fiberCofiberSquareShapeIso` identifies the two shapes in same-universe simplicial sets. Its two triangle equations preserve the paths through the upper-right and lower-left corners, so both universal properties can use the same coherent square. Cnossen, Lemma 1.7.13, Exercise 1.7.14, Convention 1.7.15 and Definition 1.7.16. Barwick (2016), Definition 2.5. [lean-formalizations#73](https://github.com/higher-category-formalization/lean-formalizations/pull/73)

Lean's `IsPullbackSquare` and `IsPushoutSquare` evaluate the two universal properties on the same coherent square. The cone equivalence restricts to the cospan. The cocone equivalence restricts to the span after precomposing with the inverse shape map. Both characterizations recover an arbitrary supplied cone or cocone. The shape and ambient simplicial set share a universe and the predicates have their categorical interpretation on quasicategories. Cnossen, Convention 1.7.15, Definition 1.7.16 and Theorem 4.2.2. [lean-formalizations#76](https://github.com/higher-category-formalization/lean-formalizations/pull/76)

`IsStableQuasicategory` requires a pointed quasicategory, a limit cone on every cospan, a colimit cocone under every span, and agreement of the two universal properties on every coherent square. Both completion theorems extend the given diagram to a square satisfying both conditions. The ambient quasicategory and the shapes are in the same universe. This is Cnossen, Theorem 4.2.2(1), related to the zero-corner formulation of Definition 4.2.1 and Lurie HA, Definition 1.1.1.9. [lean-formalizations#79](https://github.com/higher-category-formalization/lean-formalizations/pull/79)

`isExactFunctor_iff_preservesPullbacks` and `isExactFunctor_iff_preservesPushouts` show that, for a map between same-universe stable quasicategories, preserving zero vertices and either kind of square gives square exactness. Each property uses the actual image of every coherent square. This is the square-based criterion from Cnossen, Proposition 4.2.5, and Lurie HA, Proposition 1.1.4.1, with explicit zero preservation. [lean-formalizations#82](https://github.com/higher-category-formalization/lean-formalizations/pull/82)

`IsStableQuasicategory.exists_loopSquare` and `IsStableQuasicategory.exists_suspensionSquare` construct bicartesian squares for every vertex and a specified zero vertex in a same-universe stable quasicategory. Both legs of the loop cospan are the chosen edge out of zero. Both legs of the suspension span are the chosen edge into zero. The two completions have the required fiber and cofiber properties and the opposite universal properties on the same squares. Cnossen, Definition 4.1.6 and Lemma 4.1.7. Lurie HA §1.1.2. [lean-formalizations#86](https://github.com/higher-category-formalization/lean-formalizations/pull/86)

`rightMappingSpace` defines the right mapping simplicial set as the fiber of the overcategory projection at its source vertex. `rightMappingSpaceHomEquiv` gives the join interpretation for maps from any test simplicial set, with constant restrictions at the source on the first factor and the target on the second factor. These constructions use same-universe simplicial sets. Lurie HTT §1.2.2 and Proposition 1.2.9.2. The stable application is Cnossen, Lemma 4.1.7. [lean-formalizations#91](https://github.com/higher-category-formalization/lean-formalizations/pull/91)

`rightMappingSpaceHomEquiv_naturality` identifies precomposition in the test shape with precomposition by the actual join map with the identity on the point. `rightMappingSpaceVertexEquiv` identifies the vertices with directed edges using the two actual vertex inclusions into the standard 1-simplex. Same-universe simplicial sets suffice. Lurie HTT §1.2.2 and Proposition 1.2.9.2. [lean-formalizations#96](https://github.com/higher-category-formalization/lean-formalizations/pull/96)

`rightMappingSpaceMap` sends a map of same-universe ambient simplicial sets to a map of right mapping simplicial sets with both endpoints mapped. It acts by postcomposition in the join description for every test shape and preserves the actual identity and composition maps. Lurie HTT §1.2.2. Cnossen, §1.7 and Lemma 4.1.7. [lean-formalizations#99](https://github.com/higher-category-formalization/lean-formalizations/pull/99)

`rightMappingSpaceProductIso` identifies the right mapping simplicial set between paired vertices in a Cartesian product with the product of the two right mapping simplicial sets. Its two components are the actual maps induced by the ambient projections. The inverse pairs the two join maps for every test simplicial set. All simplicial sets share a universe. This is the product comparison used in the representable arguments of Cnossen, Definition 1.7.1 and §4.1. [lean-formalizations#107](https://github.com/higher-category-formalization/lean-formalizations/pull/107)

`zeroEdgeFactorization` chooses an actual edge through a specified zero vertex of a quasicategory, with both factor edges and the composition triangle. `rightMappingSpaceZeroVertex` is the vertex corresponding to this edge under `rightMappingSpaceVertexEquiv`. The result uses the inner 2-horn filler in the ambient quasicategory and provides the base vertex for the pointed comparison. Lurie HA Remark 1.1.1.3 and Definition 1.1.1.6. Cnossen, Definitions 4.1.1 and 4.1.5 and Lemma 4.1.7. [lean-formalizations#112](https://github.com/higher-category-formalization/lean-formalizations/pull/112)

`suffixPointJoinHorn_sup_base` identifies the union of the image of the appended point join on $\Lambda[n+1,i]$ with the last base face as the actual subcomplex $\Lambda[n+2,i.\mathrm{castSucc}]$. The two comparison maps are the standard join followed by the coface of the original index in the first block and the last coface for the base. The result covers all indices, including the endpoints. Lurie HTT §1.2.2 and Definition 1.2.8.1. This supplies the horn union for the right mapping-space model in Cnossen, Lemma 4.1.7. [lean-formalizations#116](https://github.com/higher-category-formalization/lean-formalizations/pull/116)

`suffixPointJoinHorn_isPushout` presents the actual enlarged horn as the pushout of the appended-point join and the full base, glued along the original horn. The equations `suffixPointJoinHornToHorn_ι` and `suffixPointJoinBaseToHorn_ι` identify both induced maps after composition with the ambient inclusion. This gives the gluing map for the right mapping-space horns. Lurie HTT §1.2.2. [lean-formalizations#122](https://github.com/higher-category-formalization/lean-formalizations/pull/122)

`rightMappingSpace_rightHornFilling` fills every positive-index horn in the actual right mapping simplicial set of a quasicategory, including the last index. The appended-point pushout turns the given lifting problem into an inner horn in the ambient quasicategory. The recovered map preserves both endpoint restrictions and restricts to the given horn. The induced `rightMappingSpaceQuasicategory` instance uses the inner horns. Lurie HTT §1.2.2. Cnossen, Definition 1.7.1 and Lemma 4.1.7. [lean-formalizations#126](https://github.com/higher-category-formalization/lean-formalizations/pull/126)

`rightMappingSpaceEdgeInvStruct` constructs a reverse edge and both composition triangles for any edge of a right mapping simplicial set in an ambient quasicategory. The right 2-horn with identity diagonal gives a left inverse. Repeating the construction and calculating in the 2-truncated homotopy category yields the other triangle with the same reverse edge. This supplies edge invertibility for the Kan characterization in Lurie HTT Proposition 1.2.5.1. [lean-formalizations#131](https://github.com/higher-category-formalization/lean-formalizations/pull/131)

`suffixPointJoinBoundary_isPushout` presents the next standard-simplex boundary as the pushout of the appended-point join of the previous boundary and the full positive-dimensional base. The ambient equations `suffixPointJoinBoundaryToBoundary_ι` and `suffixPointJoinBaseToBoundary_ι` preserve the joined inclusion and last coface. This supplies the boundary gluing for right mapping simplicial sets into a final vertex. Lurie HTT §1.2.2, Proposition 1.2.12.4 and Definition 1.2.8.1. Cnossen, Definition 1.7.7. [lean-formalizations#134](https://github.com/higher-category-formalization/lean-formalizations/pull/134)

`rightMappingSpace_boundaryFilling_of_isFinal` shows that the actual right mapping simplicial set toward a final vertex fills all standard boundaries, including the empty boundary. The ambient simplex uses the actual last vertex and retains the source and target restrictions. The terminal map then lifts against Mathlib's generating boundary inclusions. The proof uses the final-vertex condition on the ambient simplicial set. Lurie HTT Definition 1.2.12.3 and Proposition 1.2.12.4. Cnossen, Definition 1.7.7. [lean-formalizations#139](https://github.com/higher-category-formalization/lean-formalizations/pull/139)

The right mapping simplicial set from an initial vertex fills all standard boundaries, including the empty boundary. The first vertex of the ambient boundary belongs to the full base leg of the appended-point pushout. The terminal map lifts against the actual generating boundary inclusions. This uses the initial-vertex boundary condition, with no ambient quasicategory instance. Lurie HTT Proposition 1.2.12.4 and Remark 1.2.12.6, and Cnossen Definition 1.7.7 by duality. [lean-formalizations#144](https://github.com/higher-category-formalization/lean-formalizations/pull/144)

A terminal map with boundary lifting gives a relative simplicial contraction at a specified vertex. The cylinder lift extends the identity, the constant map, and the constant cylinder on the given vertex. For right mapping simplicial sets from or toward zero, the vertex is the actual chosen zero-edge factorization. Initiality or finality supplies lifting, and the quasicategory instance supplies the chosen zero composite. Lurie HA Definitions 1.1.1.1 and 1.1.1.6, and Cnossen Definition 1.7.7 and Lemma 4.1.7. [lean-formalizations#148](https://github.com/higher-category-formalization/lean-formalizations/pull/148)

Fixing the free source of extensions over an actual edge yields a simplicial set with two endpoint restrictions. In a quasicategory the first restriction lifts against all monomorphisms by base change of left-horn restriction. The chosen section followed by the last restriction is an actual postcomposition map on right mapping simplicial sets, and at vertices its long edge has the actual composition triangle. Lurie HTT Proposition 1.2.2.3, Remark 1.2.2.4 and §2.1.2. Cnossen, Definition 1.7.1 for the downstream representable comparison. [lean-formalizations#154](https://github.com/higher-category-formalization/lean-formalizations/pull/154)

The actual overcategory projection at a final vertex lifts against all simplicial monomorphisms. In a generating boundary square the bottom simplex may be arbitrary. The positive-dimensional pushout and the edge into the final vertex in degree zero give the two required lifting equations. Finality is the existing boundary condition on an arbitrary simplicial set. This specializes to the overcategory of a chosen limit cone. Lurie HTT Definitions 1.2.12.3 and 1.2.13.4, and Cnossen Definitions 1.7.1 and 1.7.7. [lean-formalizations#159](https://github.com/higher-category-formalization/lean-formalizations/pull/159)

For an arbitrary diagram of simplicial sets and a chosen cone vertex, the iterated overcategory is simplicially isomorphic to extensions of the whole cone. Its projection to the original overcategory is restriction along the diagram inclusion into the join after the proved diagram equality. The construction uses the actual join associator and assumes only a common universe. Lurie HTT Proposition 1.2.9.2 and Definition 1.2.13.4, and Cnossen Definition 1.7.1. [lean-formalizations#166](https://github.com/higher-category-formalization/lean-formalizations/pull/166)

Extensions of a chosen limit cone restrict to the original overcategory with the right lifting property against all simplicial monomorphisms. The restriction preserves the ambient source projection. Its base change to any specified source vertex has the same lifting property on the strict simplicial fibers. The maps require only the cone data, while the lifting theorems use its finality in the overcategory. Lurie HTT Proposition 1.2.9.2, Proposition 1.2.12.4 and Definition 1.2.13.4, and Cnossen Definition 1.7.1. [lean-formalizations#169](https://github.com/higher-category-formalization/lean-formalizations/pull/169)

Prepending a point to a standard boundary gives the left horn at index zero under the actual prefix-point comparison with the standard simplex. The result covers the empty boundary case. The theorem `prefixPointJoinBoundaryIso_hom_ι` identifies the actual inclusions. These are the generating shapes for lifting at the apex of a cone. Lurie HTT Definition 1.2.8.1 and §2.1.2, with Cnossen Definition 1.7.1 for the limit comparison. [lean-formalizations#171](https://github.com/higher-category-formalization/lean-formalizations/pull/171)

Postcomposition along a left fibration lifts against every monomorphism on the actual undercategory of a vertex. The join–slice adjunction carries boundary tests to the point-joined left horns. Applying the resulting lifting property to the initial inclusion into an arbitrary base shows that the actual apex inclusion is left anodyne. Lurie HTT Definition 1.2.8.1, Proposition 1.2.9.2 and §2.1.2, and Cnossen Definition 1.7.1. [lean-formalizations#174](https://github.com/higher-category-formalization/lean-formalizations/pull/174)

For two arbitrary shape maps, a lift of the corresponding undercategory restriction gives a lift of the original overcategory restriction. The free face of the bottom extension fixes the new diagram. The proof moves through both actual join–slice adjunctions and verifies the transported diagonal equations. The only additional input is the stipulated lifting property for every new fixed diagram. Lurie HTT Definition 1.2.8.1 and Propositions 1.2.9.2 and 2.1.2.1, and Cnossen Definition 1.7.1. [lean-formalizations#178](https://github.com/higher-category-formalization/lean-formalizations/pull/178)

In a quasicategory, restricting the undercategory along a monomorphism is a left fibration. The relative comparison is applied over the terminal simplicial set and the terminal undercategories identify its first projection with an isomorphism. The actual transfer of joined lifts then gives the right lifting property against every monomorphism for restriction of overcategories along any left anodyne map. Lurie HTT Definition 2.0.0.3 and Propositions 1.2.9.2 and 2.1.2.1, and Cnossen Definition 1.7.1. [lean-formalizations#184](https://github.com/higher-category-formalization/lean-formalizations/pull/184)

For a chosen limit cone in a quasicategory, extensions of the whole cone with a specified source have actual restrictions to the right mapping simplicial set into its apex and to the strict simplicial set of cones from that source. Each lift exists against every monomorphism. A section on the apex side composes with diagram restriction to give a categorical equivalence in the repository model. The apex restriction uses the quasicategory hypothesis, and the diagram restriction uses finality of the cone. Lurie HTT Proposition 1.2.9.2, Definition 1.2.13.4 and §2.1.2, and Cnossen Definition 1.7.1. [lean-formalizations#188](https://github.com/higher-category-formalization/lean-formalizations/pull/188)

The opposite of an actual undercategory is simplicially isomorphic to the overcategory of the opposite diagram, and its projection becomes the opposite of the original projection. The comparison uses the existing join and standard simplex reversals for an arbitrary diagram of simplicial sets. Lurie HTT Definition 1.2.8.1, Proposition 1.2.9.2 and Remark 1.2.9.5. [lean-formalizations#192](https://github.com/higher-category-formalization/lean-formalizations/pull/192)

For HA-W4, `oppositeConeOfCocone` and `isLimitCone_oppositeConeOfCocone` send a specified initial cocone to a final cone of the opposite diagram using the actual simplicial undercategory isomorphism. `limitConeApex_oppositeConeOfCocone` identifies the apex with the opposite of `colimitCoconeApex` by the actual source and target projections. The duality uses same-universe simplicial sets and the specified colimit condition. Lurie HTT, Proposition 1.2.9.2, Remark 1.2.9.5 and Definitions 1.2.12.3 and 1.2.13.4. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #319](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/319) · [lean-formalizations#198](https://github.com/higher-category-formalization/lean-formalizations/pull/198)

For HA-W4, `oppositeVertexFiberIso` identifies the opposite of a strict vertex fiber with the strict fiber of the opposite map. `oppositeCoconeFiberIso` specializes this to the actual undercategory projection, from a fixed-target cocone fiber to a fixed-source cone fiber. The projection equations retain the standard simplex identification of the point and the actual opposite slice comparison. The comparisons work for arbitrary same-universe simplicial sets. Lurie HTT, §1.2.2 and Proposition 1.2.9.2. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #326](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/326) · [lean-formalizations#201](https://github.com/higher-category-formalization/lean-formalizations/pull/201)

For HA-W4, `joinExtensionsOpIso_restrict` intertwines restriction along an actual diagram map with restriction along its opposite. `rlp_monomorphisms_joinExtensionsRestrict_of_op` transfers lifting against all simplicial monomorphisms from the actual opposite overcategory restriction to the undercategory restriction. The comparison requires a common universe, and the lifting corollary assumes the incoming lifting property. Lurie HTT, Proposition 1.2.9.2 and Remark 1.2.9.5. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #331](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/331) · [lean-formalizations#204](https://github.com/higher-category-formalization/lean-formalizations/pull/204)

For HA-W4, `undercategoryCoconeDiagram` is the actual whole join extension of a specified cocone vertex. `oppositeConeOfCocone_wholeDiagram` identifies its opposite with the whole opposite cone. The join isomorphism compares both actual inclusions, with the standard simplex isomorphism at the apex, and the two restrictions recover the original diagram and apex. The comparison holds for same-universe simplicial sets. Lurie HTT, Definition 1.2.8.1, Proposition 1.2.9.2 and Definition 1.2.13.4. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #334](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/334) · [lean-formalizations#206](https://github.com/higher-category-formalization/lean-formalizations/pull/206)

For HA-W4, `rlp_colimitCoconeRestrictionAtVertex` and `rlp_colimitCoconeApexRestrictionAtVertex` prove lifting against all simplicial monomorphisms for the actual restrictions of the whole cocone with any fixed target. Diagram restriction uses initiality of the specified colimit cocone and apex restriction uses the ambient quasicategory. Under both hypotheses, `exists_colimitCoconeRepresentableComparison` gives a section of the apex restriction whose composite with diagram restriction is a categorical equivalence from `leftMappingSpace` to the strict cocone fiber. Lurie HTT, Propositions 1.2.9.2 and 1.2.12.4 and Definition 1.2.13.4. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #339](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/339) · [lean-formalizations#209](https://github.com/higher-category-formalization/lean-formalizations/pull/209)

For HA-W4, `leftMappingSpaceOpIso` identifies the opposite of the actual left mapping simplicial set with the right mapping simplicial set in the opposite with the endpoints reversed. The two projection equations retain the actual opposite point slice and the standard point isomorphism. The comparison works in any common universe of simplicial sets. Lurie HTT, Remark 1.2.2.5, Proposition 1.2.9.2 and Remark 1.2.9.5. Cnossen, Definition 1.7.1 and Observation 1.7.2. [Hub #343](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/343) · [lean-formalizations#212](https://github.com/higher-category-formalization/lean-formalizations/pull/212)

For HA-W4, `rightMappingSpace_kanComplex` and `leftMappingSpace_kanComplex` prove the full Kan property of the actual strict slice fibers between any two vertices of a quasicategory. The right theorem uses positive-index horns and the right-horn Kan criterion. The left theorem uses the actual opposite mapping-space isomorphism. Lurie HTT, Proposition 1.2.2.3, Remark 1.2.2.5 and Proposition 1.2.5.1. Cnossen, Proposition 1.4.24 and Lemma 4.1.7. [Hub #349](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/349) · [lean-formalizations#215](https://github.com/higher-category-formalization/lean-formalizations/pull/215)

For HA-W4, `isPullback_joinExtensionsRestrictTo_of_isPushout` gives the actual pullback of cocone restrictions over a pushout of diagram shapes. `isPullback_coconeFiberRestrictTo_of_isPushout` gives the corresponding strict pullback at any fixed target, with projection equations for both the actual restriction and the fixed point. The result works for arbitrary same-universe simplicial sets and the supplied diagram equalities. Lurie HTT, Definition 1.2.8.1, Remark 1.2.8.2, Proposition 1.2.9.2 and Remark 1.2.9.5. Cnossen, Definition 1.7.1 and Lemma 4.1.7. [Hub #352](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/352) · [lean-formalizations#218](https://github.com/higher-category-formalization/lean-formalizations/pull/218)

For HA-W4, `isPullback_suspensionSpanCoconeFiber` identifies the actual fixed-target cocone fiber of a repeated edge span with the pullback of its two edge cocone fibers over the left mapping space from the common source. The pullback holds for arbitrary same-universe simplicial sets and a specified edge. The restriction to the common source is a Kan fibration when the ambient simplicial set is a quasicategory, by `fibration_leftMappingSpaceOverEdgeToSource`. Lurie HTT, Definition 1.2.8.1 and Propositions 1.2.9.2 and 2.1.2.5. Cnossen, Definition 4.1.6 and Lemma 4.1.7. [Hub #360](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/360) · [lean-formalizations#222](https://github.com/higher-category-formalization/lean-formalizations/pull/222)

For HA-W4, `leftMappingSpace_terminal_rlp_of_isInitial` and `leftMappingSpace_terminal_rlp_of_isFinal` prove that the actual left mapping spaces out of an initial vertex and into a final vertex lift against every simplicial monomorphism over the terminal simplicial set. They use the opposite right mapping space, the actual double-opposite isomorphism and the strong boundary-filling vertex conditions. The ambient simplicial set is arbitrary. Lurie HTT, Remark 1.2.2.5, Definition 1.2.12.3, Proposition 1.2.12.4 and Remark 1.2.12.6. Cnossen, Definition 1.7.7 and Lemma 4.1.7. [Hub #363](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/363) · [lean-formalizations#223](https://github.com/higher-category-formalization/lean-formalizations/pull/223)

For HA-W4, `rlp_monomorphisms_joinExtensionsRestrict_of_rightAnodyne` is the terminal specialization of the relative undercategory comparison. The last vertex of the defining edge gives the actual fixed-target restriction `leftMappingSpaceOverEdgeToTarget`, which lifts against every simplicial monomorphism by `rlp_monomorphisms_leftMappingSpaceOverEdgeToTarget`. When the last vertex is initial, `leftMappingSpaceOverEdge_terminal_rlp_of_isInitial` gives terminal lifting for the entire edge cocone fiber. The ambient assumption is a quasicategory. Lurie HTT, Proposition 2.1.2.5. Cnossen, Definition 4.1.6 and Lemma 4.1.7. [Hub #366](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/366) · [lean-formalizations#227](https://github.com/higher-category-formalization/lean-formalizations/pull/227)

For HA-W4, the two actual projections of the suspension cocone pullback are Kan fibrations, and the edge and span cocone fibers are Kan. `exists_suspensionCoconeRepresentableKanPullback` records the categorical equivalence induced by a section of apex restriction followed by span restriction, together with the actual pullback projections and terminal lifting for the two edge factors. It assumes an ambient quasicategory, an edge ending at an initial vertex, and a supplied colimit cocone of the repeated span. Lurie HTT, Proposition 1.2.2.3, Definition 1.2.13.4 and Proposition 2.1.2.5. Cnossen, Definitions 1.7.1 and 4.1.6 and Lemmas 2.4.8 and 4.1.7. [Hub #371](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/371) · [lean-formalizations#229](https://github.com/higher-category-formalization/lean-formalizations/pull/229)

For HA-W4, `isPullback_leftJoinExtensionsRestrictTo_of_isPushout` computes the actual overcategory restriction as a pullback over a pushout of diagram shapes. `isPullback_coneFiberRestrictTo_of_isPushout` gives the strict pullback at a fixed source, with both projection equations. The hypotheses are arbitrary same-universe simplicial sets, the supplied pushout, and four diagram equalities. Lurie HTT, Definition 1.2.8.1, Remark 1.2.8.2 and Proposition 1.2.9.2. Cnossen, Definition 1.7.1 and Lemmas 2.4.8 and 4.1.7. [Hub #373](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/373) · [lean-formalizations#230](https://github.com/higher-category-formalization/lean-formalizations/pull/230)

For HA-W4, `rightFibrations_leftJoinExtensionsRestrict_of_mono` gives the right fibration of actual overcategories along a monomorphic shape map in a quasicategory. The fixed-source edge cone restriction to the last vertex is a Kan fibration by `fibration_rightMappingSpaceOverEdgeToTarget`. If the first vertex is final, `rightMappingSpaceOverEdge_terminal_rlp_of_isFinal` gives terminal lifting for the entire edge cone fiber. Lurie HTT, Propositions 2.1.2.1 and 2.1.2.5 and Lemma 2.1.3.3, using duality. Cnossen, Definition 4.1.6 and Lemma 4.1.7. [Hub #377](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/377) · [lean-formalizations#233](https://github.com/higher-category-formalization/lean-formalizations/pull/233)

For HA-W4, `isPullback_loopCospanConeFiber` gives the pullback of the two actual fixed-source cone restrictions over the common target of the repeated edge. The Kan results use a quasicategory. `exists_loopConeRepresentableKanPullback` adds finality of the edge's first vertex and a specified limit cone to identify the actual right mapping space into the limit by a categorical equivalence to this Kan pullback of two contractible edge cones, through the section of the actual apex restriction. Lurie HTT, Proposition 1.2.2.3, Definition 1.2.13.4 and Proposition 2.1.2.5. Cnossen, Definitions 1.7.1 and 4.1.6 and Lemmas 2.4.8 and 4.1.7. [Hub #380](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/380) · [lean-formalizations#236](https://github.com/higher-category-formalization/lean-formalizations/pull/236)

For HA-W4, `cylinderMappingFiber` is the strict fiber of the two actual endpoint evaluations on the internal hom out of the standard edge. The two braided endpoint identities compare with Mathlib's standard inclusions. `cylinderMappingFiberHomEquiv` identifies maps into the fiber with actual cylinder maps with their two endpoint restrictions, naturally in any test simplicial set. The construction works for arbitrary same-universe simplicial sets and vertices. Lurie HTT, §1.2.2 and Notation 1.2.7.2. Cnossen, Lemma 4.1.7. [Hub #387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/387) · [lean-formalizations#239](https://github.com/higher-category-formalization/lean-formalizations/pull/239)

For HA-W4, `cylinderToSuffixPointJoin` and `cylinderToPrefixPointJoin` send the standard simplex cylinder to the actual joins with a point in the last and first positions respectively. The two opposite sides are preserved as the base or collapsed to the added point, with both endpoint equations and naturality for every simplex operator. The general ordered block comparison is natural in both blocks and in the base. Lurie HTT, §1.2.2, Remark 1.2.2.5, Definition 1.2.8.1 and Notation 1.2.7.2. [Hub #390](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/390) · [lean-formalizations#242](https://github.com/higher-category-formalization/lean-formalizations/pull/242)

For HA-W4, `rightMappingSpaceToCylinderFiber` and `leftMappingSpaceToCylinderFiber` are actual maps into the same strict cylinder fiber. Their computation lemmas identify each map on standard-simplex tests with precomposition of the actual join map by the corresponding point-join collapse. `leftMappingSpaceHomEquiv` gives the natural left join correspondence on arbitrary test shapes. The construction works in any common universe of simplicial sets. Lurie HTT, §1.2.2, Remark 1.2.2.5, Definition 1.2.8.1 and Notation 1.2.7.2. Cnossen, Lemma 4.1.7. [Hub #395](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/395) · [lean-formalizations#244](https://github.com/higher-category-formalization/lean-formalizations/pull/244)

For HA-W4, `innerFibration_arrowEndpoints` proves that the actual ordered pair of endpoint evaluations from the arrow simplicial set is an inner fibration. The factorization is restriction along the monomorphism of the two vertices followed by the product isomorphism. Then `cylinderMappingFiber_quasicategory` applies base change to the strict fiber at the specified pair. The ambient assumption is a quasicategory in one common simplicial universe. Lurie HTT, Notation 1.2.7.2, Proposition 1.2.7.3(1), and Corollary 2.3.2.5. [Hub #400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/400) · [lean-formalizations#248](https://github.com/higher-category-formalization/lean-formalizations/pull/248)

For HA-W4, the two actual simplex cylinder collapses are split epimorphisms, with sections given by their distinct maximal ordered simplices. Cancelling them on simplex tests proves `mono_rightMappingSpaceToCylinderFiber` and `mono_leftMappingSpaceToCylinderFiber` for an arbitrary simplicial set. Lurie HTT, Remark 1.2.2.5. [Hub #407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/407) · [lean-formalizations#252](https://github.com/higher-category-formalization/lean-formalizations/pull/252)

For HA-W4, `cylinderMappingFiber_kanComplex` proves the Kan condition for the actual strict cylinder fiber of a quasicategory. A first outer horn becomes a relative prism whose distinguished edge maps to the identity at the fixed source. The filler retains the actual horn and both endpoint restrictions. Together with the inner horns, this gives the left horn criterion. Lurie HTT, Remark 1.2.2.5 and Proposition 1.2.5.1(2)–(4). [Hub #411](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/411) · [lean-formalizations#256](https://github.com/higher-category-formalization/lean-formalizations/pull/256)

For HA-W4, `fixedSourceArrows` is the actual strict fiber of source evaluation, with actual target evaluation `fixedSourceArrowsTarget`. Its target is a base change of the simultaneous endpoint map. `exists_cylinder_firstHornExtension_fixedSource` lifts the first outer horn while holding the source fixed and giving the prescribed target, so `leftFibrations_fixedSourceArrowsTarget` is the left fibration of this family in a quasicategory. Lurie HTT, Notation 1.2.7.2, Remark 1.2.2.5 and Definition 2.0.0.3. [Hub #416](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/416) · [lean-formalizations#259](https://github.com/higher-category-formalization/lean-formalizations/pull/259)

For HA-W4, `pointUndercategoryToFixedSourceArrows` compares the actual point undercategory to the strict source fiber of the arrow simplicial set and preserves the actual projection to the target. On every simplex it uses the actual join map and the prefix collapse. `fixedSourceTargetFiberIso` identifies the strict target fiber with the ordered endpoint pullback, and `pointUndercategoryToFixedSourceArrowsFiber_comp_iso` identifies the induced fiber map with the actual left mapping comparison. The statement holds for arbitrary simplicial sets in one common universe. Lurie HTT, Remark 1.2.2.5, Notation 1.2.7.2, Proposition 1.2.9.2 and Remark 1.2.9.5. [Hub #423](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/423) · [lean-formalizations#264](https://github.com/higher-category-formalization/lean-formalizations/pull/264)

For HA-W4, `pointFatJoin` is the actual cylinder pushout collapsing the lower endpoint, and `pointFatJoinComparison` is its canonical map to the ordinary point join. The comparison agrees with the cylinder collapse on standard simplices, preserves the point and both endpoint formulas, and is natural for arbitrary simplicial maps in one common universe. Lurie HTT, Remark 1.2.2.5, Definition 4.2.1.1 and construction in Proposition 4.2.1.2. [Hub #428](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/428) · [lean-formalizations#269](https://github.com/higher-category-formalization/lean-formalizations/pull/269)

For HA-W4, `prefixPointJoinCylinderSection` is the concrete section of the actual standard-simplex prefix collapse. The actual deformation `prefixCylinderDeformation` runs from collapse followed by the section to the identity by `ι₀_prefixCylinderDeformation` and `ι₁_prefixCylinderDeformation`, fixing the upper face throughout. The construction uses only the ordinal products of standard simplices, all in a common universe. Lurie HTT, Definition 4.2.1.1 and Proposition 4.2.1.2. [Hub #434](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/434) · [lean-formalizations#272](https://github.com/higher-category-formalization/lean-formalizations/pull/272)

For HA-W4, the actual standard fat point join comparison has the strict section `pointFatJoinStdSection`. The cylinder homotopy descends through its defining pushout, using preservation by right tensor. The endpoint declarations `ι₀_pointFatJoinStdDeformation` and `ι₁_pointFatJoinStdDeformation` identify comparison followed by section and the identity. The homotopy is constant at every vertex by `pointFatJoinStdDeformation_onVertex`. These are simplicial-set statements in a common universe. Lurie HTT, Definition 4.2.1.1 and Proposition 4.2.1.2. [Hub #443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/443) · [lean-formalizations#276](https://github.com/higher-category-formalization/lean-formalizations/pull/276)

For HA-W4, `exists_firstOuterTwoHorn_extension_of_attach` extends the actual first outer two-horn across a supplied positive-dimensional simplex attachment into a quasicategory. The indicated initial corner edge has an inverse with both triangles. The result preserves the old triangle and the entire given horn under the actual restriction maps. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #446](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/446) · [lean-formalizations#279](https://github.com/higher-category-formalization/lean-formalizations/pull/279)

For HA-W4, `exists_firstOuterTwoHorn_extension_of_attach_family` glues the entire positive-dimensional stage of a simplicial skeletal attachment. For each cell its actual corner edge is invertible in the target quasicategory. The extension preserves the whole prior triangle and the supplied horn via the actual tensor and coproduct maps. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #450](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/450) · [lean-formalizations#281](https://github.com/higher-category-formalization/lean-formalizations/pull/281)

For HA-W4, `exists_firstOuterTwoHorn_extension_of_mono_surjective_vertices` extends the first outer two-horn along the actual relative skeleton of a simplicial monomorphism surjective on vertices. In a quasicategory target, the supplied compatible triangle extends if each positive attaching corner is invertible. The tensor-preserved colimit preserves the entire original horn and the original triangle. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #454](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/454) · [lean-formalizations#284](https://github.com/higher-category-formalization/lean-formalizations/pull/284)

For HA-W4, `exists_firstOuterTwoHorn_extension_of_vertex_constant` extends a first outer two-horn that is constant on each whole vertex cylinder to a triangle with the same values on those cylinders. With a simplicial base and a quasicategory target in one universe, the proof starts from the projection on the actual zero skeleton. An initial corner is the identity at the prescribed vertex, computed using `firstOuterTwoHornPrismHornCorner_snd`. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #457](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/457) · [lean-formalizations#287](https://github.com/higher-category-formalization/lean-formalizations/pull/287)

For HA-W4, `exists_leftInverseTriangle_of_vertex_constant_homotopy` constructs the actual triangle with first face the specified vertex-constant homotopy and second face the time-constant edge at its source. The extension preserves all actual vertex cylinders. The statement takes a simplicial base and a quasicategory target in one universe. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #463](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/463) · [lean-formalizations#290](https://github.com/higher-category-formalization/lean-formalizations/pull/290)

For HA-W4, `categoricalEquivalences_of_vertex_constant_deformation` proves the categorical equivalence of a simplicial map with a strict section and a vertex-constant deformation, by producing both inverse relations in the homotopy category of maps into every quasicategory. `categoricalEquivalences_pointFatJoinComparison_stdSimplex` applies this test to the actual fat-to-ordinary point join comparison on every standard simplex. The simplicial sets and test quasicategories are in one universe. Lurie HTT, Definition 4.2.1.1 and Proposition 4.2.1.2. Riehl–Verity, Proposition D.4.6 and Corollary D.4.16. [Hub #467](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/467) · [lean-formalizations#293](https://github.com/higher-category-formalization/lean-formalizations/pull/293)

For HA-W4, `pointFatJoinUnderAdjunction` presents the actual fat point join under its point as left adjoint to the strict source fiber of the arrow simplicial set. Its hom equivalence computes the entire cylinder, with naturality in the simplicial set being joined and the pointed target. `pointFatJoinUnderLeft_preservesColimits` gives colimit preservation under the point for arbitrary diagram universes. The underlying simplicial sets use one common universe. Lurie HTT, Definition 4.2.1.1 and Proposition 4.2.1.2. [Hub #470](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/470) · [lean-formalizations#298](https://github.com/higher-category-formalization/lean-formalizations/pull/298)

For HA-W4, `hasSimplicialHomotopyInverse_equivalenceCoreMap_of_categoricalEquivalences` constructs a single actual simplicial inverse up to homotopy on both sides for the induced map of equivalence cores of a categorical equivalence of quasicategories. The entire coherent cylinders factor through the core inclusions with their specified endpoint maps. `rlp_monomorphisms_equivalenceCoreMap_of_categoricalEquivalences` shows that the core map of an isofibration with quasicategory target and categorical equivalence lifts all monomorphisms. Riehl–Verity, Corollary 1.1.16 and Definitions 1.1.17 and 1.1.23. [Hub #474](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/474) · [lean-formalizations#300](https://github.com/higher-category-formalization/lean-formalizations/pull/300)

For HA-W4, `bijective_hoIsoClasses_equivalenceCore_inclusion` identifies the actual equivalence core isomorphism classes with the ambient quasicategory isomorphism classes. The two lifts are the original point and coherent interval with both specified endpoints. `bijective_hoIsoClasses_of_rlp_equivalenceCoreMap` transfers monomorphism lifting on the actual core map to a bijection on ambient isomorphism classes. Riehl–Verity, Corollary 1.1.16 and the maximal Kan subcomplex discussion in §1.1. [Hub #479](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/479) · [lean-formalizations#304](https://github.com/higher-category-formalization/lean-formalizations/pull/304)

For HA-W4, `isPullback_equivalenceCoreMap_of_fibration` shows that the actual equivalence cores of a supplied simplicial pullback form a pullback when one core map is a Kan fibration and the opposite source is a quasicategory. The comparison retains both given projections. `isPullback_equivalenceCoreMap_of_quasicategoryIsofibrations` specializes this to an isofibration with quasicategory base. Riehl–Verity, Corollary 1.1.16 and §§1.1, 1.3.7. [Hub #482](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/482) · [lean-formalizations#307](https://github.com/higher-category-formalization/lean-formalizations/pull/307)

For HA-W4, `isPullback_pre_of_isPushout` sends a supplied simplicial pushout to the actual pullback of the four internal hom restrictions into an arbitrary fixed simplicial target. The proof uses tensoring the pushout and uncurrying, with both actual projections. `quasicategoryIsofibrations_pre_of_mono` gives the isofibration condition for restriction along a monomorphism into a quasicategory. Lurie HTT, Proposition 4.2.1.2. Riehl–Verity, Proposition D.5.2(ii). [Hub #486](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/486) · [lean-formalizations#310](https://github.com/higher-category-formalization/lean-formalizations/pull/310)

For HA-W4, `categoricalAnodyneExtensions_of_isPushout` proves that a supplied pushout of a categorical anodyne extension is categorical anodyne, with the corresponding stability instance. For each quasicategory the actual core of the restriction is a pullback, so base change transfers lifting against all monomorphisms and hence bijectivity on ambient homotopy-category isomorphism classes. The simplicial sets and the test quasicategories lie in a common universe. Lurie HTT, §2.2.5 and Proposition 4.2.1.2. Riehl–Verity, Proposition D.5.2(ii). [Hub #491](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/491) · [lean-formalizations#315](https://github.com/higher-category-formalization/lean-formalizations/pull/315)

## Exact categories and Waldhausen K-theory (HA-W5)

| Stage | Statement and hypotheses | Dependencies for formalization |
|---|---|---|
| Stable categories and exact functors | For a fixed size bound, use essentially small stable ∞-categories and exact functors in $\mathrm{Cat}^{\mathrm{ex}}_\infty$. Between stable categories, exactness agrees with preservation of finite limits and with preservation of finite colimits. Lurie HA, Proposition 1.1.4.1. Cnossen, Proposition 4.2.5 and Definition 4.2.7. | The HA-1 declarations above supply the zero-object and square inputs. The stability characterization and exactness criteria belong to HA-W2 and HA-W4. |
| Waldhausen structure (KT-2) | Use the maximal ingressives, consisting of all arrows, on an essentially small stable category. An exact functor preserves zero and pushouts and therefore gives a Waldhausen exact functor for these structures. General Waldhausen categories instead require a subcategory of ingressives containing the equivalences and arrows from zero, with pushouts of ingressives existing and remaining ingressive. Barwick (2016), Definitions 1.11 and 2.7 and Example 2.11. | The stable input uses finite pushouts and the exact-functor criterion. The model also needs the category of pairs and functorial pushouts. |
| The simplicial construction and connective K-theory (KT-2) | The degree-$m$ data are totally filtered objects, chains of $m$ ingressives starting at zero. A simplicial operator selects the corresponding subchain and takes the successive objects modulo the newly selected starting object. The Waldhausen cocartesian fibration assembles these choices coherently. For a Waldhausen category $C$, taking the cores degreewise gives $K(C)\simeq\Omega\lvert S_\bullet(C)^\simeq\rvert$ as a space. Barwick (2016), Definitions 5.1 and 5.14, Notation 5.15, Theorem 5.21 and Corollary 10.9 with its subsequent specialization. | Requires quotient pushouts, cocartesian transport over $N(\Delta^{\mathrm{op}})$, cores, realization in spaces and based loops. |
| Additivity (KT-3) | Barwick defines connective K-theory by additivizing the core functor $\iota$. For an additive space-valued theory $\phi$, precomposing with $\iota\to K$ identifies the spaces of natural transformations $\mathrm{Map}(K,\phi)$ and $\mathrm{Map}(\iota,\phi)$. Barwick (2016), Theorem 7.4, Corollaries 7.7 and 7.14, Proposition 7.11, Definition 10.1 and Proposition 10.2. | Requires the Waldhausen theories and their additivization. [Hub #26](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/26) also tracks the BGT exact-sequence and corepresentability milestones. |

[Barwick (2016), published version](https://raw.githubusercontent.com/clarkbar/clarkbar.github.io/98f299fbb29ebbd58593ad7d288d90aaad39a956/papers/OnthealgebraicKtheoryofhighercategories.pdf) · [Cnossen, Chapters 1 and 4](https://raw.githubusercontent.com/BastiaanCnossen/bastiaancnossen.github.io/62afa22d6bab4759eed317c60a7a3dca78f2502c/notes/stable-homotopy-higher-algebra.pdf)

### BGT exact sequences and additive invariants

| Stage | Statement and hypotheses | Dependencies for formalization |
|---|---|---|
| Exact and split-exact sequences (KT-1) | For small stable categories with exact functors $A\to B\to C$, exactness is defined by the Ind-completed sequence. It amounts to a zero composite, a fully faithful first functor and an equivalence $\mathrm{Idem}(B/A)\simeq\mathrm{Idem}(C)$ induced by the quotient. Split exactness also specifies exact right adjoints to the two functors, with the unit on $A$ and the counit on $C$ equivalences. BGT (2013), Definitions 5.12 and 5.18 and Proposition 5.13, at $\kappa=\omega$. | Requires the HA-1 exact-functor API, Ind-completion, Verdier quotients and idempotent completion. The idempotent-complete domain $\mathrm{Cat}^{\mathrm{perf}}_\infty$ uses the same exact functors. |
| Universal additive invariant (KT-3) | BGT's additive invariants take values in a stable presentable ∞-category $D$, invert Morita equivalences, preserve filtered colimits, and carry split-exact sequences to direct sums via the splitting maps. Morita equivalences induce equivalences on idempotent completions. Precomposition with $\mathcal U_{\mathrm{add}}$ identifies colimit-preserving functors out of $\mathcal M_{\mathrm{add}}$ with these additive invariants. BGT (2013), Definitions 2.14 and 6.1 and Theorem 6.10. | Requires the Morita localization of the small stable domain and the stable presentable category of additive motives. Barwick's universal property above uses additive theories on Waldhausen categories, with the core functor as its input. |
| Connective corepresentability (KT-3) | For $A$ small stable and $B$ a compact object of $\mathrm{Cat}^{\mathrm{perf}}_\infty$, the mapping spectrum from $\mathcal U_{\mathrm{add}}(B)$ to $\mathcal U_{\mathrm{add}}(A)$ is $K(\mathrm{Fun}^{\mathrm{ex}}(B,\mathrm{Idem}(A)))$. For $B=\mathrm{Sp}^{\omega}$ this is $K(\mathrm{Idem}(A))$, and for idempotent-complete $A$ it is $K(A)$. BGT (2013), Theorem 7.13. | Requires the connective K-theory construction, mapping spectra of motives and the compact spectrum object $\mathrm{Sp}^{\omega}$. Comparing with the Waldhausen route uses the maximal Waldhausen pair on stable categories and compatible coherent $S_\bullet$ constructions. |

[BGT (2013), published citation](https://doi.org/10.2140/gt.2013.17.733) · [BGT paper source](https://github.com/kirill-kondrashov/raw/blob/f2e9d34b988732d789fdb7a9321b13ddacc6fca7/refs/blumberg-gepner-tabuada-universal-characterization-higher-algebraic-k-theory-1001.2282.tex)

## Dependencies

- **Depends on**: [01. Basic $(\infty,1)$-Categories](01-infty-categories-basics.md), [02. Fibrations & Straightening](02-fibrations-and-straightening.md), [03. Presentability & HTT](03-presentability-and-htt.md)
