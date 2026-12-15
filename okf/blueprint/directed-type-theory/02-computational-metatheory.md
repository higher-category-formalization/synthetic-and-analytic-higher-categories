---
type: blueprint
title: "Computational metatheory"
description: "DTT II · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-15"
---

# Computational metatheory

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1590) · [C1 computational metatheory](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/03-normalization/checking.md)

## Paper scope

C1 uses two modes, four typed context actions, finite shape expressions, ordered prescriptions, explicit witnesses and typed equality. N and K give paper algorithms. Convert searches equality derivations for normal representatives. A practical evaluator still needs a termination and completeness proof.

## Mounted evidence and limits

[#1612](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1612) gives mixed substitution for checked legacy judgments. [#1616](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1616) checks annotated modal heads. [#1617](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1617) and [#1651](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1651) cover order certificates and a restricted split. These results do not decide every C1 guard. [#1093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1093)–[#1094](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1094) and [#1373](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1373)–[#1374](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1374) give historical CLI and source results. [#1655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1655) discharges two ordered named uses. [#1659](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1659#issuecomment-7724519553) checks three ordered uses for two historical clients with caller-selected keys. DTT-II.9 remains open for ordered imports from source bytes and installed C1 checking in [#1671](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1671).

## Next Lean work

M1 → M2 → M3 · Start [#1662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1662) and [#1663](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1663) independently. The structural verifier precedes the practical converter. Keep rejection separate from incomplete search. Use [#1612](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1612), [#1616](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1616) and [#1617](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1617) only on the shared fragment. N and K give paper procedures. Efficient certified evaluation remains open.

## Comparison

Require a nonempty increasing Boolean chain. Compute each inequality over the entire chain before combining truth values. Endpoint tests alone miss the generic edge. Check explicit proofs independently of conversion. Preserve a resource-limit outcome distinct from rejection. Record the scoped verdict in [#1596](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1596) [#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597). Use the [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md) and [generated inventory](../../generated/inventory.json) to locate the mounted declarations.
