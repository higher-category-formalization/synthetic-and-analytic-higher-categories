"""Tests for the issue snapshot and offline dashboard. No network required."""

from collections import Counter
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import check_okf
import issue_progress as queue
import sync_progress as report

END = datetime(2026, 12, 11, 18, tzinfo=timezone.utc)


class BookCoverageTest(unittest.TestCase):
    def test_scope_decisions_count_distinct_unresolved_references(self):
        rows = [{"ref": ref, "status": status} for ref, status in
                [("1.1", "planned"), ("1.2", "blocked"), ("1.3", "proved"),
                 ("A.1", "planned"), ("A.2", "refuted"), ("A.3", "reused")]]
        decisions = [{"ref": ref, "edition": "April 2017", "decision": kind}
                     for ref, kind in [("1.1", "excluded"), ("1.1", "excluded"),
                                       ("1.1", "external"), ("A.1", "deferred"),
                                       ("1.3", "excluded"), ("A.2", "excluded"),
                                       ("A.3", "excluded"), ("9.9", "excluded")]]
        decisions.append({"ref": "1.2", "edition": "Other", "decision": "excluded"})
        scoped, kinds = report.scope_breakdown(rows, decisions)
        self.assertEqual(scoped, {"1": 1, "A": 1})
        self.assertEqual(kinds, {"excluded": 1, "external": 1, "deferred": 1})
        summary = report.scope_summary(6, 3, sum(scoped.values()), kinds, "scope.csv")
        self.assertIn("5 / 6 (83.3%)", summary)
        self.assertIn("1 without a scope decision", summary)
        chapter = report.chapter_row("1", Counter(["planned", "blocked", "proved"]), scoped["1"])
        self.assertIn("1/3 (33.3%) covered", chapter)
        self.assertIn("2 unresolved (1 with scope decisions, 1 without)", chapter)

    def test_refuted_is_separate_from_coverage(self):
        counts = Counter(["proved", "reused", "planned", "refuted"])
        self.assertEqual(report.chapter_row("A", counts),
                         "| Appendix A | **2/4 (50.0%) covered** · 1 proved · 1 reused"
                         "<br>3 / 4 (75.0%) assessed · 1 refuted · 1 unresolved |")
        del counts["refuted"]
        self.assertEqual(report.chapter_row("1", counts),
                         "| Chapter 1 | **2/3 (66.7%) covered** · 1 proved · 1 reused"
                         "<br>2 / 3 (66.7%) assessed · 0 refuted · 1 unresolved |")


def unit(n, lane="rzk", name="HTT-R3", tags=(), hours=None):
    state = "open" if hours is None else "closed"
    labels = ["kind:work-unit", "lane:" + lane, "status:ready" if state == "open" else "status:done"]
    return dict(number=n, state=state, title=name, comments=0, body="",
                closed_at=(END - timedelta(hours=hours or 0)).isoformat(), state_reason="completed",
                labels=[{"name": t} for t in labels + list(tags)])


def read(opened=(), closed=(), comments=()):
    trackers = {1587: "- [ ] **DTT I** #1589 — Strict\n- [x] **DTT II** #1590 — Checking",
                29: "- [x] **HA-W1**", 30: "- [ ] **HTT-R3**\n  - [ ] #69",
                31: "- [ ] **BR-1**", 530: "- [ ] **General**\n## Linked work\n- [ ] #69",
                580: "1. [ ] **Port**",
                1090: "- [ ] **Source input.**\n- [x] **CLI.**\n## Linked work\n- [ ] #1091"}
    parents = [dict(number=n, state="open", labels=[dict(name="kind:policy")], body=b)
               for n, b in trackers.items()]

    def fetch(path):
        if "/comments?" in path:
            return list(comments)
        return list(closed) if "state=closed" in path else parents + list(opened)
    return queue.collect(fetch, END)


class QueueTest(unittest.TestCase):
    def test_c1_milestones_are_separate_from_proof_credit(self):
        a = dict(unit(1662, "core", "[Lane C / DTT II.7 / M1] Shape"), body="Part of #1587 · #1590")
        b = dict(unit(1676, "lean", "[Lane B / DTT IV.6–7 / M4] Proper"), body="Part of #1587 · #1592")
        b["labels"][-1]["name"] = "status:blocked"
        data = read([a, b, unit(1561, "blueprint")])
        self.assertEqual(data["milestones"], {"M1": {"ready": [1662]}, "M4": {"blocked": [1676]}})
        self.assertEqual(data["projects"]["1587"]["progress"], "1/2 areas checked")
        page = "\n".join(queue.render(data))
        self.assertNotIn("M1 · Explicit kernel", page)
        self.assertNotIn(queue.link(1662), page)
        self.assertIn("references only", page)
        self.assertEqual(queue.stage_summary(1090, ""), "Historical record")

    def test_dtt_units_and_area_evidence(self):
        guard = dict(unit(1604, "core"), body="Part of #1587 · #1589 · #530")
        audit = dict(unit(1595, "blueprint"), body="Part of #1587 · #1589\nCompare #530")
        groups = read([guard, audit, unit(1561, "blueprint")])["projects"]
        self.assertEqual(groups["1587"]["progress"], "1/2 areas checked")
        self.assertEqual(groups["1587"]["ready"], [1561, 1595, 1604])
        self.assertEqual(groups["530"]["ready"], [1604])

    def test_tracker_rows_stay_short_and_details_keep_every_issue(self):
        snap = read([unit(n) for n in range(2000, 2020)])
        page = "\n".join(queue.render(snap))
        summary, details = page.split("### Long-term projects")[1].split("<details>", 1)
        rows = [row for row in summary.splitlines() if row.startswith("| [")]
        self.assertEqual(len(rows), len(queue.TRACKERS.keys() - queue.REFERENCE_ONLY))
        for row in rows:
            self.assertLessEqual(len(re.sub(r"\]\([^)]+\)", "]", row)), 140)
        self.assertIn("| 0/1 | 20 |", summary)
        self.assertNotIn("#1090", summary)
        self.assertNotIn("child boxes checked", details)
        for n in range(2000, 2020):
            self.assertNotIn(queue.link(n), summary)
            self.assertIn(queue.link(n), details)

    def test_lane_counts_retain_their_labels_and_windows(self):
        snap = read()
        snap["lanes"]["lean"] = dict(zip((*queue.STATES, "day", "week"), range(1, 7)))
        row = next(line for line in queue.render(snap) if line.startswith("| [B · Lean]"))
        self.assertEqual(row.split(" | ")[1], "1 ready · 2 claimed · 3 in review · 4 blocked"
                         "<br>5 done in 24h · 6 done in 7d |")

    def test_unmatched_and_paused(self):
        snap = read([unit(2, "lean", "Standalone"), unit(549, name="HA-W2"),
                     dict(unit(8, "lean", "Shared"), body="Part of #580 · #31")])
        self.assertEqual(snap["unmatched"], [2])
        self.assertEqual(snap["paused_ready"], [549])
        self.assertEqual(snap["projects"]["580"]["ready"], [8])
        self.assertIn("Outside the tracked projects", "\n".join(queue.render(snap)))

    def test_ha_target_without_parent_and_read_only_audit(self):
        target = "## Target\nLane B · external/higher-algebra"
        worker = dict(unit(77, "lean", "Item"), body=target)
        audit = dict(unit(78, "blueprint", "Audit"), body="## Target\nexternal/higher-algebra")
        held = dict(audit, number=79, body="> **Paused**\n" + audit["body"])
        other = dict(unit(80, "lean", "Related"), body="## Consumers\nexternal/higher-algebra")
        snap = read([worker, audit, held, other])
        self.assertEqual(snap["projects"]["29"]["ready"], [77, 78, 79])
        self.assertEqual(snap["paused_ready"], [79])
        self.assertEqual(snap["unmatched"], [80])
        page = "\n".join(queue.render(snap))
        self.assertIn(f"- On hold {queue.link(79)}\n- Ready {queue.link(77)}, {queue.link(78)}", page)

    def test_source_audit_does_not_resume_the_library(self):
        audit = dict(unit(1392, "blueprint"), body="Part of #1387 · #30")
        snap = read([audit])
        self.assertEqual(snap["projects"]["30"]["ready"], [1392])
        self.assertEqual(snap["paused_ready"], [])
        page = "\n".join(queue.render(snap))
        self.assertIn(f"Library [**Paused**]({queue.URL}/30)", page)
        self.assertIn(queue.link(1387), page)

    def test_synthetic_pause_leaves_shared_compiler_work_eligible(self):
        core = dict(unit(42, "core", "Source correspondence"), body="Part of #30 · #530")
        snap = read([unit(1088), core])
        self.assertEqual(snap["paused_ready"], [1088])
        page = "\n".join(queue.render(snap))
        self.assertIn(f"[**Paused**]({queue.URL}/30)", page)
        self.assertNotIn(f"[**Paused**]({queue.URL}/29", page)
        self.assertIn("Ready [#42]", page)
        self.assertNotIn("On hold [#42]", page)

    def test_reopened_shared_units_aliases_and_pauses(self):
        a = unit(69, tags=("track:03-htt", "track:03-presentability"))
        b = unit(170, tags=("track:03-presentability",))
        ha = unit(549, name="HA-W2")
        snap = read([a, b, ha, dict(a, number=222, pull_request={})], [unit(69, hours=1)])
        self.assertEqual(snap["lanes"]["rzk"]["ready"], 3)
        self.assertEqual(snap["lanes"]["rzk"]["day"], 0)
        self.assertEqual(snap["projects"]["30"]["ready"], [69, 170])
        self.assertEqual(snap["projects"]["530"]["ready"], [69])
        page = "\n".join(queue.render(snap))
        self.assertIn("Paused", page)
        self.assertIn("On hold [#549]", page)
        self.assertIn("No ready or active unit", page)

    def test_declared_parents_and_references_to_readers(self):
        both = dict(unit(689, "core", "Conversion"), body="Part of #530 · #31 · [Track 05](url)")
        one = dict(unit(668, "integrator", "Display"), body="Part of #530 · [Track 05](url). Readers of #29, #30 and #31.")
        indirect = dict(unit(539, "core", "Rules"), body="Part of #5 under #530.")
        snap = read([both, one, indirect])
        self.assertEqual(snap["projects"]["31"]["ready"], [689])
        self.assertEqual(snap["projects"]["530"]["ready"], [539, 668, 689])
        self.assertEqual(snap["lanes"]["core"]["ready"], 2)
        self.assertEqual(snap["projects"]["30"]["ready"], [])

    def test_compiler_coverage_is_separate_from_source_replay(self):
        parser = unit(1091, "core", "Parser")
        cli = dict(unit(1093, "core", "CLI"), body="Part of #1090 · [Track 05](url)\nReuses #530.")
        shared = dict(unit(1100, "core", "Proof"), body="Part of #1090 · #530")
        snap = read([parser, cli, shared])
        compiler = snap["projects"]["1090"]
        self.assertEqual(compiler["progress"], "1/2 acceptance criteria checked · 0/1 child boxes checked")
        self.assertEqual(compiler["ready"], [1091, 1093, 1100])
        self.assertEqual(snap["projects"]["530"]["ready"], [1100])
        self.assertEqual(snap["projects"]["31"]["ready"], [])
        self.assertEqual(snap["lanes"]["core"]["ready"], 3)
        self.assertIn("Standalone synthetic proof compiler #1090", "\n".join(queue.render(snap)))

    def test_language_design_appears_in_both_queues_while_parser_is_blocked(self):
        design = dict(unit(1100, "blueprint", "Binding"), body="Part of #1090 · #530")
        parser = unit(1091, "core", "Parser")
        parser["labels"][-1]["name"] = "status:blocked"
        sample = dict(unit(1103, "blueprint", "Sample"), body="Part of #1090")
        sample["labels"][-1]["name"] = "status:blocked"
        snap = read([design, parser, sample])
        self.assertEqual(snap["projects"]["1090"]["ready"], [1100])
        self.assertEqual(snap["projects"]["1090"]["blocked"], [1091, 1103])
        self.assertEqual(snap["projects"]["530"]["ready"], [1100])
        self.assertEqual(snap["lanes"]["blueprint"]["ready"], 1)

    def test_boundaries_and_stale_parent(self):
        snap = read(closed=[unit(69, hours=0), unit(12, hours=24), unit(11, hours=168),
                            dict(unit(10, hours=1), state_reason="not_planned"), unit(9, hours=-1)])
        row = snap["lanes"]["rzk"]
        self.assertEqual((row["day"], row["week"]), (1, 2))
        self.assertEqual(snap["projects"]["30"]["discrepancies"], [69])

    def test_advice_is_informal_and_scoped(self):
        item = dict(unit(69, "core", name="Rule"), comments=3)
        notes = [dict(id=1, body="<!-- astra-lane-c-note:70 -->"), dict(id=2, body="Just a comment"),
                 dict(id=3, body="<!-- astra-lane-c-note:69 -->\n### Astra · Counterexample · <b>[x](url)")]
        snap = read([item], comments=notes)
        self.assertEqual(len(snap["astra"]), 1)
        self.assertEqual(snap["astra"][0][:2], [69, 3])
        self.assertNotIn("<b>", snap["astra"][0][2])
        self.assertIn("Counterexample", snap["astra"][0][2])
        self.assertEqual(snap["lanes"]["core"]["week"], 0)

    def test_paging_and_incomplete_data(self):
        data = list(queue.pages("issues?state=open", lambda p: [1]*100 if p.endswith("=1") else [2]))
        self.assertEqual(len(data), 101)
        with self.assertRaises(ValueError):
            queue.collect(lambda p: [], END)
        with self.assertRaises(ValueError):
            queue.stage_summary(30, "changed format")

    def test_refresh_failure_and_repeatable_offline_generation(self):
        with TemporaryDirectory() as root:
            root = Path(root)
            cache, out, readme = (root / f for f in ("snapshot", "report", "readme"))
            cache.write_text(json.dumps(read()))
            marker = b"<!-- member-activity:start -->\r\nkeep\r\n<!-- member-activity:end -->"
            readme.write_bytes(marker + b"\r\n" + report.README_START.encode()
                               + b"\r\n" + report.README_END.encode() + b"\r\ntrailing\r\n")
            with patch.multiple(report, SNAPSHOT=cache, OUT=out, README=readme):
                with patch("sys.argv", ["sync_progress.py"]):
                    report.main()
                    expected = [p.read_bytes() for p in (cache, out, readme)]
                    report.main()
                    self.assertEqual(expected, [p.read_bytes() for p in (cache, out, readme)])
                    self.assertTrue(readme.read_bytes().startswith(marker))
                    self.assertTrue(readme.read_bytes().endswith(b"trailing\r\n"))
                with patch("sys.argv", ["sync_progress.py", "--refresh-issues"]), \
                        patch.object(queue, "collect", side_effect=ValueError("missing page")):
                    with self.assertRaises(ValueError):
                        report.main()
                self.assertEqual(expected, [p.read_bytes() for p in (cache, out, readme)])

    def test_dashboard_sections_and_pins(self):
        pin = report.hub_pins()["higher-topos-theory"]
        outside = f"[Other link](https://example.org/higher-topos-theory/blob/{pin}/docs/ledger.csv)\n"
        with TemporaryDirectory() as root:
            out, readme = Path(root) / "progress.md", Path(root) / "README.md"
            prefix = outside + report.README_START
            suffix = report.README_END + "\nTrailing text"
            readme.write_text(prefix + "\n" + suffix, encoding="utf-8")
            with patch.multiple(report, OUT=out, README=readme), patch("sys.argv", ["sync_progress.py"]):
                report.main()
                page = out.read_text(encoding="utf-8")
                summary = readme.read_text(encoding="utf-8")
                self.assertTrue(summary.startswith(prefix))
                self.assertTrue(summary.endswith(suffix))
                for book in ("Higher Topos Theory", "Riehl–Verity", "Cisinski"):
                    self.assertEqual(summary.count(f"| [{book}]("), 1)
                self.assertIn("okf/generated/progress.md#paused-tracks", summary)
                self.assertIn("Higher Algebra in Lean", summary)
                active, paused = page.split("## Paused tracks")
                self.assertIn("Higher Algebra in Lean", active)
                self.assertIn(f"lean-formalizations/tree/{report.hub_pins()['lean-formalizations']}", active)
                self.assertIn(f"higher-algebra/tree/{report.hub_pins()['higher-algebra']}/catalog", active)
                self.assertNotIn("Higher Algebra", paused.split("## Paper-level research tracks")[0])
                self.assertIn("Synthetic Rzk", paused)
                self.assertNotIn("Organization roadmap", page + summary)
                headings = re.findall(r"^## (.+)$", page, re.MULTILINE)
                for title in ("Active priorities", "Paused tracks", "Higher Topos Theory in Lean",
                              "Paper-level research tracks"):
                    self.assertEqual(headings.count(title), 1)

                self.assertEqual(check_okf.check_dashboard_pins(), [])
                for path, original in ((out, page), (readme, summary)):
                    for ledger in (report.LEDGER, report.SCOPE):
                        with self.subTest(path=path, ledger=ledger):
                            link = f"{pin}/{ledger}"
                            before, found, after = original.rpartition(link)
                            self.assertEqual(found, link)
                            stale = before + "0" * 40 + "/" + ledger + after
                            path.write_text(stale, encoding="utf-8")
                            errors = check_okf.check_dashboard_pins()
                            self.assertEqual(len(errors), 1)
                            self.assertIn(path.name, errors[0])
                            self.assertIn(ledger, errors[0])
                            self.assertIn("python scripts/sync_progress.py", errors[0])
                            path.write_text(original, encoding="utf-8")

    def test_book_must_match_pin(self):
        with self.assertRaisesRegex(SystemExit, "differs"):
            report.book_coverage("0" * 40)
