"""Run from the Hub with python -m unittest discover -s scripts."""

import unittest
from unittest.mock import patch

import rzk_progress as report
import sync_progress


class RzkEvidenceTest(unittest.TestCase):
    def stage_rows(self, pins):
        return [line for line in report.rzk_evidence(pins) if line.startswith("| ")][2:]

    def test_only_upstream_has_positive_evidence(self):
        rows = self.stage_rows({"rzk-shott": report.CORPUS})
        self.assertEqual(len(rows), 5)
        self.assertIn("**Passed**", rows[0])
        self.assertIn(report.CHECK, rows[0])
        self.assertIn(report.RECORD, rows[0])
        for row in rows[1:]:
            self.assertIn("**Unknown**", row)

    def test_missing_changed_or_other_corpus_pin(self):
        for pins in ({}, {"rzk-shott": "0" * 40}, {"rzk-formalizations": report.CORPUS}):
            with self.subTest(pins=pins):
                rows = self.stage_rows(pins)
                self.assertIn("**Unknown**", rows[0])
                self.assertNotIn(report.CHECK, rows[0])

    def test_unresolved_source_comparisons_are_not_complete(self):
        milestones = {name: status for rows in sync_progress.PROJECTS.values()
                      for _, name, status in rows}
        for name in ("Pointwise limits and Kan extensions", "Quillen B for fibration base change"):
            self.assertEqual(milestones[name], "Conditional")
        page = "\n".join(report.rzk_evidence({"rzk-shott": report.CORPUS}))
        self.assertIn(f"{report.ISSUES}/1392", page)
        self.assertIn("Rezk completeness of S", page)
        self.assertIn("`dua`", page)

    def test_incomplete_evidence(self):
        for field in ("CHECK", "RECORD", "PROFILE"):
            with self.subTest(field=field), patch.object(report, field, ""):
                row = self.stage_rows({"rzk-shott": report.CORPUS})[0]
                self.assertIn("**Unknown**", row)
