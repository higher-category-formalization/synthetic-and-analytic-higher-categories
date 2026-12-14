"""Report verification evidence separately from source applicability."""

ORG = "https://github.com/higher-category-formalization"
ISSUES = f"{ORG}/synthetic-and-analytic-higher-categories/issues"
SHOTT = f"{ORG}/rzk-shott"

# These record the audited run. Never substitute the current checkout into the evidence.
CORPUS = "76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae"
CHECK = f"{SHOTT}/actions/runs/48761740828/job/149903147210"
PROFILE = f"{ISSUES}/532#issuecomment-7626460266"
RECORD = f"{ISSUES}/542#issuecomment-7622617696"


def rzk_evidence(pins: dict[str, str]) -> list[str]:
    """Credit the recorded upstream check only for the exact fork revision it covered."""
    source = f"{SHOTT}/blob/{CORPUS}/src/triangulated"
    pin = pins.get("rzk-shott")
    check = "**Unknown**. No matching typecheck record for the current Hub pin."
    history = []
    if pin and pin == CORPUS and CHECK and RECORD and PROFILE:
        check = (
            f"**Passed**. [Rzk v0.11.4]({CHECK}) checked all 33 modules without "
            f"`--allow-holes` at [this pin]({RECORD})."
        )
        history = [
            f"The [recorded optimized postfix comparison]({ORG}/rzk-formalizations/blob/"
            "586ac54659fff554e5d0f73a46b534e1547ca690/scripts/compare-rzk-checkers.md#default-check-results) "
            "also passed all 33 modules at this same sHoTT pin. At the [revised formalizations pin]"
            f"({ORG}/rzk-formalizations/blob/3ce70761cf42cafd19c9fc621f239170bdc7eea5/"
            "scripts/compare-rzk-checkers.md#explicit-retraction-law), v0.11.4 passed all 243 modules. "
            "The optimized postfix run checked only through the revised declaration in module 115. "
            "Full optimized acceptance of that separate corpus remains unverified. "
            f"The [v0.11.4 typecheck]({ORG}/rzk-formalizations/actions/runs/49069949795/job/150940939261) "
            "passed for the historical formalizations revision `f09b66e0d50d26ce458480f6d4edd0762a268089`. "
            f"The [independent review]({ORG}/rzk-formalizations/pull/116#issuecomment-7647460511) "
            "checked 272 project modules plus a scratch module on the reviewed PR head. "
            "This job establishes upstream typechecking only.",
            "",
        ]

    return [
        "## Rzk verification evidence",
        "",
        f"**Conditional source claims** · [Kan extensions]({ISSUES}/1391), [Quillen A]({ISSUES}/1392) "
        f"and [Quillen B]({ISSUES}/1397). [All comparisons]({ISSUES}/1387).",
        "",
        f"**Rezk completeness of S** · [`S-is-rezk-II`]({source}/05-diruniv.rzk.md#L2596) "
        f"at `{CORPUS[:7]}`. **Unknown** means evidence is missing or stale.",
        "",
        "| Stage | Evidence |",
        "| --- | --- |",
        f"| Upstream typecheck | {check} |",
        f"| RSTT diagnostic | **Unknown** · [RSTT profile]({PROFILE}) |",
        f"| Lean replay | **Unknown** · [Full declaration]({ISSUES}/714) |",
        f"| Model and assumptions | **Unknown** · [Witnesses]({ISSUES}/709) |",
        f"| End to end | **Unknown** · [Source to model]({ISSUES}/712) |",
        "",
        "<details>",
        "<summary>Assumptions, historical checks and missing evidence</summary>",
        "",
        *history,
        f"**Directed univalence.** [`dua`]({source}/05-diruniv.rzk.md#L817-L822) and Rezk completeness "
        f"are different declarations. The example is [`S-is-rezk-II`]({source}/05-diruniv.rzk.md#L2596) "
        f"in the organizational `rzk-shott` fork at `{CORPUS[:7]}`. "
        f"It uses [`FunExt`, `WeakFunExt` and `ExtExt`]({source}/05-diruniv.rzk.md#L8-L10). "
        f"The corpus also postulates [`rar`]({source}/01-tiny.rzk.md#L43). "
        f"The [pinned source dependency scan]({ORG}/rzk-lean-core/blob/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies/README.md) "
        "traces a possible path from this declaration to `rar`. Elaboration and conversion dependencies remain unverified. "
        f"The [reviewed source audit]({ORG}/synthetic-and-analytic-higher-categories/pull/826#issuecomment-7641099903) distinguishes directed univalence, Rezk completeness and reflection; it is not a source-linked Lean replay. The full dependency and assumption audit remains open in [#709]({ISSUES}/709).",
        "",
        "- No declaration-specific result is linked for `--rstt-safe=error`.",
        f"- The [universe test for `S`]({ISSUES}/530#issuecomment-7629312479) covers level constraints only.",
        f"- The [modal rule comparison]({ISSUES}/667) needs witnesses for the modalities, tiny interval and reachable assumptions.",
        f"- End-to-end verification needs the [checked instance]({ISSUES}/714) and the model theorem at the same judgment.",
        "",
        "</details>",
        "",
    ]
