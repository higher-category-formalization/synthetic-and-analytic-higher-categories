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
