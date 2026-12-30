import unittest
from xml.etree import ElementTree

import ha_chart


class HigherAlgebraTests(unittest.TestCase):
    def test_review_includes_linked_and_verified(self):
        states = ["draft", "reviewed", "linked", "verified"]
        records = [{"ref": str(i), "state": state} for i, state in enumerate(states)]
        catalog = "ref 0 1 2 3 4".split()
        self.assertEqual(ha_chart.counts(catalog, records), (1, 3, 5))

    def test_reject_invalid_metadata(self):
        record = {"ref": "1", "state": "verified"}
        for records in ([record, record], [dict(record, ref="2")], [dict(record, state="proved")]):
            with self.assertRaises(ValueError):
                ha_chart.counts(["ref", "1"], records)

    def test_pinned_chart(self):
        if not (ha_chart.BOOK / ".git").exists():
            self.skipTest("Higher Algebra is not mounted")
        lines, chart = ha_chart.dashboard("HEAD")
        root = ElementTree.fromstring(chart)
        reviewed, verified = root.findall(".//{*}g[@stroke]")
        self.assertEqual((reviewed.get("stroke"), reviewed.get("stroke-dasharray")), ("#737373", "2 5"))
        self.assertEqual((verified.get("stroke"), verified.get("stroke-dasharray")), ("#155bc4", "none"))
        area = root.find(".//{*}polygon")
        self.assertEqual(area.get("fill"), "#cce2ff")
        points = area.get("points").split()
        self.assertEqual(points[1:-1], verified.find("{*}polyline").get("points").split())
        self.assertTrue(points[0].endswith(",336") and points[-1].endswith(",336"))
        self.assertIn("Reviewed", chart)
        self.assertIn("Verified", chart)
        self.assertNotIn("reused", chart)
        self.assertIn("(ha.svg)", lines[2])
