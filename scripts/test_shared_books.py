import unittest
from datetime import date, datetime
from unittest.mock import patch
from xml.etree import ElementTree

import shared_books as books
from htt_chart import JST


class SharedHistoryTests(unittest.TestCase):
    def test_initial_pin(self):
        lines, svg = books.dashboard(books.BASE)
        self.assertIn("11.30%", " ".join(lines))
        self.assertIn("5.19%", " ".join(lines))
        self.assertEqual(len(ElementTree.fromstring(svg).findall(".//{*}polyline")), 8)

    def test_first_actual_day_overrides_estimate(self):
        stamp = int(datetime(2026, 12, 18, 12, tzinfo=JST).timestamp())

        def git(cmd, *args):
            if cmd == "ls-tree":
                return "ledger"
            if cmd == "rev-parse":
                return "false"
            if cmd == "log":
                self.assertEqual(args[-3], "new")
                return f"{stamp} newest\n{stamp-1} older"
            self.assertEqual(args, ("newest:docs/ledgers/rv.csv",))
            return "status\nproved\nreused\nblocked\nplanned\n"

        with patch.object(books, "git", git):
            _, rows, _ = books.history("rv", "new")
        self.assertEqual(len(rows), 9)
        self.assertEqual(rows[-1], (date(2026, 12, 18), 1, 2, 4))

    def test_deleted_ledger_is_not_silently_replaced(self):
        with patch.object(books, "git", side_effect=["", "old commit"]):
            with self.assertRaises(SystemExit):
                books.history("rv", "deleted")
