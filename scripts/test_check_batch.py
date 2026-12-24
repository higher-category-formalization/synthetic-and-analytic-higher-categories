import json
from pathlib import Path
import unittest

from check_batch import plan


class BatchTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "examples/issue-batch.json"
        self.data = json.loads(path.read_text(encoding="utf-8-sig"))
        self.units = self.data["units"]

    def test_shared_provider_first(self):
        self.units.reverse()
        self.assertEqual(plan(self.data)[0], "demo-P")

    def test_duplicate(self):
        self.units[1]["provides"].append("P")
        with self.assertRaisesRegex(ValueError, "provided by"):
            plan(self.data)

    def test_mounted(self):
        self.data["mounted"].append("P")
        with self.assertRaisesRegex(ValueError, "mounted tree"):
            plan(self.data)

    def test_missing(self):
        self.units.pop(0)
        with self.assertRaisesRegex(ValueError, "missing provider"):
            plan(self.data)

    def test_cycle(self):
        self.units[0]["requires"] = ["Y"]
        with self.assertRaisesRegex(ValueError, "cycle"):
            plan(self.data)

    def test_stale(self):
        self.units[0]["head"] = "a" * 40
        with self.assertRaisesRegex(ValueError, "stale"):
            plan(self.data)

    def test_empty(self):
        self.assertEqual(plan({"mounted": [], "units": []}), [])
