---
type: blueprint
title: "Applications and specified maps"
description: "DTT IV · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-16"
---

# Applications and specified maps

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1592](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1592) · [Five applications and their universal properties](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/applications.md)

## Paper scope

VA §§2–6 identifies five maps to compare. Additional semantic hypotheses supply universality. Phase II retains its general cosmos and exact-square criteria.

## Mounted evidence and limits

Keep [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706) and [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707) as analytic targets. [#1372](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1372) extracts a conditional section and leaves model validity and FunExt visible. [#1391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391) and [#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392) record the source gaps. Independent analytic work includes [#1607](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1607)–[#1611](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1611).

### Restriction of a specified right-Kan cone (DTT-IV.4)

Lean #709 proves that restricting the native outgoing-comma cone along the identity insertion recovers the supplied counit pasted with the actual whiskered competitor. Its formula includes both projection transports and the unitors. The construction uses a quotient representative in the native homotopy 2-category. The walking-isomorphism regression checks this case on a projection that fails to be an isomorphism. This is **Source-faithful** for the specified class-level calculation. VA §5 still requires local limits at every apex after further flat change, comparison of the actual mapping spaces, and the base-change mate. [Mounted theorem](https://github.com/higher-category-formalization/lean-formalizations/blob/79f7e27748152a2b4d14180fe5f6c3fd61540793/LeanFormalizations/InfinityCosmos/NativeRightKanIdentityInsertion.lean#L80) · [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/709#issuecomment-7761870895) · [VA §5](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/applications.md#5-local-limits-and-the-designated-right-extension)

### Composition and one-sided cancellation of cofinal maps (DTT-IV.7)

Lean `8ee304188d38b22d3972836a7a7f75c9c4a04c41` supplies the [#1607](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1607) result. Local correctness passes. Source applicability is **Source-faithful** for the full biconditional of HTT Proposition 4.1.1.3(2) in simplicial sets and its dual. [Independent review](https://github.com/higher-category-formalization/lean-formalizations/pull/688#pullrequestreview-6343148415).

| Evidence | Mounted result |
| --- | --- |
| Paper | In HTT 4.1.1.1 a right fibration tests the restriction of sections. Proposition 4.1.1.3(2) assumes the first map is cofinal. Warning 4.1.1.4 states that cofinality of the second map and of the composite can hold when the first map fails cofinality. [HTT, April 2017, pp. 223–224](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=241) |
| Executable | The addition consists of Lean definitions of the maps and proofs about them. The imported theorem module passes the warning-free Lean build. [Mounted module](https://github.com/higher-category-formalization/lean-formalizations/blob/8ee304188d38b22d3972836a7a7f75c9c4a04c41/LeanFormalizations/Quasicategories/CofinalComposition.lean) |
| Local Lean proof | `sectionSpaceBaseChange` gives the actual isomorphism with sections of the pulled-back fibration. `sectionSpaceRestriction_baseChange` gives the restriction square. This compares restriction along a cofinal map for every right fibration and every base diagram. The left fibration calculation is dual. [Restriction comparison](https://github.com/higher-category-formalization/lean-formalizations/blob/8ee304188d38b22d3972836a7a7f75c9c4a04c41/LeanFormalizations/Quasicategories/CofinalComposition.lean#L94-L163) |
| General Lean theorem | For arbitrary simplicial sets in one universe, if `f` is right cofinal, `isRightCofinal_comp_iff` identifies right cofinality of `f ≫ g` with right cofinality of `g`. The left analogue uses the corresponding left tests. Neither map needs to be a monomorphism. [Composition theorems](https://github.com/higher-category-formalization/lean-formalizations/blob/8ee304188d38b22d3972836a7a7f75c9c4a04c41/LeanFormalizations/Quasicategories/CofinalComposition.lean#L165-L200) |
| Concrete instance | The independent check recovers cofinality of the nonmonic collapse of the interval to a point by cancellation with the terminal-vertex inclusion. Composing the initial-vertex inclusion with that same collapse gives the control where the second map and the composite are cofinal and the initial-vertex inclusion fails cofinality. The mounted corollaries give the actual restriction maps on colimit cocones and limit cones in a quasicategory. [Reviewer probes](https://github.com/higher-category-formalization/lean-formalizations/pull/688#pullrequestreview-6343148415) · [Applications](https://github.com/higher-category-formalization/lean-formalizations/blob/8ee304188d38b22d3972836a7a7f75c9c4a04c41/LeanFormalizations/Quasicategories/CofinalComposition.lean#L208-L224) |
| Comparison | The mounted result uses simplicial sets and retains the target quasicategory hypothesis in the applications. The internal comparison under all generalized flat changes, the converse for the indicated tests and the smooth pullback input are separate. #1598 still needs the mounted #1608 input. [#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598) · [#1608](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1608) |

### Prescribed higher extensions under local equivalence (DTT-IV.8)

The #1601 review gives a **Source-faithful** comparison for preservation of supplied absolute liftings and for reflection under local hom-category full faithfulness. It also identifies the specified counit and the supplied family limit at the level of classes. Applicability to higher completion fibers is **Conditional**. The Phase III interpretation on generalized flat tests remains unverified. [Exact #1601 report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1592#issuecomment-7761567501) · [Independent review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601#issuecomment-7761568176)

| Mounted result | Hypotheses and conclusion |
| --- | --- |
| Single prescribed extension (#1882) | The actual powered-core restriction along a simplicial mono is a Kan fibration. Under a local categorical equivalence, postcomposition over the common Kan parameter induces a simplicial homotopy inverse on the total extension spaces. The reverse walking-arrow boundary tests the empty case. [Lean #710 review](https://github.com/higher-category-formalization/lean-formalizations/pull/710#issuecomment-7762225027) |
| Countable presented towers (#1892) | The comparison uses the previous component on the parameter and postcomposition on the actual full diagram. Starting from Kan spaces and a simplicial homotopy equivalence, the prescribed-extension presentations give Kan successor transitions and homotopy equivalences at the stages and at the inverse limit. The shapes and target quasicategories may vary. [Lean #711 review](https://github.com/higher-category-formalization/lean-formalizations/pull/711#issuecomment-7763475683) |
| Simultaneous attachment (#1895) | For a small family of boundary inclusions presented as simplicial monos, the product of powered-core restrictions is a Kan fibration. A simplicial homotopy equivalence of the two Kan parameters, compatible boundaries and componentwise categorical equivalences induce a simplicial homotopy inverse on the total extension spaces. The regression checks an edge and a triangle over the same parameter, and the empty-family case. [Lean #712 review](https://github.com/higher-category-formalization/lean-formalizations/pull/712#issuecomment-7763797260) |
| Relative fibers of countable towers (#1897) | For towers presented by simultaneous attachments as above, assume Kan initial stages and a simplicial homotopy equivalence between them. The limit projections to level zero are Kan fibrations. A compatible simplicial homotopy equivalence of Kan parameters induces one on the pullbacks of those projections, including the fiber at a vertex and at its image. [Lean #713 review](https://github.com/higher-category-formalization/lean-formalizations/pull/713#issuecomment-7764356719) · [Six evidence fields](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1897#issuecomment-7764368516) |

These are **Source-faithful** steps of Phase II 3a I §4 and the external comparison retained by Phase III §18. The actual walking-adjunction filtration, identification of the particular witness fibers, eligibility and interpreted proof transfer remain open. [Phase II higher prescriptions](https://github.com/higher-category-formalization/directed-type-theory/blob/71ea4d7bdad1fb94a9161ef610d7b3c77338e68b/okf/phase2/07-cosmos/cosmos.md#4-higher-prescriptions) · [Phase III dependency map](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/08-synthesis/dependency-map.md#L273-L283)

## Next Lean work

M4 and M5 · Use [#1607](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1607) and [#1608](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1608) for composition and smooth pullback. Prioritize [#1676](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1676) for the opposite orientation and [#1677](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1677) for the specified counit map. Continue [#1609](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1609)–[#1611](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1611) independently. For each application prove the finite operation, then separately identify the actual map on competitors and establish universality.

## Comparison

Check all generalized flat parameters after further base changes. Construct the indicated map, then prove the property of that very map on the full class of competitors. Record the scoped verdict in [#1598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1598) [#1599](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1599) [#1600](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1600) [#1601](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1601). Use the [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md) and [generated inventory](../../generated/inventory.json) to locate the mounted declarations.

| Application | Finite construction | Additional analytic obligation |
| --- | --- | --- |
| Yoneda | Evaluation at identity | Equivalence on the actual space of sections |
| Cartesian transport | Projected edges and triangles | Cartesian universal property |
| Adjunctions | Transposes and prescribed faces | Coherent witnesses fixing those faces |
| Right Kan extension | Counit and pasted legs | Local limits over outgoing commas for every apex, stable under further changes |
| Cofinality | Restriction of sections | Contractible comma realizations and the full signed test |
