"""Collect public Hub work units and render a separate, dated operational view."""

import json
import re
import subprocess
from datetime import datetime, timedelta, timezone

HUB = "higher-category-formalization/synthetic-and-analytic-higher-categories"
URL = f"https://github.com/{HUB}/issues"
LANES = {"rzk": "A · Rzk", "lean": "B · Lean", "core": "C · Core",
         "blueprint": "D · Blueprint", "integrator": "E · Integration"}
STATES = ("ready", "claimed", "in-review", "blocked")
TRACKERS = {29: "Higher Algebra", 30: "Synthetic HTT", 31: "First transports",
            530: "Full Rzk verification", 580: "HTT library reuse",
            1090: "Standalone Rzk compiler in Lean 4"}

# Reviewed decisions and proof targets. Dot checks these against the latest handoffs.
# A release can restore status:ready while the parent project stays paused.
PAUSES = {29: 7624932011}
FOCUS = {
    29: "Track 04 remains paused. The reviewed Rzk pullback recovery (#549) and Lean ordered twisted-arrow fiber comparison (#634) are mounted via #906. Integration of these units does not resume the track or establish general stability. W5 covers K-theory specifications.",
    30: "R1 has the fixed-shape diagonal criterion and final-object case (#734). A point and a final binary diagonal imply weak contractibility (#1099). The nullary case (#1098) and diagonal restriction at the iterated apex (#1078) are mounted. Binary products under separate preservation (#1088), cardinal-bounded filteredness and finite-limit commutation remain open. R3 has the canonical apex glue comparison for spans (#733), not general Giraud descent. The synthetic type-equivalence result (#925) and the shared simplicial postcomposition result (#923) are mounted separately. Matching their indexing shapes, slice models and notions of equivalence remains open.",
    31: "Zero row and coherent nerve preserve and reflect existence of terminal elements over a base (#1011, #1014). Adjoints to the diagonal compute limits and colimits of diagram families (#1046, #1051). Right adjoints preserve each specified limit cone and left adjoints preserve each specified colimit cocone without global completeness (#1054, #1057). Equivalences also reflect and create them up to compatible cone isomorphism (#1066, #1074). The given projections exhibit small products in the homotopy 2-category of any infinity-cosmos, and a terminal object is 2-terminal (#1144, #1149). Joint simplicial action on specified internal exponentials is mounted (#1159, #1165), using the product and transpose comparisons (#1150, #1155). Enriched transposition naturality (#1166), chosen Cartesian-closed structure on quasicategories (#1183, #1224), and the simultaneous native hom-category transposition laws (#1229, #1232, #1237) are present at the Lean pin mounted by #1244. The separate Track 00 recording and releases are not inferred from that cumulative pin. Internal diagram restriction (#1243) and internal cone restriction/cancellation (#1246) are present through the cumulative Lean mount (#1259), with their separate Track 00 releases not inferred. Child-only adjoint and fully faithful limit comparisons are not credited. BR-2 has finite ordinal classifiers at stated size gaps (#1262); the concrete type former and interpretation inputs and Rzk transports (#706, #707) remain open.",
    530: "BR-1 replays 37 constant-finality declarations at valuation [0] and height three (#697, #906), with FunExt explicit and source capture, elaboration and decoding trusted. For nested Reedy classifiers (#690), the generic small display is fibrant exactly when the prescribed generator extensions exist (#1068); the coherent-lift and size results separate unconditional size bounds from conditional names (#1070). A finite stack of ordinal universes uses actual sections but requires an extension property at each level and a compatible shape and restriction layer (#1073). The reviewed comparison isolates the ordinary Kan extension step (#1083), without supplying it. The direct boundary–horn generator extension for small Reedy displays and finite ordinal classifiers at the stated cardinal gaps are mounted (#1245, #1250, #1262); the height-two replay checks coherent lifts and lower codes. This does not establish closure under dependent products (#696) or comparison of compatible interpretations (#700). Guarded application equality (#1133), named dependencies (#1136), local guarded application congruence (#1164, #1271) and its ordered-prefix replay (#1270, #1278) are mounted; the replay does not establish independent source elaboration. Literal-prefix validity comparison holds at fixed arity and valuation (#1274, #1282). The mounted lower-section result compares direct and lifted sections under dependent substitution for the selected ordinal hierarchy (#1280, #1288). Checked declaration and intermediate replay levels, rule-local guards and ordered proof-tree inventories for the selected ordinary checked import closure are mounted (#1284, #1290, #1293, #1298, #1305). The auxiliary named-argument telescope checks (#1303) and ordinal realization of audited closure levels (#1308) have reviewed child implementations but no Hub mount at this snapshot. Whole-source elaboration, compatible model choices and closure under dependent type formers remain separate. Source-linked Yoneda evaluation (#1131) follows #1092. Full verification, concrete soundness (#703) and both-corpus replay (#714) remain open.",
    1090: "Specify schema and object binders (#1100), universes (#1101) and grammar (#1102) before parsing (#1091), elaboration (#1092), the CLI (#1093) and imports (#1094). Sample minimal source edits (#1103) in parallel with parsing. Judge correctness against the new rules. Legacy behavior is outside scope.",
    580: "Strong finality for the Book point projection and right mapping spaces (HTT 1.2.12.3–4, #980, #1000) is mounted; H-enriched finality remains open. The actual geometric realization projection is a homeomorphism on pairs of standard simplices (#1056) and is bijective on locally compact probes for arbitrary products (#1064); global inverse continuity for arbitrary products is not claimed. Geometric product stability and the H-enriched action are mounted (#1072). Singular evaluation is surjective on positive homotopy groups at every realized basepoint (#1146, #1147); the kernel is trivial for represented cubes with the entire boundary accounted for (#1152, #1157). Homotopy extension across realized monomorphisms is mounted (#1162, #1169). The actual singular terminal and path-endpoint lifting tests characterize strong deformation retraction for realized monomorphisms (#1170, #1173). The labeled resolution, its natural counit and its vertex lift are mounted, with preservation of colimits and monomorphisms (#1174, #1177). The resolved representables contract (#1178, #1180), and the realized counit cylinder deforms onto its top with that top fixed (#1182, #1186). Its bottom naturality square is a pullback and the relative latching comparison is mono over each simplicial mono (#1187, #1189). The realized relative latching lift is mounted (#1190, #1192). The labeled counit lifts based cubes with their full boundary fixed, up to based homotopy (#1193, #1196). Continuous label weights and the positive-label open cover are mounted (#1197, #1200). The actual simplex record on finite positive intersections (#1201, #1204) and interpolation to that recorded simplex with zero-labeled points fixed (#1205, #1208) are mounted. The one-dimensional grid realizes to the interval with exact endpoints (#1209, #1212); the finite product grids have the exact full cubical boundary (#1213, #1216) and natural labels positive on whole characteristic simplices and zero on the boundary (#1217, #1221). Relative simplicial representatives for arbitrary finite based cubes and the ordinary singular-evaluation counit weak homotopy equivalence are mounted (#1222, #1226). The Lane D source specification has its own handoff (#1161). The ordinary realization unit and singular weak-equivalence detection on ordinary and CGWH maps are mounted (#1227, #1234). Actual realization is compactly generated and weakly Hausdorff (#1235, #1241); its CGWH realization–singular adjunction has weak-equivalence unit and counit and preserves finite products (#1242, #1248). The actual simplicial and CGWH geometric localizations are monoidally equivalent (#1249, #1254). Their H-enrichments are compared by strictly inverse natural functors; realization and singularization preserve and reflect the stated enriched equivalence tests (#1255, #1265). Every ordinary Kan anodyne map realizes to a strong deformation retract inclusion and a geometric weak equivalence (#1261, #1266). Invertibility in the ordinary Kan homotopy category implies the raw geometric predicate, including for the Q projection and Kan-target counit (#1268, #1275). The actual strict Book right mapping space of a coherent nerve is naturally the Q-singular complex of its original enriched Hom, with the given marks, and the actual composite on a Kan Hom is a geometric weak equivalence (#1277, #1286). Geometric right cancellation for the actual mapped pair is mounted (#1287, #1302). For a Kan enriched Hom it gives equivalence of the geometric counit and strict right mapping comparison tests, not either test unconditionally. The actual topological nerve adjunction and its counit on original Hom pairs are now mounted (#1296, #1314). The counit is the composite with compactly generated evaluation, and its geometric weak equivalence is equivalent to the actual strict right mapping comparison for the same pair. This does not prove that comparison or the full unit and counit equivalences; the shared restriction-test and Rzk comparisons remain open. The independent fixed historical join replay (#1097, #1265) changes neither the production lock nor formal coverage. For the strict slice comparison, the straightening factorization, identity triangle and ordinary pushout Hom bijection are mounted (#1042, #1053, #1062); the lifted point isomorphism (#1071) is mounted. Realized inner-horn Hom maps are ordinary anodyne (#1140, #1145). The Book comparison extends enriched lifting to all inner-anodyne maps (#1148), with bijective objects via vertices. The exact enriched attaching square (#1167, #1171) and ordinary anodyne word boundaries (#1172, #1175) are mounted. Elementary reduction replaces one specified restricted slot and preserves the order of surviving slots (#1176, #1179); old postcomposition commutes with reduction (#1181, #1184) and two restricted-slot reductions commute on their common preimage (#1185, #1188). Degreewise normal forms (#1191, #1194), the actual simplicial word quotient (#1195, #1198), and its exhaustive length filtration with the old Hom as stage zero (#1199, #1202) are mounted. The successor pushout with its exact boundary preimage (#1203, #1206) and the sequential colimit comparison and ordinary anodyneness of the old Hom inclusion for an ordinary anodyne attaching inclusion (#1207, #1210) are mounted. Actual word concatenation and both surviving slot projections are mounted (#1211, #1214). Concatenation commutes with each actual restricted-slot reduction on the left and on the right (#1215, #1218, #1220, #1223). Actual quotient composition (#1225, #1230), associativity (#1233, #1238), and both unit laws with the literal old identity classes (#1240, #1244) are mounted. The bundled enriched category and its literal old inclusion (#1247, #1252), and the marked generator square (#1256, #1259), are mounted. Evaluation in arbitrary cocones (#1263, #1269) respects each original elementary reduction and old postcomposition (#1272, #1279). Evaluation descends to the actual quotient (#1283, #1294) and preserves its actual enriched composition (#1299, #1307). The strict enriched pushout universal property is separate (#1309). These prerequisites do not supply the raw geometric comparison (#1111) or strict diagram-fiber invariance (#725).",
}


def pages(path, get):
    """A failed page must abort collection before anything is published."""
    separator = "&" if "?" in path else "?"
    number = 1
    while True:
        items = get(f"{path}{separator}per_page=100&page={number}")
        if not isinstance(items, list):
            raise ValueError(f"Expected a GitHub list for {path}")
        yield from items
        if len(items) < 100:
            return
        number += 1


def github(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{HUB}/{path}"]))


def labels(item):
    return {label["name"] for label in item["labels"]}


def member(project, item, children):
    # Use explicit children and work-package names across track:03-htt and
    # track:03-presentability. A single unit can serve more than one tracker.
    if item["number"] in children:
        return True
    title = item["title"]
    if project == 29 and ("track:04-ha" in labels(item) or "HA-W" in title):
        return True
    if project == 30 and "HTT-R" in title:
        return True
    if project == 31 and ("BR-" in title or item["number"] == 5):
        return True
    # Reviewed Book consumers predating the standard parent line.
    if project == 580 and (item["number"] in {13, 1071, 1072, 1076} or "HTT integration" in title):
        return True
    # Read declared parents only. Later mentions of readers or examples do not
    # assign a task to every tracker they name.
    prefix = re.search(r"^Part of (#\d+(?: (?:·|and|under) #\d+)*)", item["body"] or "", re.M)
    return bool(prefix and str(project) in re.findall(r"#(\d+)", prefix[1]))


def stage_summary(number, body):
    """Count only named top-level checkboxes. Nested checklists can be much larger."""
    pattern = {29: r"HA-W\d+", 30: r"HTT-R\d+", 31: r"BR-\d+"}
    if number in pattern:
        matches = re.findall(r"^- \[([xX ])\] \*\*(" + pattern[number] + r")\*\*", body, re.M)
        done = [name for mark, name in matches if mark != " "]
        if matches:
            return (", ".join(done) if done else "No stage") + f" checked ({len(done)}/{len(matches)})"
    if number in (530, 1090):
        marks = re.findall(r"^- \[([xX ])\] \*\*", body.partition("## Linked work")[0], re.M)
        noun = "acceptance criteria"
    elif number == 580:
        marks = re.findall(r"^\d+\. \[([xX ])\] ", body, re.M)
        noun = "migration steps"
    else:
        marks = []
    if not marks:
        raise ValueError(f"Review the changed checklist format on #{number}")
    return f"{len(marks) - marks.count(' ')}/{len(marks)} {noun} checked"


def collect(get=github, now=None):
    end = (now or datetime.now(timezone.utc)).replace(microsecond=0)
    week = end - timedelta(days=7)
    since = week.strftime("%Y-%m-%dT%H:%M:%SZ")
    closed = pages(f"issues?state=closed&labels=kind%3Awork-unit&since={since}&sort=created&direction=asc", get)
    opened = pages("issues?state=open&sort=created&direction=asc", get)
    # The later open scan wins for a reopened issue. Never count pull requests.
    issues = {i["number"]: i for batch in (closed, opened) for i in batch if "pull_request" not in i}
    parents = {}
    children = {}
    for n in TRACKERS:
        if n not in issues:
            raise ValueError(f"Missing tracker #{n} in Hub data")
        parent = issues[n]
        if parent["state"] != "open" or "kind:policy" not in labels(parent):
            raise ValueError(f"Review the tracker configuration for #{n}")
        body = parent["body"]
        parents[str(n)] = {"progress": stage_summary(n, body), **{s: [] for s in STATES}}
        checklist = re.findall(r"^[ \t]*- \[([ xX])\] #(\d+)\b", body, re.M)
        children[n] = {int(i) for _, i in checklist}
        checked = {int(i) for mark, i in checklist if mark != " "}
        if n in (530, 1090) and children[n]:
            parents[str(n)]["progress"] += f" · {len(checked)}/{len(children[n])} child boxes checked"
        stale = [i for i in sorted(children[n]) if i in issues and
                 ((i in checked and issues[i]["state"] == "open") or
                  (i not in checked and issues[i]["state"] == "closed" and
                   issues[i]["state_reason"] == "completed" and "status:done" in labels(issues[i])))]
        parents[str(n)]["discrepancies"] = stale

    lanes = {key: dict.fromkeys((*STATES, "day", "week"), 0) for key in LANES}
    notes = []
    unmatched = []
    paused_ready = []
    for num, item in sorted(issues.items()):
        tags = labels(item)
        if "kind:work-unit" not in tags:
            continue
        owners = [key for key in LANES if f"lane:{key}" in tags]
        if len(owners) != 1:
            raise ValueError(f"Expected one owning lane for #{num}")
        lane = owners[0]
        if item["state"] == "closed":
            if item["state_reason"] != "completed" or "status:done" not in tags:
                continue
            when = datetime.fromisoformat(item["closed_at"].replace("Z", "+00:00"))
            if week < when <= end:
                lanes[lane]["week"] += 1
                lanes[lane]["day"] += int(when > end - timedelta(days=1))
            continue
        status = [s for s in STATES if f"status:{s}" in tags]
        if len(status) != 1:
            raise ValueError(f"Review workflow state for #{num}")
        state = status[0]
        lanes[lane][state] += 1
        matched = []
        for n, group in parents.items():
            if member(int(n), item, children[int(n)]):
                group[state].append(num)
                matched.append(int(n))
        if not matched:
            unmatched.append(num)
        if state == "ready" and any(n in PAUSES for n in matched):
            paused_ready.append(num)

        if lane == "core" and item["comments"]:
            for comment in pages(f"issues/{num}/comments", get):
                if f"<!-- astra-lane-c-note:{num} -->" in (comment["body"] or ""):
                    # Render third-party headings as plain text, never as links or HTML.
                    heading = re.search(r"^### Astra · (.+)$", comment["body"], re.M)
                    title = heading[1].strip() if heading else "Informal advice"
                    title = title.replace(";", ".")
                    title = re.sub(r"[^\w ·,.!?()’'–+⁻¹≥≤∞=→↔∏ΣΠ-]", " ", title)
                    notes.append([num, int(comment["id"]), " ".join(title.split())[:180]])

    return {"as_of": end.isoformat(), "lanes": lanes, "projects": parents, "astra": notes,
            "unmatched": unmatched, "paused_ready": paused_ready}


def link(n):
    return f"[#{n}]({URL}/{n})"


def linked(text):
    return re.sub(r"#(\d+)", lambda match: link(match[1]), text)


def render(data):
    stamp = datetime.fromisoformat(data["as_of"]).astimezone(timezone(timedelta(hours=9)))
    lines = [
        "## Work queues", "",
        f"Hub snapshot **{stamp:%Y-%m-%d %H:%M JST}**. Each work unit counts once in its lane. "
        "The last two columns count completed issues with `status:done` in rolling windows. "
        "Lane E also integrates changes without opening a work unit. "
        "Ready labels include released work on paused projects.", "",
        "| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for key, name in LANES.items():
        row = data["lanes"][key]
        values = " | ".join(str(row[k]) for k in (*STATES, "day", "week"))
        lines.append(f"| [{name}]({URL}?q=is%3Aissue+is%3Aopen+label%3Alane%3A{key}+label%3Akind%3Awork-unit) | {values} |")
    for key, heading in (("unmatched", "Outside the tracked projects"),
                         ("paused_ready", "Ready label on a paused project — check before claiming")):
        if data.get(key):
            lines.extend(["", f"**{heading}** " + ", ".join(map(link, data[key]))])
    lines += ["", "### Long-term projects", "",
              "Parent checkboxes describe different goals. They do not affect the roadmap score. "
              "Linked work may serve multiple projects. Check current handoffs before claiming a unit. The [snapshot](issue-progress.json) includes all matched issue numbers.", "",
              "| Tracker | Parent checklist | Linked work units | Current focus |",
              "| --- | --- | --- | --- |"]
    for n, name in TRACKERS.items():
        group = data["projects"][str(n)]
        work = []
        if group["discrepancies"]:
            work.append("Check parent " + ", ".join(map(link, group["discrepancies"])))
        if n in PAUSES:
            work.append(f"[**Paused**]({URL}/{n}#issuecomment-{PAUSES[n]})")
        for s in ("claimed", "in-review", "ready", "blocked"):
            nums = group[s]
            if nums:
                label = "Released" if s == "ready" and n in PAUSES else s.replace("-", " ").capitalize()
                links = ", ".join(link(i) for i in nums[:3])
                if len(nums) > 3:
                    links += f" (+{len(nums)-3})"
                work.append(f"{label} {links}")
        if not any(group[s] for s in STATES[:3]) and n not in PAUSES:
            work.insert(0, "**No ready or active unit found**")
        lines.append(f"| [{name} #{n}]({URL}/{n}) | {group['progress']} | {' · '.join(work)} | {linked(FOCUS[n])} |")
    lines += ["", "### Informal mathematical research", "",
              "Astra notes on open Lane C work units are proof advice. They confer no review verdict or formal credit.", ""]
    for n, comment, title in data["astra"]:
        lines.append(f"- [#{n}]({URL}/{n}#issuecomment-{comment}) · {title}")
    if not data["astra"]:
        lines.append("No marked Astra notes found on those issues at the snapshot time.")
    return lines + [""]
