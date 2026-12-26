"""Offline unit tests for scripts/claim_bot.py."""

from datetime import datetime, timezone
import unittest

import claim_bot as bot

NOW = datetime(2026, 12, 16, 8, 0, 0, tzinfo=timezone.utc)


def make_issue(labels, state="open", body="", number=1884, is_pr=False, title="", author="kotonagusi"):
    issue = {
        "number": number,
        "state": state,
        "title": title,
        "body": body,
        "user": {"login": author, "type": "User"},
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
    def test_release_roles_are_not_worker_claims(self):
        for role in ("lane:integrator", "role:staging", "role:integration"):
            issue = make_issue(["kind:work-unit", "status:ready", role])
            result = bot.decide_action(issue, make_comment("/claim"), [], now=NOW)
            self.assertEqual(result["action"], "reply")
            self.assertIn("batch record", result["reply"])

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

    def test_ha_repository_blocks_ready_and_self_filed_claims_without_track_or_parent(self):
        for title, body in (
            ("[Lane B / HA] Step", "## Target\nexternal/higher-algebra"),
            ("[Lane B] Step", "## Target\n./external/higher-algebra/HASpec"),
            ("[Lane B] Step", "## Target repository\n.\\external\\higher-algebra"),
            ("[Lane B] Step", "## Target\r\nLane B · `higher-algebra`"),
            ("[Lane B] Step", "## Target\n[HA](https://github.com/higher-category-formalization/higher-algebra/tree/main)"),
            ("[Lane B] Step", "- **Repository**: higher-category-formalization/higher-algebra.git"),
            ("[Lane B] Step", "Target repo: external/Higher-Algebra/HASpec"),
            ("[Lane B] Step", "## Repository\nhigher-algebra."),
            ("[Lane B / higher-algebra] Step", ""),
            ("[Lane B] higher-algebra: Step", ""),
        ):
            for labels in ([], ["kind:work-unit", "lane:lean", "status:ready"]):
                with self.subTest(title=title, body=body, labels=labels):
                    issue = make_issue(labels, title=title, body=body, author="alice")
                    result = bot.decide_action(issue, make_comment("/claim", login="alice"), [])
                    self.assertEqual(result["action"], "reply")
                    self.assertIn("#29", result["reply"])
                    self.assertEqual(result["add"], [])
                    self.assertEqual(result["remove"], [])

    def test_ha_references_do_not_block_other_repos_or_read_only_audits(self):
        for body in (
            "## Target\nexternal/higher-topos-theory\n## Consumers\nexternal/higher-algebra",
            "## Target\nexternal/higher-topos-theory\n### Consumers\nexternal/higher-algebra",
            "## Target\nexternal/higher-topos-theory\n- Consumers: external/higher-algebra",
            "## Repository dependencies\nexternal/higher-algebra",
            "## Target\nexternal/higher-topos-theory\n## Consumers\n- Repo: external/higher-algebra",
            "## Direct prerequisites\nhttps://github.com/higher-category-formalization/higher-algebra",
            "## Target\nexternal/higher-algebra-tools",
            "## Target\nexternal/higher-algebra.tools",
            "Repo: other-org/higher-algebra",
        ):
            with self.subTest(body=body):
                issue = make_issue([], title="[Lane B / HTT] Support higher-algebra users", body=body, author="alice")
                self.assertEqual(bot.decide_action(issue, make_comment("/claim", login="alice"), [])["action"], "mutate")
        audit = make_issue([], title="[Lane D] Audit", body="## Target\nexternal/higher-algebra", author="alice")
        self.assertEqual(bot.decide_action(audit, make_comment("/claim", login="alice"), [])["action"], "mutate")

    def test_pause_stops_renewal_but_allows_release(self):
        history = [make_comment("<!-- hcf-claim-bot:claim:alice -->", login="github-actions[bot]", user_type="Bot")]
        for lane, body, reason in (
            ("lane:lean", "## Target\nexternal/higher-algebra", "#29"),
            ("lane:rzk", "", "#30"),
            ("lane:blueprint", "> **Paused**", "explicitly marked paused"),
        ):
            with self.subTest(lane=lane):
                issue = make_issue(["kind:work-unit", lane, "status:claimed"], body=body)
                result = bot.decide_action(issue, make_comment("/renew", login="alice"), history, now=NOW)
                self.assertEqual(result["action"], "reply")
                self.assertIn(reason, result["reply"])
                self.assertNotIn("hcf-claim-bot:claim:", result["reply"])
                release = bot.decide_action(issue, make_comment("/release", login="alice"), history)
                self.assertEqual(release["action"], "mutate")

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
        self.assertEqual(
            bot.decide_action(
                issue,
                make_comment("Claiming that rightMappingComparison is a weak equivalence fails on branch main."),
                [],
            )["action"],
            "ignore",
        )
        self.assertEqual(
            bot.decide_action(
                issue,
                make_comment("Claiming this issue has a typo in the statement."),
                [],
            )["action"],
            "ignore",
        )
        pr = make_issue(["kind:work-unit", "lane:lean", "status:ready"], is_pr=True)
        self.assertEqual(bot.decide_action(pr, make_comment("/claim"), [])["action"], "ignore")

    def test_natural_language_claim_matches_1929_and_case_insensitive_slash(self):
        issue = make_issue(["kind:work-unit", "lane:lean", "status:ready"], number=1929)
        nl_comment = make_comment(
            "Claiming for Lane B (HTT Book) until 2026-12-17T15:00Z. "
            "Branch agent/lean/1929-square on the fork, stacked on Book #267. "
            "This account can't edit labels.",
            login="Dharmavati213",
        )
        res = bot.decide_action(issue, nl_comment, [], now=NOW)
        self.assertEqual(res["action"], "ignore")

        res_upper = bot.decide_action(issue, make_comment("\n  /CLAIM\nLease 4h"), [], now=NOW)
        self.assertEqual(res_upper["action"], "mutate")
        self.assertEqual(res_upper["add"], ["status:claimed"])

    def test_self_filed_external_work_unit_bootstrap_with_existing_lane_like_1929(self):
        issue = make_issue(
            ["lane:lean", "track:02-fibrations"],
            number=1929,
            author="Dharmavati213",
            title="[Lane B / HTT Book] HHR §6.2 square (#1871 unit H2, conditional)",
            body="Part of #1871\n\n## Target\nLane B · higher-topos-theory\n\n## Acceptance\nChecks.",
        )
        comment = make_comment(
            "/claim Branch agent/lean/1929-square on the fork.",
            login="Dharmavati213",
        )
        res = bot.decide_action(issue, comment, [], now=NOW)
        self.assertEqual(res["action"], "mutate")
        self.assertEqual(res["remove"], [])
        self.assertEqual(res["add"], ["kind:work-unit", "status:claimed"])
        self.assertIn("<!-- hcf-claim-bot:claim:Dharmavati213 -->", res["reply"])

    def test_self_filed_external_work_unit_bootstrap_with_zero_labels(self):
        issue = make_issue(
            [],
            number=1930,
            author="Dharmavati213",
            title="[Lane B / HTT Book] Strict fibre lemma",
            body="Part of #1871\n\n## Target\nLane B · higher-topos-theory\n\n## Acceptance\nChecks.",
        )
        res = bot.decide_action(issue, make_comment("/claim\nBranch agent/lean/1930-foo", login="Dharmavati213"), [], now=NOW)
        self.assertEqual(res["action"], "mutate")
        self.assertEqual(res["remove"], [])
        self.assertEqual(res["add"], ["kind:work-unit", "lane:lean", "status:claimed"])

        # Lane C inferred from ## Target when title lacks [Lane C ...]
        issue_c = make_issue(
            [],
            number=1931,
            author="ochachacha",
            title="C1 import resolver edge case",
            body="Part of #1090\n\n## Target\nLane C · rzk-lean-core\n\n## Acceptance\nChecks.",
        )
        res_c = bot.decide_action(issue_c, make_comment("/claim", login="ochachacha"), [], now=NOW)
        self.assertEqual(res_c["action"], "mutate")
        self.assertEqual(res_c["add"], ["kind:work-unit", "lane:core", "status:claimed"])

    def test_self_filed_bootstrap_enforces_author_pauses_and_invariants(self):
        # Non-author external user cannot bootstrap someone else's unlabeled issue
        unlabeled = make_issue(
            ["lane:lean"],
            author="Dharmavati213",
            title="[Lane B / HTT Book] Unit H2",
            body="Part of #1871",
        )
        stranger = bot.decide_action(unlabeled, make_comment("/claim", login="stranger"), [], now=NOW)
        self.assertEqual(stranger["action"], "reply")
        self.assertEqual(stranger["add"], [])

        # Author cannot bootstrap paused Lane A, paused Track 04 HA, Lane E, conflicting kind, or plain discussion
        for bad_issue in (
            make_issue([], author="alice", title="[Lane A / Rzk] New lemma", body="Part of #30"),
            make_issue([], author="alice", title="[Lane B / HA] HA-W1 step", body="Part of #29"),
            make_issue([], author="alice", title="[Lane E / Sync] Integrate PRs", body="Part of #580"),
            make_issue([], author="alice", title="Question about Lake build", body="How do I build this?"),
            make_issue(["kind:policy"], author="alice", title="[Lane B] Policy", body="Part of #580"),
            make_issue(["source:erratum"], author="alice", title="[Lane B] Erratum", body="Part of #580"),
            make_issue(["lane:lean", "lane:core"], author="alice", title="[Lane B] Dual", body="Part of #580"),
            make_issue([], author="alice", title="[Lane B/C] Mixed", body="Part of #580"),
        ):
            res = bot.decide_action(bad_issue, make_comment("/claim", login="alice"), [], now=NOW)
            self.assertEqual(res["action"], "reply", msg=f"Expected decline for {bad_issue['title']}")
            self.assertEqual(res["add"], [])

        # Author CAN bootstrap a read-only Lane D audit touching #29
        ha_audit = make_issue([], author="alice", title="[Lane D / HA audit] Check statement", body="Part of #29")
        res_d = bot.decide_action(ha_audit, make_comment("/claim", login="alice"), [], now=NOW)
        self.assertEqual(res_d["action"], "mutate")
        self.assertEqual(res_d["add"], ["kind:work-unit", "lane:blueprint", "status:claimed"])

    def test_manual_claim_requires_maintainer_without_confirmation(self):
        issue = make_issue(["kind:work-unit", "lane:lean", "status:claimed"], number=1929, author="Dharmavati213")
        history = [
            make_comment(
                "/claim Branch agent/lean/1929-square on the fork.",
                login="Dharmavati213",
            ),
        ]
        ok = bot.decide_action(
            issue,
            make_comment(
                "/in-review https://github.com/higher-category-formalization/higher-topos-theory/pull/268",
                login="Dharmavati213",
            ),
            history,
            now=NOW,
        )
        self.assertEqual(ok["action"], "reply")
        denied = bot.decide_action(issue, make_comment("/release", login="stranger"), history, now=NOW)
        self.assertEqual(denied["action"], "reply")
        self.assertEqual(denied["add"], [])

        # Declined claim by a stranger on a manually claimed issue does NOT make stranger the active claimant
        declined_history = [
            make_comment("/claim", login="stranger"),
            make_comment("<!-- hcf-claim-bot:declined:stranger -->\n@stranger `/claim` declined: already claimed.", login="github-actions[bot]", user_type="Bot"),
        ]
        denied2 = bot.decide_action(issue, make_comment("/release", login="stranger"), declined_history, now=NOW)
        self.assertEqual(denied2["action"], "reply")
        self.assertEqual(denied2["add"], [])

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
