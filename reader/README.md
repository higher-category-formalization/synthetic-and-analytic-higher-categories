# HTT Reader · What did we prove?

Explore three results from Jacob Lurie’s *Higher Topos Theory* (IAS edition, April 9, 2017). Each link opens the code or ledger at [Book `93779082`](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv).

[Counterexample](#counterexample) · [Reuse](#reuse) · [Open comparison](#open-comparison) · [Search the complete Book offline](USAGE.md)

[Batch 11](https://github.com/higher-category-formalization/higher-topos-theory/pull/1877) reports a full Lean build and axiom audit at `bd3faafc`. The mounted tree is identical. Individual checks below cover the linked claims and revisions. A dash means no separate record here. Human comparisons concern the printed passage. They give no endorsement of the Lean code.

## Counterexample

**What if the homotopy moves the section?**

[Proposition 2.1.2.11 · IAS p. 65](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L135) (`refuted`)

Let p ∶ X → S have a section s and a homotopy over S from s ∘ p to the identity on X. Must s be left anodyne?

### A counterexample over a point

No. Take the nerve of the one-object category with endomorphism monoid (ℕ, ×). Zero gives the homotopy, yet the vertex inclusion fails a lifting test for left anodyne maps.

[Counterexample](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter2/SectionHomotopies.lean#L377-L385) · [Dual example](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter2/SectionHomotopies.lean#L388-L402)

### A sufficient extra equation

Require H ∘ (s × id) = s ∘ pr₁ on the section cylinder S × Δ¹. The two parts of the lifting construction now agree there. Reversing the endpoints gives the right-anodyne version.

[Corrected theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter2/SectionHomotopies.lean#L65-L82) · [Dual theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter2/SectionHomotopies.lean#L204-L211)

> The ledger keeps the printed claim refuted. The sufficient condition gives a separate theorem.

| HTT | Check | Scope of the linked evidence |
|---|---|---|
| 2.1.2.11 | Lean check | [b4153ca9](https://github.com/higher-category-formalization/higher-topos-theory/pull/1440#issuecomment-7965354369) Counterexamples and the implications with a fixed section. The printed claim remains refuted. |
| 2.1.2.11 | Independent review | [b4153ca9](https://github.com/higher-category-formalization/higher-topos-theory/pull/1440#issuecomment-7965354369) Agent review of the dual and the counterexample. Local correctness passed. The repair requires an extra equation. |
| 2.1.2.11 | Human source check | [Report #355 · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355#issuecomment-7892026179)  |

## Reuse

**How does one criterion prove both directions?**

[Theorem 4.1.3.1 · IAS p. 236](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L448) (`reused`) · [Proposition 5.3.1.22 · IAS p. 388](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L718) (`proved`)

Joyal’s Theorem A tests cofinality by weak contractibility of comma objects. In the interval 0 → 1 the inclusion of 1 is cofinal. The inclusion of 0 fails the test at 1 because its comma object is empty.

### From filteredness to cofinality

Let κ be regular and C a κ-filtered quasicategory. For every κ-small simplicial set K in the same universe as C, the diagonal C → Fun(K, C) is cofinal. By Theorem A it suffices to show that the comma objects are weakly contractible. The proof extends finite diagrams in them over cones.

[Theorem A in the Book](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter4/QuillenTheoremA.lean#L103-L111) · [Interval example](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/Examples/Cofinality.lean#L34-L48) · [Forward use](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L543-L550)

### From cofinality to filteredness

Assume all these diagonals are cofinal. Given a diagram, Theorem A gives a weakly contractible comma object. A vertex supplies a map to a constant diagram. A cylinder comparison turns it into a cone.

[Converse use](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L388-L396) · [Both directions](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L555-L560)

> The Book reuses Theorem A from the shared library. It proves the diagonal criterion in Chapter 5.

| HTT | Check | Scope of the linked evidence |
|---|---|---|
| 4.1.3.1 | Lean check | [474d5fef](https://github.com/higher-category-formalization/higher-topos-theory/pull/200#issuecomment-7732190535) The integration review records a full build, all 49 Lean tests and the axiom checks at this earlier revision. |
| 4.1.3.1 | Independent review | [f266127d](https://github.com/higher-category-formalization/higher-topos-theory/pull/193#issuecomment-7725912469) Earlier agent review of the same-universe statement. The module changed later. This review covers the cited revision only. |
| 4.1.3.1 | Human source check | — |
| 5.3.1.22 | Lean check | [c33ec3a3](https://github.com/higher-category-formalization/higher-topos-theory/pull/297#issuecomment-7787300631) The author reports a full build including tests and the axiom audit for the diagonal criterion. |
| 5.3.1.22 | Independent review | [3edfcb99](https://github.com/higher-category-formalization/higher-topos-theory/pull/297#issuecomment-7781141170) An independent agent rechecked the source account and the universe of the test diagrams. |
| 5.3.1.22 | Human source check | — |

## Open comparison

**Why is this definition still open?**

[Definition 5.5.3.1 · IAS p. 466](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/docs/ledger.csv#L874) (`planned`)

The Book already constructs Prᴸ and Prᴿ, two ∞-categories of presentable ∞-categories. The outstanding question concerns the formulation of accessibility.

### Available in Lean

Morphisms in Prᴸ preserve small colimits. Those in Prᴿ are accessible and preserve small limits. The construction uses the compact-generation formulation in 5.4.2.2(3).

[The two definitions](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/PresentableSubcategories.lean#L962-L970)

### Still to compare

Definition 5.4.2.1 uses an Ind-κ presentation. At this revision the Book proves that this implies compact generation. The reverse implication remains to be supplied.

[Ind-κ presentation](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/AccessibleCoproducts.lean#L1912-L1925) · [Direction already proved](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/AccessibleCoproducts.lean#L1926-L1944)

> Batch 11 left this entry planned. It contributes nothing to the covered count at this revision.

| HTT | Check | Scope of the linked evidence |
|---|---|---|
| 5.5.3.1 | Lean check | [96f0e98e](https://github.com/higher-category-formalization/higher-topos-theory/pull/1551#issuecomment-7978706839) The module, example, import tests and axiom audit were checked for the compact-generation construction. |
| 5.5.3.1 | Independent review | [96f0e98e](https://github.com/higher-category-formalization/higher-topos-theory/pull/1551#issuecomment-7978706839) The agent review predates the restriction of scope. The integration record leaves the comparison with Ind-κ open. |
| 5.5.3.1 | Human source check | — |
