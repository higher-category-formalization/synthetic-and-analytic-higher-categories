import unittest

from contributor_inbox import collect


class InboxTest(unittest.TestCase):
    def test_unlabelled_fork_and_later_reply(self):
        item = dict(number=1, title="Question", user={"login": "visitor"},
                    updated_at="today", html_url="issue", labels=[], comments=1)

        def get(path):
            route = path.split("?")[0]
            if route.startswith("orgs/"):
                return [{"full_name": "org/child"}]
            if route.endswith("/issues"):
                return [item, dict(item, number=2, pull_request={})]
            if "/issues/" in route:
                return [dict(created_at="today", html_url="reply", user={"login": "visitor"})]
            if route.endswith("/reviews"):
                return [dict(html_url="review", state="APPROVED", commit_id="old")]
            if route.endswith("/comments"):
                return [{"html_url": "thread"}]
            return {"head": {"sha": "new"}}

        issue, pr = collect(get)
        self.assertEqual(issue["last_comment"], "reply")
        self.assertEqual(pr["inline_comments"], ["thread"])
        self.assertFalse(pr["reviews"][0]["current"])
