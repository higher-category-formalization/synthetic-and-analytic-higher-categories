import unittest
from datetime import date
from xml.etree import ElementTree

import htt_chart


class ChartTests(unittest.TestCase):
    def test_jst_boundary_and_last_revision(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                return "54001 new\n54000 skipped\n53999 old"
            return {"old:ledger": "status\nproved\n",
                    "new:ledger": "status\nproved\nreused\nopen\n"}[args[0]]

        rows = htt_chart.daily_counts(git, "new", "ledger")
        self.assertEqual(rows, [(date(1970, 1, 1), 1, 1, 1), (date(1970, 1, 2), 1, 2, 3)])
        svg = htt_chart.render(rows)
        self.assertIn("70.0,116.0 810.0,189.3", svg)
        for label in ("0%", "100%", "66.7%", "33.3%"):
            self.assertIn(f">{label}</text>", svg)

    def test_incomplete_history(self):
        for result in ("true", ""):
            with self.assertRaises(SystemExit):
                htt_chart.daily_counts(lambda *args: result, "pin", "ledger")

    def test_single_zero_coverage_day(self):
        rows = [(date(2026, 12, 10), 0, 0, 1)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}polyline")), 2)
