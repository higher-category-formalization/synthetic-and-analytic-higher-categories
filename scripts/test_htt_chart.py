import unittest
from datetime import datetime, timedelta
from xml.etree import ElementTree

import htt_chart


class ChartTests(unittest.TestCase):
    def test_jst_boundary_and_last_revision(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                return "97200 new\n54000 midnight\n53999 old"
            return {"old:ledger": "status\nproved\n",
                    "midnight:ledger": "status\nopen\n",
                    "new:ledger": "status\nproved\nreused\nopen\n"}[args[0]]

        rows = htt_chart.revision_counts(git, "new", "ledger")
        midnight = datetime(1970, 1, 2, tzinfo=htt_chart.JST)
        self.assertEqual(rows, [(midnight - timedelta(seconds=1), 1, 1, 1),
                                (midnight, 0, 0, 1),
                                (midnight + timedelta(hours=12), 1, 2, 3)])
        svg = htt_chart.render(rows)
        self.assertIn("440.0,116.0 440.0,336.0 625.0,189.3", svg)
        for label in ("0%", "100%", "66.7%", "33.3%"):
            self.assertIn(f">{label}</text>", svg)

    def test_long_history_keeps_points_and_evenly_spaced_labels(self):
        start = datetime(2026, 12, 10, tzinfo=htt_chart.JST)
        rows = [(start + timedelta(hours=6*i), 1, 2, 3) for i in range(121)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}circle")), 2 * len(rows))
        ticks = [float(t.get("x")) for t in root.findall(".//{*}text") if t.get("y") == "363"]
        self.assertEqual(len(ticks), 11)
        for a, b in zip(ticks, ticks[1:]):
            self.assertAlmostEqual(b - a, 740 * 3 / 31, delta=0.11)

    def test_refutations_grow_downward_without_proof_credit(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                return "54000 new\n32400 old"
            return "status\nproved\n" + ("refuted" if args[0] == "new:ledger" else "planned") + "\n"

        rows = htt_chart.revision_counts(git, "new", "ledger", with_refutations=True)
        self.assertEqual([row[1:] for row in rows], [(1, 1, 2, 0), (1, 1, 2, 1)])
        svg = htt_chart.render(rows)
        edge = ElementTree.fromstring(svg).find(".//{*}polyline")
        self.assertEqual([p.split(",")[1] for p in edge.get("points").split()], ["116.0", "226.0"])
        self.assertIn("Refuted 50.0%", svg)
        self.assertIn("Unresolved gap 0.0%", svg)
        self.assertNotIn("Refuted", htt_chart.render([r[:4] for r in rows]))

    def test_scope_decisions_grow_downward_below_refutations_without_proof_credit(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                if args[-2:] == ("--", "scope"):
                    return "mid\nnew"
                return "90000 new\n60000 mid\n32400 old"
            target = args[0]
            if target == "old:ledger":
                return "ref,status\n1,proved\n2,planned\n3,planned\n4,planned\n"
            if target == "mid:ledger":
                return "ref,status\n1,proved\n2,refuted\n3,planned\n4,planned\n"
            if target == "new:ledger":
                return "ref,status\n1,proved\n2,refuted\n3,proved\n4,planned\n"
            if target == "mid:scope":
                return ("edition,ref\n"
                        "April 2017,1\n"
                        "April 2017,2\n"
                        "April 2017,3\n"
                        "April 2017,3\n"
                        "April 2017,4\n"
                        "Other,4\n")
            if target == "new:scope":
                return "edition,ref\nApril 2017,3\nApril 2017,4\n"
            raise AssertionError(target)

        rows = htt_chart.revision_counts(
            git, "new", "ledger", with_refutations=True, scope_decisions="scope")
        self.assertEqual([r[1:] for r in rows], [
            (1, 1, 4, 0, 0),
            (1, 1, 4, 1, 2),
            (2, 2, 4, 1, 1),
        ])
        svg = htt_chart.render(rows)
        self.assertIn("↓ Refuted 25.0%", svg)
        self.assertIn("Scope decision (clause-level) 25.0%", svg)
        self.assertIn("No decision 0.0%", svg)
        self.assertNotIn("Unresolved gap", svg)
        self.assertIn("without granting proof credit", svg)
        root = ElementTree.fromstring(svg)
        fills = [p.get("fill") for p in root.findall(".//{*}polygon")]
        self.assertEqual(fills, ["#ffdab7", "#e4e4e7", "#e8f1fd"])
        with self.assertRaises(ValueError):
            htt_chart.revision_counts(git, "new", "ledger", scope_decisions="scope")

    def test_incomplete_history(self):
        for result in ("true", ""):
            with self.assertRaises(SystemExit):
                htt_chart.revision_counts(lambda *args: result, "pin", "ledger")

    def test_single_zero_coverage_day(self):
        rows = [(datetime(2026, 12, 10, tzinfo=htt_chart.JST), 0, 0, 1)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}polyline")), 2)
