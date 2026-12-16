"""Offline unit tests for scripts/claim_bot.py."""

from datetime import datetime, timezone
import unittest

import claim_bot as bot

NOW = datetime(2026, 12, 16, 8, 0, 0, tzinfo=timezone.utc)


def make_issue(labels, state="open", body="", number=1884, is_pr=False):
    issue = {
        "number": number,
        "state": state,
        "body": body,
        "labels": [{"name": name} for name in labels],
    }
    if is_pr:
        issue["pull_request"] = {}
    return issue


def make_comment(body, login="ochachacha", assoc="NONE", user_type="User"):
    return {
        "body": body,
        "author_association": assoc,
        "user": {"login": login, "type": user_type},
    }


class ClaimBotTest(unittest.TestCase):
    def test_claim_ready_work_unit(self):
        issue = make_issue(["kind:work-unit", "lane:lean", "status:ready"])
        res = bot.decide_action(issue, make_comment("/claim\nLease 4h"), [], now=NOW)
        self.assertEqual(res["action"], "mutate")
        self.assertEqual(res["remove"], ["status:ready"])
        self.assertEqual(res["add"], ["status:claimed"])
        self.assertIn("<!-- hcf-claim-bot:claim:ochachacha -->", res["reply"])
        self.assertIn("2026-12-16T12:00:00Z", res["reply"])

    def test_claim_rejects_already_claimed_or_blocked_or_non_work_unit(self):
        for labels in (
            ["kind:work-unit", "lane:lean", "status:claimed"],
            ["kind:work-unit", "lane:lean", "status:blocked"],
            ["kind:work-unit", "lane:lean", "status:ready", "status:claimed"],
            ["kind:policy", "status:ready"],
        ):
            res = bot.decide_action(make_issue(labels), make_comment("/claim"), [], now=NOW)
            self.assertEqual(res["action"], "reply")
            self.assertEqual(res["add"], [])
            self.assertEqual(res["remove"], [])

    def test_claim_respects_pauses_but_allows_lane_d_audits(self):
        # Lane A (Rzk) is paused
        rzk = make_issue(["kind:work-unit", "lane:rzk", "status:ready"])
        self.assertEqual(bot.decide_action(rzk, make_comment("/claim"), [], now=NOW)["action"], "reply")
        # Track 04 (HA) implementation is paused
        ha_impl = make_issue(["kind:work-unit", "lane:lean", "track:04-ha", "status:ready"])
        self.assertEqual(bot.decide_action(ha_impl, make_comment("/claim"), [], now=NOW)["action"], "reply")
        # Explicit PAUSED banner in body is paused
        paused_banner = make_issue(["kind:work-unit", "lane:lean", "status:ready"], body="> **PAUSED — Subject to #29**")
        self.assertEqual(bot.decide_action(paused_banner, make_comment("/claim"), [], now=NOW)["action"], "reply")
        # Read-only Lane D audit touching track:04-ha (like #1884) IS allowed
        ha_audit = make_issue(["kind:work-unit", "lane:blueprint", "track:04-ha", "status:ready"])
        self.assertEqual(bot.decide_action(ha_audit, make_comment("/claim"), [], now=NOW)["action"], "mutate")

    def test_release_restricted_to_claimant_or_maintainer(self):
        issue = make_issue(["kind:work-unit", "lane:lean", "status:claimed"])
        history = [make_comment("<!-- hcf-claim-bot:claim:ochachacha -->\nClaimed", login="github-actions[bot]", user_type="Bot")]
        # Unrelated external user cannot release someone else's claim
        other = bot.decide_action(issue, make_comment("/release", login="stranger"), history, now=NOW)
        self.assertEqual(other["action"], "reply")
        self.assertEqual(other["add"], [])
        # Original claimant can release (via /release, /unclaim, or /abandon)
        for cmd in ("/release", "/unclaim switching tasks", "/abandon"):
            owner = bot.decide_action(issue, make_comment(cmd, login="ochachacha"), history, now=NOW)
            self.assertEqual(owner["action"], "mutate")
            self.assertEqual(owner["remove"], ["status:claimed"])
            self.assertEqual(owner["add"], ["status:ready"])
        # Maintainer can release even if someone else claimed
        maint = bot.decide_action(issue, make_comment("/release", login="kotonagusi", assoc="MEMBER"), history, now=NOW)
        self.assertEqual(maint["action"], "mutate")

    def test_in_review_requires_valid_org_pr_on_code_lanes_and_allows_draft_on_lane_d(self):
        history = [make_comment("<!-- hcf-claim-bot:claim:ochachacha -->\nClaimed", login="github-actions[bot]", user_type="Bot")]
        lean = make_issue(["kind:work-unit", "lane:lean", "status:claimed"])
        # Missing or foreign PR URL rejected on code lane
        self.assertEqual(bot.decide_action(lean, make_comment("/in-review"), history)["action"], "reply")
        self.assertEqual(bot.decide_action(lean, make_comment("/in-review https://github.com/evil/repo/pull/1"), history)["action"], "reply")
        # Valid Org PR URL accepted and never adds review:adversarial-passed
        ok = bot.decide_action(lean, make_comment("/in-review https://github.com/higher-category-formalization/lean-formalizations/pull/710"), history)
        self.assertEqual(ok["action"], "mutate")
        self.assertEqual(ok["remove"], ["status:claimed"])
        self.assertEqual(ok["add"], ["status:in-review", "review:adversarial-pending"])
        self.assertNotIn("review:adversarial-passed", ok["add"])
        # Lane D allows /in-review without a PR URL
        lane_d = make_issue(["kind:work-unit", "lane:blueprint", "status:claimed"])
        ok_d = bot.decide_action(lane_d, make_comment("/in-review"), history)
        self.assertEqual(ok_d["action"], "mutate")
        self.assertEqual(ok_d["add"], ["status:in-review", "review:adversarial-pending"])

    def test_ignores_bots_prs_and_non_leading_commands(self):
        issue = make_issue(["kind:work-unit", "lane:lean", "status:ready"])
        self.assertEqual(bot.decide_action(issue, make_comment("/claim", user_type="Bot"), [])["action"], "ignore")
        self.assertEqual(bot.decide_action(issue, make_comment("Please run /claim later"), [])["action"], "ignore")
        pr = make_issue(["kind:work-unit", "lane:lean", "status:ready"], is_pr=True)
        self.assertEqual(bot.decide_action(pr, make_comment("/claim"), [])["action"], "ignore")

    def test_run_event_refetches_live_state(self):
        calls = []
        live_issue = make_issue(["kind:work-unit", "lane:lean", "status:claimed"], number=99)

        def fake_api(method, path, payload=None):
            calls.append((method, path, payload))
            if method == "GET" and path.endswith("/issues/99"):
                return live_issue
            if method == "GET" and "/comments?" in path:
                return []
            return None

        event = {
            "repository": {"full_name": "higher-category-formalization/synthetic-and-analytic-higher-categories"},
            "issue": make_issue(["kind:work-unit", "lane:lean", "status:ready"], number=99),
            "comment": make_comment("/claim"),
        }
        res = bot.run_event(event, fake_api, now=NOW)
        self.assertEqual(res["action"], "reply")
        # Must NOT delete or add any labels because live state was already status:claimed
        self.assertFalse(any(m in ("DELETE", "POST") and "/labels" in p for m, p, _ in calls))


if __name__ == "__main__":
    unittest.main()
