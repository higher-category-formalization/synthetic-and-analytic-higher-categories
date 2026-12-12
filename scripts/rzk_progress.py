"""Render the evidence behind a selected synthetic milestone without changing its score."""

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
    if pin and pin == CORPUS and CHECK and RECORD and PROFILE:
        check = (
            f"**Passed**. [Rzk v0.11.4]({CHECK}) checked all 33 modules without "
            f"`--allow-holes` at [this pin]({RECORD}). "
            f"The [recorded optimized postfix comparison]({ORG}/rzk-formalizations/blob/"
            "586ac54659fff554e5d0f73a46b534e1547ca690/scripts/compare-rzk-checkers.md#default-check-results) "
            "also passed all 33 modules at this same sHoTT pin. At the [revised formalizations pin]"
            f"({ORG}/rzk-formalizations/blob/3ce70761cf42cafd19c9fc621f239170bdc7eea5/"
            "scripts/compare-rzk-checkers.md#explicit-retraction-law), v0.11.4 passed all 243 modules; "
            "the optimized postfix run checked only through the revised declaration in module 115. "
            "Full optimized acceptance of that separate corpus remains unverified. "
            f"The [v0.11.4 typecheck]({ORG}/rzk-formalizations/actions/runs/48948205433/job/150548947309) "
            "passed for the separate mounted formalizations revision `95a55063b7bca00868388147c958ee4b9b11d6f7`. "
            f"The [independent review]({ORG}/rzk-formalizations/pull/116#issuecomment-7647460511) "
            "checked 272 project modules plus a scratch module on the reviewed PR head. "
            "The mounted job is upstream typechecking, not a declaration-specific RSTT result or Lean replay."
        )

    return [
        "## Rzk verification evidence",
        "",
        "The roadmap percentage counts **Complete** deliverables among selected milestones. "
        "Each row below needs its own evidence. **Unknown** means evidence is missing or stale, "
        "**outside fragment** means a rule is unsupported, and **conditional** identifies "
        "a result that depends on stated assumptions.",
        "",
        f"**Directed univalence.** The example is [`S-is-rezk-II`]({source}/05-diruniv.rzk.md#L2596) "
        f"in the organizational `rzk-shott` fork at `{CORPUS[:7]}`. "
        f"It uses [`FunExt`, `WeakFunExt` and `ExtExt`]({source}/05-diruniv.rzk.md#L8-L10). "
        f"The corpus also postulates [`rar`]({source}/01-tiny.rzk.md#L43). "
        f"The [pinned source dependency scan]({ORG}/rzk-lean-core/blob/15ff2f44910044e6a7ca574e09cc7041dbaee979/tools/corpus/dependencies/README.md) "
        "traces a possible path from this declaration to `rar`; it does not establish elaborated or conversion dependencies. "
        f"The [reviewed source audit]({ORG}/synthetic-and-analytic-higher-categories/pull/826#issuecomment-7641099903) distinguishes directed univalence, Rezk completeness and reflection; it is not a source-linked Lean replay. The full dependency and assumption audit remains open in [#709]({ISSUES}/709).",
        "",
        "| Stage | Evidence for this declaration |",
        "| --- | --- |",
        f"| Upstream typecheck | {check} |",
        f"| Optional RSTT diagnostic | **Unknown**. No linked declaration result for "
        f"[`--rstt-safe=error`]({PROFILE}). |",
        f"| Source-linked stratified Lean replay | **Unknown**. The [universe test for `S`]"
        f"({ISSUES}/530#issuecomment-7629312479) covers level constraints. "
        f"Full declaration replay needs [separate evidence]({ISSUES}/714). |",
        f"| Named model and hypotheses | **Unknown**. The [modal rule comparison]({ISSUES}/667) "
        f"and [interpretation]({ISSUES}/709) still need witnesses for the modalities, "
        "tiny interval and reachable assumptions. |",
        f"| End to end | **Unknown**. Link the [source-to-model theorem]({ISSUES}/712) "
        f"to [the checked corpus instance]({ISSUES}/714) at the same judgment. |",
        "",
    ]
