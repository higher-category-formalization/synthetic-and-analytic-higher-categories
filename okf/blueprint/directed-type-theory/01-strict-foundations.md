---
type: blueprint
title: "Strict foundations"
description: "DTT I · Phase III target, earlier Lean evidence and the next comparison."
updated: "2026-12-15"
---

# Strict foundations

[Coverage map](index.md) · [Implementation order](implementation-roadmap.md) · [#1589](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1589) · [C1 split models and guards](https://github.com/higher-category-formalization/directed-type-theory/blob/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3/01-strictification/split-guards.md)

## Paper scope

S, T and J construct simultaneous split operations on the stated presheaf domain. Goodness is a pullback condition. A sufficient horizontal criterion does not establish the necessity claim for general moving domains.

## Mounted evidence and limits

[#1558](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1558) and [#1566](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1566) give selected identity and based elimination operations. [#1559](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1559) and [#1604](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1604) cover the fixed guard. [#1613](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1613)–[#1615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1615) give guard closure, weakening and two-piece gluing. [#1634](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1634) rules out a naive implicit introduction in the selected model. [#1643](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1643) retains the actual leaf value. No choice of a marked filler follows.

For DTT-I.3, Integrated §3 motivates the compatible-section calculation. Core #225 adds a local Lean proof for one final named restriction in an ordinary ordinal telescope. The concrete two-endpoint interval validates explicit forgetting with the ambient value retained and computes the prescription over the guard. The interpretation adds no executable checker coverage. General substitution and the C1 ordered extension judgment remain open. Both reviews pass at the bounded legacy scope and give conditional paper applicability. [Track 05](../05-rzk-core-and-cctt-semantics.md#checked-ordinary-and-cube-interchange-on-nested-horizontal-cuts-dtt-i3) · [Six evidence fields on #1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560#issuecomment-7724810853)

Core #228 glues compatible ordered prescriptions for a supplied unmarked fixed domain, computes the forced value after cartesian base change and retains the ambient leaf under explicit forgetting. Both independent reviews pass at that scope. [Track 05 evidence](../05-rzk-core-and-cctt-semantics.md#ordered-typed-patch-gluing-and-forced-evaluation-dtt-i3) · [#1673 handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1673#issuecomment-7725481137)

## Next Lean work

M4 · Prove goodness for supported guards in #1672 and construct the typed actions in #1674. To use the ordered patch theorem in the full DTT-I.3 judgment, interpret the checked guards and patches in the actual C1 telescope and prove compatibility with both typed substitutions. The general moving-extension criterion and marked fillers remain open. Use #1613–#1615 and #1560 at their established scopes. [#1672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1672) · [#1674](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1674) · [#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560)

## Comparison

The mounted overlap regression and pullback theorem provide new evidence for the bounded #1595 comparison. #1596 continues to use its mixed substitution and modal evidence. #1597 already has the earlier nonconstant section and gluing inputs for the grouped report. The new calculation adds cartesian forced evaluation at each test. The localized comparison in varying slices still needs the two substitution actions and their coherence. [#1595](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1595) · [#1596](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1596) · [#1597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1597) · [Generated inventory](../../generated/inventory.json)
