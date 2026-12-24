# Reading cofinality across the Book, shared Lean and Rzk

Start with the interval 0 → 1. Selecting 1 is final. Selecting 0 fails
because there is no arrow 1 → 0. The direction of this arrow fixes the
convention for the whole table.

| HTT (IAS, April 2017) | Book and shared Lean | Synthetic formulation | What connects them |
|---|---|---|---|
| 4.1.1.1, p. 223 · cofinal | [IsCofinal and its comparison][cof] test restriction against right fibrations. The shared [IsRightCofinal][right] uses the same restriction. | [is-final-functor][final] tests sections of contravariant families. | An iff in Lean translates the two right-fibration predicates. Comparing arbitrary right fibrations with the synthetic families still requires a model correspondence. |
| 4.1.3.1, p. 236 · comma object under d | [simplicialUndercategoryIsoShared][join] is an isomorphism given by the identity. Its projection equation is explicit. Form the pullback along f. | [comma-under][under] pairs a with an arrow d → f(a). | Same variance. Reversing the arrow changes to the initial-functor test. An identification of the two comma objects across systems remains open here. |
| Weak contractibility in 4.1.3.1 | [Geometric map to a point][weak] ↔ [invertibility after Kan replacement][compare]. | [Constant functions into every discrete S][discrete] induce equivalences. | The Lean iff is proved for X in SSet.{u}. Transferring the quantification over S would require a comparison of universes and test objects. |
| Joyal’s Theorem A | [Book][compare] reuses [the shared theorem][shared] for C,D in SSet.{u}, with D a quasicategory. | [quillen-theorem-A-final][rzk] assumes A,B in U, Segal B, FunExt and ExtExt. The [sufficient direction][one] takes FunExt alone. | The shared proof is a dependency. The separate Rzk statement supplies a direction and hypotheses check. No cross-system equivalence is asserted. |
| 5.3.1.22, p. 388 · cofinal diagonal | [Book][diag] ranges over all K in SSet.{u} with fewer than κ nondegenerate simplices for regular κ in Cardinal.{v}. | [Rzk][shape] fixes I in U and tests weak contractibility of cocones. | The missing step is comparison of the shapes and size bounds. See [the existing boundary][boundary]. |

## Executable controls

Run `python3 -m unittest discover -s scripts -p test_cofinality_models.py`.
The source checks detect lexical drift in mounted declarations. The independent
finite calculation exercises the expected behavior, without invoking a prover.

For each of 126 monotone maps between chains of zero through four elements,
compute the two tests separately.

1. The objects above d form a final segment of the source. Each nonempty
   segment has a least element, so its nerve is contractible.
2. A subterminal presheaf is supported on an initial segment, possibly empty.
   It has a unique global section exactly for full support. After restriction
   this happens exactly when the support contains the image. On chains these
   tests suffice because any image missing the top lies in a proper initial
   segment. Both tests are vacuous for the unique map between empty chains.

Test the reversed inequality on both endpoints, composition and the failure
of cancellation on the wrong side. The four-element height-one poset with
two minima below two maxima shows the limit of connectivity alone. Its nerve
has four edges, four vertices and no nondegenerate higher cells, so its first
Betti number is one. The map to a point passes the connectedness test but
fails the weak contractibility test.

Compare [Lean endpoints and collapse][examples], [composition][comp],
[an equivalence identifying vertices][equiv] and [the Rzk interval][interval].
The last file proves the positive endpoint tests and explicitly leaves the
opposite negative tests open at this pin. A finite calculation cannot supply
those Rzk proofs.

[cof]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter4/Cofinality.lean#L52-L69
[right]: https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/LeanFormalizations/Quasicategories/Cofinality.lean#L40-L48
[join]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter2/UndercategoryFiberPushouts.lean#L36-L57
[weak]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter1/WeakContractibility.lean#L25-L34
[compare]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter4/QuillenTheoremA.lean#L62-L111
[shared]: https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/LeanFormalizations/Quasicategories/QuillenTheoremA.lean#L81-L101
[diag]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L543-L560
[examples]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/Examples/Cofinality.lean#L38-L62
[comp]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter4/CofinalComposition.lean#L45-L57
[equiv]: https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/Examples/CofinalCategoricalEquivalences.lean#L13-L25
[under]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/04-pointwise-right-kan-extensions.rzk.md#L18-L24
[final]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/05-quillen-theorem-a.rzk.md#L62-L69
[discrete]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/05-quillen-theorem-a.rzk.md#L33-L43
[rzk]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/05-quillen-theorem-a.rzk.md#L647-L660
[one]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/05-quillen-theorem-a.rzk.md#L170-L180
[shape]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/99xa-diagonal-cofinality.rzk.md#L8-L18
[interval]: https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/src/categories/81b-interval-endpoint-cofinality.rzk.md#L1-L66
[boundary]: ../okf/blueprint/03-presentability-and-htt.md
