import unittest
from datetime import datetime, timezone
from unittest.mock import patch
import json

import htt_queue as q


class QueueTests(unittest.TestCase):
    def test_first_pin_even_with_batch_and_rollback(self):
        parents = {"a": [], "b": ["a"], "c": ["a"], "d": ["b", "c"]}
        self.assertEqual(q.first_mounts([(10, "a"), (20, "d"), (30, "b")], parents),
                         {"a": 10, "b": 20, "c": 20, "d": 20})

    def test_intervals_exclude_self_and_late_review(self):
        def t(m):
            return f"2026-12-01T00:0{m}:00Z"
        reviews = [dict(submittedAt=t(m), state=state, author={"login": login})
                   for m, state, login in [(1, "APPROVED", "a"), (4, "APPROVED", "b"),
                                           (2, "COMMENTED", "c"), (7, "APPROVED", "d")]]
        pr = dict(createdAt=t(0), mergedAt=t(5), author={"login": "a"}, mergeCommit={"oid": "x"},
                  reviews=dict(totalCount=4, nodes=reviews))
        self.assertEqual(q.timings(pr, {"x": q.epoch(t(6))}), [300, 120, 120, 60, 60])
        pr["reviews"]["totalCount"] = 101
        self.assertEqual(q.timings(pr, {}), [300, None, None, None, None])
        pr["reviews"] = dict(totalCount=1, nodes=reviews[-1:])
        self.assertEqual(q.timings(pr, {"x": q.epoch(t(4))}), [300, None, None, None, None])

    def test_unknown_and_draft(self):
        p = dict(createdAt="2026-12-01T00:00:00Z", isDraft=True, baseRefName="other",
                 mergeable="UNKNOWN", number=1)
        report = list(q.report([p], [], "hub", "book", {}, datetime(2026, 12, 2, tzinfo=timezone.utc)))
        self.assertIn("| Draft | 0 | 0 | 1 | 1 | 24.0 h |", report)

    @patch("htt_queue.subprocess.check_output")
    def test_detect_moving_page_boundary(self, command):
        def page(more):
            return json.dumps({"data": {"repository": {"pullRequests": {
                "nodes": [{"number": 1}], "totalCount": 2,
                "pageInfo": {"hasNextPage": more, "endCursor": "abc"}}}}})
        command.side_effect = [page(True), page(False)]
        with self.assertRaises(SystemExit):
            q.github(q.QUERY)
