import json
import unittest

from citation_snapshot import coverage, dependencies


class SnapshotTests(unittest.TestCase):
    def test_only_complete_rows_count(self):
        data = b"ref,status\n1,proved\n2,refuted\n3,reused\n4,planned\n5,blocked\n"
        self.assertEqual(coverage(data)["complete"], 2)
        self.assertEqual(coverage(data)["rows"], 5)
        for invalid in [b"1,reused\n", b"6,partial\n"]:
            with self.assertRaises(ValueError):
                coverage(data + invalid)

    def test_lock_names(self):
        dep = dict(name="«lean-formalizations»", type="git", rev="lock")
        self.assertEqual(dependencies(json.dumps({"packages": [dep]})),
                         {"lean-formalizations": "lock"})
        with self.assertRaises(ValueError):
            dependencies(json.dumps({"packages": [dep, dict(dep, name="lean-formalizations")]}))
