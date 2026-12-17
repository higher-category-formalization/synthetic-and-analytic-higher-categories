from datetime import timedelta
import unittest
from test_claim_bot import NOW, make_comment, make_issue
from claim_bot import decide_action, active_claimant, run_event
from claim_expiry import inspect_issue


def bot(body):
    return dict(make_comment(body, "github-actions[bot]", user_type="Bot"),
                id=42, created_at="2026-12-16T08:00:00Z")


class Expiry(unittest.TestCase):
    def setUp(self):
        self.issue = make_issue(["kind:work-unit", "status:ready", "lane:lean"])
        reply = decide_action(self.issue, make_comment("/claim"), [], NOW)["reply"]
        self.history = [bot(reply)]
        self.issue.update(labels=[{"name":"kind:work-unit"}, {"name":"status:claimed"}],
                          comments=1, updated_at="x")
        self.events = []
        self.writes = []

    def api(self, method, path, data=None):
        if method == "POST":
            self.assertTrue(path.endswith("/comments"))
            self.writes.append(data["body"])
        else:
            self.assertEqual(method, "GET")
            if "/events?" in path:
                return self.events
            return self.history if "/comments?" in path else self.issue

    def scan(self, hours=4):
        return inspect_issue(self.api, "org/hub", 1, NOW + timedelta(hours=hours))

    def test_once(self):
        self.assertEqual(self.scan(3), "current")
        self.assertEqual(self.scan(), "flagged")
        self.history.append(bot(self.writes[0]))
        self.assertEqual(self.scan(), "already flagged")
        self.assertEqual(len(self.writes), 1)

    def test_manual(self):
        self.history = [make_comment("Maintainer reassigned this task", assoc="MEMBER")]
        self.assertIn("manual", self.scan())
        self.assertFalse(self.writes)

    def test_relabel(self):
        self.events = [dict(event="labeled", label={"name":"status:claimed"},
                            created_at="2026-12-16T10:00:00Z")]
        self.assertIn("manual", self.scan())
        self.assertFalse(self.writes)

    def test_old_claim_cannot_renew_after_reassignment(self):
        self.events = [dict(event="unlabeled", label={"name":"status:claimed"},
                            created_at="2026-12-16T10:00:00Z")]
        event = {"repository": {"full_name":"org/hub"}, "issue": self.issue,
                 "comment": make_comment("/renew")}
        run_event(event, self.api, NOW + timedelta(hours=3))
        self.assertIn("declined", self.writes[0])

    def test_changed(self):
        self.issue["comments"] += 1
        self.assertIn("changed", self.scan())
        self.assertFalse(self.writes)

    def test_renew(self):
        def renew(user):
            return decide_action(self.issue, make_comment("/renew", user), self.history,
                                 NOW + timedelta(hours=2))["reply"]
        self.assertIn("declined", renew("other"))
        self.history.append(bot(renew("ochachacha")))
        self.assertEqual(self.scan(), "current")

    def test_prose_and_unconfirmed(self):
        for text in ["Claiming", "/claim", self.history[0]["body"]]:
            self.assertIsNone(active_claimant([make_comment(text)]))
