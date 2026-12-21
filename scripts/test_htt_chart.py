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

    def test_incomplete_history(self):
        for result in ("true", ""):
            with self.assertRaises(SystemExit):
                htt_chart.revision_counts(lambda *args: result, "pin", "ledger")

    def test_single_zero_coverage_day(self):
        rows = [(datetime(2026, 12, 10, tzinfo=htt_chart.JST), 0, 0, 1)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}polyline")), 2)
