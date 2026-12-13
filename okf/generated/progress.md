---
type: progress-dashboard
title: Formalization Progress
description: Selected milestones, book coverage, project queues, proof advice and Rzk verification evidence.
---

# Formalization Progress

[HTT ledger](#higher-topos-theory-in-lean) · [Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · [Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)

## Organization roadmap

`██████████▎░░░░░░░░░` **51.9%** (14 / 27)

This score counts selected deliverables across [Blueprint tracks 00–05](../blueprint/index.md). Each row counts once. Complete means its stated deliverable is formalized. Partial means prerequisites or some of the deliverable are formalized. Specified means a target has been documented. Open means the deliverable remains open. The percentages describe these rows only. Whole-book coverage and verification evidence appear separately.

| Project | Selected milestones completed |
| --- | --- |
| sHoTT foundations (Rzk) | `████████████████████` **100.0%** (2 / 2) |
| Higher Topos Theory in Rzk | `████████████████░░░░` **80.0%** (4 / 5) |
| Quasicategories and fibrations in Lean | `███████████████░░░░░` **75.0%** (3 / 4) |
| Filtered colimits and presentability in Lean | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Rzk | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |
| Higher Algebra in Lean | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Algebraic K-theory | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 2) |
| Rzk–Lean model comparison | `█████████████▎░░░░░░` **66.7%** (2 / 3) |
| Rzk Core and Path 2 semantics | `██████▋░░░░░░░░░░░░░` **33.3%** (1 / 3) |

## Higher Topos Theory in Lean

Source: [HTT ledger at `6362ef2`](https://github.com/higher-category-formalization/higher-topos-theory/blob/6362ef2f723a8df875bc7c448f0ffa9c900026e4/docs/ledger.csv). Coverage counts `proved` and `reused` entries among all ledger items in each row.

| Scope | Coverage | Proved | Reused |
| --- | --- | ---: | ---: |
| **Full book** | `▊░░░░░░░░░░░░░░░░░░░` **3.8%** (65 / 1,730) | 53 | 12 |
| Chapter 1 | `████████░░░░░░░░░░░░` **40.0%** (44 / 110) | 32 | 12 |
| Chapter 2 | `██▎░░░░░░░░░░░░░░░░░` **11.9%** (21 / 177) | 21 | 0 |
| Chapter 3 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 128) | 0 | 0 |
| Chapter 4 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 162) | 0 | 0 |
| Chapter 5 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 427) | 0 | 0 |
| Chapter 6 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 297) | 0 | 0 |
| Chapter 7 | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 203) | 0 | 0 |
| Appendix A | `░░░░░░░░░░░░░░░░░░░░` **0.0%** (0 / 226) | 0 | 0 |

## Work queues

Hub snapshot **2026-12-13 21:48 JST**. Each work unit counts once in its lane. The last two columns count completed issues with `status:done` in rolling windows. Lane E also integrates changes without opening a work unit. Ready labels include released work on paused projects.

| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Rzk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Arzk+label%3Akind%3Awork-unit) | 0 | 1 | 2 | 0 | 3 | 117 |
| [B · Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Alean+label%3Akind%3Awork-unit) | 2 | 1 | 10 | 3 | 61 | 752 |
| [C · Core](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Acore+label%3Akind%3Awork-unit) | 0 | 1 | 9 | 19 | 2 | 52 |
| [D · Blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Ablueprint+label%3Akind%3Awork-unit) | 1 | 2 | 0 | 3 | 1 | 13 |
| [E · Integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Alane%3Aintegrator+label%3Akind%3Awork-unit) | 0 | 0 | 0 | 0 | 2 | 4 |

**Outside the tracked projects** [#1247](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1247), [#1249](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1249)

### Long-term projects

Parent checkboxes describe different goals. They do not affect the roadmap score. Linked work may serve multiple projects. Check current handoffs before claiming a unit. The [snapshot](issue-progress.json) includes all matched issue numbers.

| Tracker | Parent checklist | Linked work units | Current focus |
| --- | --- | --- | --- |
| [Higher Algebra #29](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29) | HA-W1, HA-W3, HA-W5 checked (3/6) | [**Paused**](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-7624932011) | Track 04 remains paused. The reviewed Rzk pullback recovery ([#549](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/549)) and Lean ordered twisted-arrow fiber comparison ([#634](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/634)) are mounted via [#906](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/906). Integration of these units does not resume the track or establish general stability. W5 covers K-theory specifications. |
| [Synthetic HTT #30](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | No stage checked (0/4) | Claimed [#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088) · In review [#1163](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1163), [#1168](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1168) | R1 has the fixed-shape diagonal criterion and final-object case ([#734](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/734)). A point and a final binary diagonal imply weak contractibility ([#1099](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1099)). The nullary case ([#1098](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1098)) and diagonal restriction at the iterated apex ([#1078](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1078)) are mounted. Binary products under separate preservation ([#1088](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1088)), cardinal-bounded filteredness and finite-limit commutation remain open. R3 has the canonical apex glue comparison for spans ([#733](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/733)), not general Giraud descent. The synthetic type-equivalence result ([#925](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/925)) and the shared simplicial postcomposition result ([#923](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/923)) are mounted separately. Matching their indexing shapes, slice models and notions of equivalence remains open. |
| [First transports #31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) | BR-1 checked (1/5) | Claimed [#1083](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1083), [#1250](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1250), [#1251](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1251) · In review [#1130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1130), [#1133](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1133), [#1136](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1136) (+14) · Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) (+12) | Zero row and coherent nerve preserve and reflect existence of terminal elements over a base ([#1011](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1011), [#1014](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1014)). Adjoints to the diagonal compute limits and colimits of diagram families ([#1046](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1046), [#1051](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1051)). Right adjoints preserve each specified limit cone and left adjoints preserve each specified colimit cocone without global completeness ([#1054](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1054), [#1057](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1057)). Equivalences also reflect and create them up to compatible cone isomorphism ([#1066](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1066), [#1074](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1074)). The given projections exhibit small products in the homotopy 2-category of any infinity-cosmos, and a terminal object is 2-terminal ([#1144](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1144), [#1149](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1149)). Joint simplicial action on specified internal exponentials is mounted ([#1159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1159), [#1165](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1165)), using the product and transpose comparisons ([#1150](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1150), [#1155](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1155)). Enriched transposition naturality ([#1166](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1166)), chosen Cartesian-closed structure on quasicategories ([#1183](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1183), [#1224](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1224)), and the simultaneous native hom-category transposition laws ([#1229](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1229), [#1232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1232), [#1237](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1237)) are present at the Lean pin mounted by [#1244](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1244). The separate Track 00 recording and releases are not inferred from that cumulative pin. Internal diagram restriction ([#1243](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1243)) and the Rzk transports ([#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706), [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707)) remain separate. |
| [Full Rzk verification #530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) | 0/6 acceptance criteria checked · 56/71 child boxes checked | Claimed [#1083](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1083), [#1100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100), [#1250](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1250) · In review [#1130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1130), [#1133](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1133), [#1136](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1136) (+6) · Blocked [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696), [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703) (+14) | BR-1 replays 37 constant-finality declarations at valuation [0] and height three ([#697](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/697), [#906](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/906)), with FunExt explicit and source capture, elaboration and decoding trusted. For nested Reedy classifiers ([#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690)), the generic small display is fibrant exactly when the prescribed generator extensions exist ([#1068](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1068)); the coherent-lift and size results separate unconditional size bounds from conditional names ([#1070](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1070)). A finite stack of ordinal universes uses actual sections but requires an extension property at each level and a compatible shape and restriction layer ([#1073](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1073)). The reviewed comparison isolates the ordinary Kan extension step ([#1083](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1083)), without supplying it. Relative lifting ([#1130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1130)) is a separate input to [#690](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/690). Guarded application equality ([#1133](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1133)) and named dependencies ([#1136](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1136)) are separate steps under [#705](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/705). Source-linked Yoneda evaluation ([#1131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1131)) follows [#1092](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1092). Display extension, full verification, concrete soundness ([#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)) and both-corpus replay ([#714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714)) remain open. |
| [HTT library reuse #580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/580) | 4/6 migration steps checked | Ready [#1076](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1076), [#1097](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1097), [#1161](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1161) · Blocked [#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725), [#1087](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1087), [#1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111) | Strong finality for the Book point projection and right mapping spaces (HTT 1.2.12.3–4, [#980](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/980), [#1000](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1000)) is mounted; H-enriched finality remains open. The actual geometric realization projection is a homeomorphism on pairs of standard simplices ([#1056](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1056)) and is bijective on locally compact probes for arbitrary products ([#1064](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1064)); global inverse continuity for arbitrary products is not claimed. Geometric product stability and the H-enriched action are mounted ([#1072](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1072)). Singular evaluation is surjective on positive homotopy groups at every realized basepoint ([#1146](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1146), [#1147](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1147)); the kernel is trivial for represented cubes with the entire boundary accounted for ([#1152](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1152), [#1157](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1157)). Homotopy extension across realized monomorphisms is mounted ([#1162](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1162), [#1169](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1169)). The actual singular terminal and path-endpoint lifting tests characterize strong deformation retraction for realized monomorphisms ([#1170](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1170), [#1173](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1173)). The labeled resolution, its natural counit and its vertex lift are mounted, with preservation of colimits and monomorphisms ([#1174](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1174), [#1177](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1177)). The resolved representables contract ([#1178](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1178), [#1180](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1180)), and the realized counit cylinder deforms onto its top with that top fixed ([#1182](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1182), [#1186](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1186)). Its bottom naturality square is a pullback and the relative latching comparison is mono over each simplicial mono ([#1187](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1187), [#1189](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1189)). The realized relative latching lift is mounted ([#1190](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1190), [#1192](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1192)). The labeled counit lifts based cubes with their full boundary fixed, up to based homotopy ([#1193](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1193), [#1196](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1196)). Continuous label weights and the positive-label open cover are mounted ([#1197](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1197), [#1200](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1200)). The actual simplex record on finite positive intersections ([#1201](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1201), [#1204](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1204)) and interpolation to that recorded simplex with zero-labeled points fixed ([#1205](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1205), [#1208](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1208)) are mounted. The one-dimensional grid realizes to the interval with exact endpoints ([#1209](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1209), [#1212](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1212)); the finite product grids have the exact full cubical boundary ([#1213](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1213), [#1216](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1216)) and natural labels positive on whole characteristic simplices and zero on the boundary ([#1217](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1217), [#1221](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1221)). Relative simplicial representatives for arbitrary finite based cubes and the ordinary singular-evaluation counit weak homotopy equivalence are mounted ([#1222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1222), [#1226](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1226)). The Lane D source specification has its own handoff ([#1161](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1161)). The ordinary realization unit and singular weak-equivalence detection on ordinary and CGWH maps are mounted ([#1227](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1227), [#1234](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1234)). Actual realization is compactly generated and weakly Hausdorff ([#1235](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1235), [#1241](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1241)); its CGWH realization–singular adjunction has weak-equivalence unit and counit and preserves finite products ([#1242](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1242), [#1248](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1248)). Comparison of the actual geometric localizations is separate ([#1249](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1249)); this does not establish the coherent-nerve or cross-model comparisons. For the strict slice comparison, the straightening factorization, identity triangle and ordinary pushout Hom bijection are mounted ([#1042](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1042), [#1053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1053), [#1062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1062)); the lifted point isomorphism ([#1071](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1071)) is mounted. Realized inner-horn Hom maps are ordinary anodyne ([#1140](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1140), [#1145](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1145)). The Book comparison extends enriched lifting to all inner-anodyne maps ([#1148](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1148)), with bijective objects via vertices. The exact enriched attaching square ([#1167](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1167), [#1171](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1171)) and ordinary anodyne word boundaries ([#1172](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1172), [#1175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1175)) are mounted. Elementary reduction replaces one specified restricted slot and preserves the order of surviving slots ([#1176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1176), [#1179](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1179)); old postcomposition commutes with reduction ([#1181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1181), [#1184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1184)) and two restricted-slot reductions commute on their common preimage ([#1185](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1185), [#1188](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1188)). Degreewise normal forms ([#1191](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1191), [#1194](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1194)), the actual simplicial word quotient ([#1195](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1195), [#1198](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1198)), and its exhaustive length filtration with the old Hom as stage zero ([#1199](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1199), [#1202](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1202)) are mounted. The successor pushout with its exact boundary preimage ([#1203](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1203), [#1206](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1206)) and the sequential colimit comparison and ordinary anodyneness of the old Hom inclusion for an ordinary anodyne attaching inclusion ([#1207](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1207), [#1210](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1210)) are mounted. Actual word concatenation and both surviving slot projections are mounted ([#1211](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1211), [#1214](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1214)). Concatenation commutes with each actual restricted-slot reduction on the left and on the right ([#1215](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1215), [#1218](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1218), [#1220](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1220), [#1223](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1223)). Actual quotient composition ([#1225](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1225), [#1230](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1230)), associativity ([#1233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1233), [#1238](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1238)), and both unit laws with the literal old identity classes ([#1240](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1240), [#1244](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1244)) are mounted. Bundling the actual enriched category ([#1247](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1247)) and its strict enriched pushout universal property remain separate. These prerequisites do not supply the raw geometric comparison ([#1111](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1111)) or strict diagram-fiber invariance ([#725](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/725)). |
| [Standalone Rzk compiler in Lean 4 #1090](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) | 0/5 acceptance criteria checked · 0/8 child boxes checked | Claimed [#1100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100) · Blocked [#1091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1091), [#1092](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1092), [#1093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1093) (+4) | Specify schema and object binders ([#1100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1100)), universes ([#1101](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1101)) and grammar ([#1102](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1102)) before parsing ([#1091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1091)), elaboration ([#1092](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1092)), the CLI ([#1093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1093)) and imports ([#1094](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1094)). Sample minimal source edits ([#1103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1103)) in parallel with parsing. Judge correctness against the new rules. Legacy behavior is outside scope. |

### Informal mathematical research

Astra notes on open Lane C work units are proof advice. They confer no review verdict or formal credit.

- [#696](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/696#issuecomment-7629775717) · Informal proof · The free-standing restriction over a horizontal face is a small Reedy display
- [#700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/700#issuecomment-7629829270) · Partial result · Finite prefixes preserve validity. higher universe codes need a coherent choice
- [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703#issuecomment-7630452425) · Conditional proof · A Reedy left fibration supplies coherent covariance and transport witnesses
- [#704](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/704#issuecomment-7630255475) · Partial result · Indexed vectors and nonrecursive path signatures in Reedy displays
- [#706](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/706#issuecomment-7630085100) · Conditional proof · A pointed comparison identifies Yoneda evaluation in every simplicial degree
- [#707](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707#issuecomment-7630089798) · Conditional proof · Vertexwise finality supplies a coherent source witness and the correct functor hom
- [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709#issuecomment-7629960837) · Conditional proof · Why the simplicial model alone cannot supply a nondegenerate externally tiny interval
- [#710](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/710#issuecomment-7630457021) · Partial result · Comparing the mixed and simplicial models on the shared shape fragment
- [#711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/711#issuecomment-7630039167) · Conditional proof · Realizing the assumptions reported at one root suffices for its checked dependency history
- [#715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/715#issuecomment-7630653028) · Conditional proof · comparing only maps to and from a proposed zero object suffices for the CSS export

## Rzk verification evidence

The roadmap percentage counts **Complete** deliverables among selected milestones. Each row below needs its own evidence. **Unknown** means evidence is missing or stale, **outside fragment** means a rule is unsupported, and **conditional** identifies a result that depends on stated assumptions.

**Directed univalence.** The example is [`S-is-rezk-II`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L2596) in the organizational `rzk-shott` fork at `76c5b0c`. It uses [`FunExt`, `WeakFunExt` and `ExtExt`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/05-diruniv.rzk.md#L8-L10). The corpus also postulates [`rar`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/triangulated/01-tiny.rzk.md#L43). The [pinned source dependency scan](https://github.com/higher-category-formalization/rzk-lean-core/blob/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies/README.md) traces a possible path from this declaration to `rar`; it does not establish elaborated or conversion dependencies. The [reviewed source audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/826#issuecomment-7641099903) distinguishes directed univalence, Rezk completeness and reflection; it is not a source-linked Lean replay. The full dependency and assumption audit remains open in [#709](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709).

| Stage | Evidence for this declaration |
| --- | --- |
| Upstream typecheck | **Passed**. [Rzk v0.11.4](https://github.com/higher-category-formalization/rzk-shott/actions/runs/48761740828/job/149903147210) checked all 33 modules without `--allow-holes` at [this pin](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/542#issuecomment-7622617696). The [recorded optimized postfix comparison](https://github.com/higher-category-formalization/rzk-formalizations/blob/586ac54659fff554e5d0f73a46b534e1547ca690/scripts/compare-rzk-checkers.md#default-check-results) also passed all 33 modules at this same sHoTT pin. At the [revised formalizations pin](https://github.com/higher-category-formalization/rzk-formalizations/blob/3ce70761cf42cafd19c9fc621f239170bdc7eea5/scripts/compare-rzk-checkers.md#explicit-retraction-law), v0.11.4 passed all 243 modules; the optimized postfix run checked only through the revised declaration in module 115. Full optimized acceptance of that separate corpus remains unverified. The [v0.11.4 typecheck](https://github.com/higher-category-formalization/rzk-formalizations/actions/runs/49069949795/job/150940939261) passed for the separate mounted formalizations revision `f09b66e0d50d26ce458480f6d4edd0762a268089`. The [independent review](https://github.com/higher-category-formalization/rzk-formalizations/pull/116#issuecomment-7647460511) checked 272 project modules plus a scratch module on the reviewed PR head. The mounted job is upstream typechecking, not a declaration-specific RSTT result or Lean replay. |
| Optional RSTT diagnostic | **Unknown**. No linked declaration result for [`--rstt-safe=error`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/532#issuecomment-7626460266). |
| Source-linked stratified Lean replay | **Unknown**. The [universe test for `S`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530#issuecomment-7629312479) covers level constraints. Full declaration replay needs [separate evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714). |
| Named model and hypotheses | **Unknown**. The [modal rule comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/667) and [interpretation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/709) still need witnesses for the modalities, tiny interval and reachable assumptions. |
| End to end | **Unknown**. Link the [source-to-model theorem](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/712) to [the checked corpus instance](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/714) at the same judgment. |


## Book and source roadmaps

Each bar shows the tracked proposal stages in source order. `█` Complete · `▒` Partial · `░` Open. Partial stages have formalized components or prerequisites. These stages measure proposal milestones independently of the HTT item ledger and the organization roadmap.

| Source | Stage progress |
| --- | --- |
| Cisinski — Higher Categories and Homotopical Algebra | `▒▒░▒` 0 / 4 complete · 3 partial |
| Riehl–Verity — Elements of ∞-Category Theory | `▒▒░▒` 0 / 4 complete · 3 partial |
| Lurie — Higher Algebra | `▒░░░` 0 / 4 complete · 1 partial |
| Clausen–Scholze — Condensed Mathematics | `░░░` 0 / 3 complete · 0 partial |
| Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories | `▒▒░░` 0 / 4 complete · 2 partial |

### Cisinski — Higher Categories and Homotopical Algebra

[Hub roadmap #9](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CIS-1 | Ch. 3 · Joyal model structure, equivalences, joins and slices | Partial | [Track 01](../blueprint/01-infty-categories-basics.md) |
| CIS-2 | Ch. 4–5 · Finality, limits, fibrations and Yoneda | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| CIS-3 | Ch. 6 · Pointwise Kan extensions and limits | Open | — |
| CIS-4 | Ch. 7 · Localization and calculus of fractions | Partial | [Track 01](../blueprint/01-infty-categories-basics.md) |

### Riehl–Verity — Elements of ∞-Category Theory

[Hub roadmap #8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| RV-1 | ∞-Cosmoi and homotopy 2-categories | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |
| RV-2 | Adjunctions, limits and comma constructions | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |
| RV-3 | Cartesian fibrations and model-independent Yoneda | Open | — |
| RV-4 | Cosmological functors and the CSS–quasicategory comparison | Partial | [Track 00](../blueprint/00-foundations-and-models.md) |

### Lurie — Higher Algebra

[Hub roadmap #6](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/6)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| HA-1 | Pointed and stable ∞-categories | Partial | [Track 04](../blueprint/04-higher-algebra.md) |
| HA-2 | ∞-Operads and symmetric monoidal ∞-categories | Open | — |
| HA-3 | Algebras, modules and monadicity | Open | — |
| HA-4 | Presentable tensor products and Eₖ-algebras | Open | — |

### Clausen–Scholze — Condensed Mathematics

[Hub roadmap #7](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/7)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| CM-1 | Condensed sets, anima and abelian groups | Open | — |
| CM-2 | Solid modules | Open | — |
| CM-3 | Analytic rings and gaseous modules | Open | — |

### Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories

[Hub roadmap #10](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/10)

| Stage | Target | Status | Blueprint evidence |
| --- | --- | --- | --- |
| MW-1 | Internal fibrations and straightening | Partial | [Track 02](../blueprint/02-fibrations-and-straightening.md) |
| MW-2 | Internal Yoneda, adjunctions and Kan extensions | Partial | [Track 03](../blueprint/03-presentability-and-htt.md) |
| MW-3 | Internal presentability and localizations | Open | — |
| MW-4 | Interpretation in an ambient ∞-topos | Open | — |

## Blueprint milestones by project

These rows cover the current roadmap across synthetic Rzk, analytic Lean, Higher Algebra, K-theory, and the verifier and semantics tracks.

### sHoTT foundations (Rzk)

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Segal and Rezk foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Covariant closures and directed univalence | Complete | [00](../blueprint/00-foundations-and-models.md) |

### Higher Topos Theory in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointwise limits and Kan extensions | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Synthetic Yoneda lemma | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Quillen B for fibration base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Descent, flattening and marked localization constructions | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and the Giraud characterization | Partial | [03](../blueprint/03-presentability-and-htt.md) |

### Quasicategories and fibrations in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Quasicategory foundations | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Strong finality and contractible spaces of final vertices | Complete | [01](../blueprint/01-infty-categories-basics.md) |
| Left and right fibrations under composition and base change | Complete | [02](../blueprint/02-fibrations-and-straightening.md) |
| Straightening and unstraightening | Open | [02](../blueprint/02-fibrations-and-straightening.md) |

### Filtered colimits and presentability in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Strict κ-filtered colimits of κ-filtered quasicategories | Complete | [03](../blueprint/03-presentability-and-htt.md) |
| Accessibility, presentability and the adjoint functor theorem | Partial | [03](../blueprint/03-presentability-and-htt.md) |
| Presheaf universal property and Giraud characterization in Lean | Open | [03](../blueprint/03-presentability-and-htt.md) |

### Higher Algebra in Rzk

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Zero morphisms in pointed Segal types | Complete | [04](../blueprint/04-higher-algebra.md) |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Higher Algebra in Lean

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Pointed and stable ∞-categories (HA-1) | Partial | [04](../blueprint/04-higher-algebra.md) |
| ∞-Operads, monadicity and presentable stable algebra (HA-2–4) | Open | [04](../blueprint/04-higher-algebra.md) |

### Algebraic K-theory

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Exact and Waldhausen ∞-categories and connective K-theory | Specified | [04](../blueprint/04-higher-algebra.md) |
| Additivity and BGT corepresentability | Specified | [04](../blueprint/04-higher-algebra.md) |

### Rzk–Lean model comparison

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Coherent nerve and realization adjunction | Complete | [00](../blueprint/00-foundations-and-models.md) |
| Joyal–Tierney comparison of CSS and quasicategories | Complete | [00](../blueprint/00-foundations-and-models.md) |
| End-to-end transport of covariant Yoneda evaluation | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

### Rzk Core and Path 2 semantics

| Milestone | Status | Blueprint |
| --- | --- | --- |
| Cube substitution and sound tope certificate checking | Complete | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Verifier for full universe-stratified Rzk | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |
| Direct CCTT restriction semantics and concrete bisimplicial soundness | Partial | [05](../blueprint/05-rzk-core-and-cctt-semantics.md) |

Regenerate offline with `python scripts/sync_progress.py`. Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.
