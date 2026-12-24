import json
import unittest

import htt_reader as reader


class ReaderTests(unittest.TestCase):
    def test_embedded_payload_is_inert(self):
        data = {"x": "</script><script>attack()"}
        safe = reader.embed("READER_JSON", data)
        self.assertNotIn("<", safe)
        self.assertEqual(json.loads(safe), data)

    def test_only_unique_names_and_real_lines(self):
        loc = reader.declarations([("X.lean", "-- def silent\ndef P := 1\ndef Q := 1"),
                                   ("Y.lean", "def Q := 2")])
        self.assertNotIn("silent", loc)
        src = ("ref,kind,printed_page,status,lean_declarations,notes\n"
               '1.1.1.1,Lemma,2,planned,HigherToposTheory.P | HigherToposTheory.Q,"A\nB"\n'
               "1.1.1.2,Lemma,3,reused,Other.P,\n")
        rows = reader.index(src, loc, {}, {})
        self.assertEqual(rows[0]["names"][0][1], "X.lean#L2")
        self.assertIsNone(rows[0]["names"][1][1])
        self.assertIsNone(rows[1]["names"][0][1])
        self.assertEqual(rows[1]["line"], 4)
        with self.assertRaises(ValueError):
            reader.index(src, loc, {"1.1.1.1": dict(anchor="P", status="proved", related=[])}, {})

    def test_only_source_passage_column(self):
        row = ("| [Hub #3](https://github.com/higher-category-formalization/"
               "synthetic-and-analytic-higher-categories/issues/3) | Prop. 1.2.3.4<br>IAS | 3.4.5.6 |")
        text = "### Jacob Lurie — Higher Topos Theory\n" + row + "\n### Other\n" + row.replace("1.2", "1.3")
        self.assertEqual(reader.reports(text), {"1.2.3.4": {3}})


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.pin = "d" * 40
        self.tree = "c" * 40
        self.row = dict(ref="2.1.2.11", status="refuted", issues=[355])
        self.issue = reader.REPORT_URL + "355"
        self.url = self.issue + "#issuecomment-19"
        self.build = dict(revision="a" * 40, tree=self.tree,
                          url=reader.BASE_URL + "higher-topos-theory/pull/1877")
        self.record = dict(kind="human", issue=355, outcome="supported", url=self.url)
        self.data = dict(pin=self.pin, build=self.build, entries={self.row["ref"]: [self.record]})

    def guide(self, checks):
        return ("### Jacob Lurie — Higher Topos Theory\n" + reader.GUIDE_HEADER + "\n"
                f"| [#355]({self.issue}) | Prop. 2.1.2.11<br>IAS p. 65 | Also 3.1.2.3 | "
                f"{checks} | Personal credit |\n")

    def test_missing_evidence_is_not_a_verdict(self):
        row = dict(ref="1.1.1.1", status="proved", issues=[27])
        self.assertEqual(reader.add_checks([row, self.row], self.pin, self.tree, self.data, {}), self.build)
        self.assertNotIn("checks", row)
        self.assertEqual(self.row["checks"], [self.record])
        self.assertEqual(self.row["status"], "refuted")

    def test_report_scope_and_outcomes(self):
        for outcome in ("supported", "partial", "disputed", "inconclusive"):
            with self.subTest(outcome=outcome):
                evidence = (f"[Machine]({self.issue})<br>[Independent]({self.url})"
                            f"<br>[Human · {outcome}]({self.url})")
                table = self.guide(evidence)
                records = reader.finding_checks(table + "## Other\n" + table.split("\n", 1)[1])
                refs, checks = records[355]
                self.assertEqual(refs, {"2.1.2.11"})
                self.assertEqual([c["kind"] for c in checks], ["lean", "independent", "human"])
                self.assertEqual(checks[-1]["outcome"], outcome)
                self.assertNotIn("Personal credit", str(checks))
                row = dict(self.row)
                reader.add_checks([row], self.pin, self.tree, self.data, records)
                self.assertEqual(row["checks"], checks)
                self.assertEqual(row["issues"], [355])

    def test_guide_can_withdraw_evidence(self):
        findings = reader.finding_checks(self.guide("—"))
        reader.add_checks([self.row], self.pin, self.tree, self.data, findings)
        self.assertNotIn("checks", self.row)
        self.assertFalse(reader.finding_checks(self.guide("—").replace("Checks", "Notes")))

    def test_reject_misleading_or_ambiguous_links(self):
        for link in ("[Machine](javascript:alert)", f"[Human · supported]({self.issue})",
                     f"[Human · disputed]({self.url.replace('/355', '/33')})",
                     f"[Human · supported]({self.url})<br>[Human · partial]({self.url})"):
            with self.subTest(link=link), self.assertRaises(ValueError):
                reader.finding_checks(self.guide(link))

    def test_no_transfer_to_another_book_revision(self):
        self.assertIsNone(reader.add_checks([self.row], "e" * 40, self.tree, self.data, {}))
        self.assertNotIn("checks", self.row)
        with self.assertRaisesRegex(ValueError, "build record"):
            reader.add_checks([self.row], self.pin, "a" * 40, self.data, {})
        with self.assertRaisesRegex(ValueError, "Recheck"):
            reader.highlights({"paths": []})

    def test_github_page_at_its_advertised_pin(self):
        root = reader.ROOT
        guide = json.loads((root / "reader/guides.json").read_text())
        checks = json.loads((root / "reader/checks.json").read_text())
        self.assertEqual(guide["pin"], checks["pin"])
        if not (root / reader.MOUNT / ".git").exists():
            self.skipTest("Book submodule unavailable")
        if guide["pin"] != reader.git(root, "rev-parse", "HEAD:" + reader.MOUNT):
            self.skipTest("The GitHub page is a historical snapshot")
        self.assertEqual(reader.build(markdown=True), (root / "reader/README.md").read_text())
