"""Regression tests for the declaration names shared by inventory and OKF references."""

import unittest

from lean_scan import LEAN_DECL_RE, lean_code


class LeanScanTests(unittest.TestCase):
    def test_qualified_and_attributed_names(self):
        source = """
theorem innerAnodyneExtensions.rlp_pullbackObjObjπ : True := trivial
@[expose] def homOrderHomEquiv := 0
@[simp] protected theorem homOrderHomEquiv_comp : True := trivial
theorem ordinary : True := trivial
"""
        self.assertEqual(LEAN_DECL_RE.findall(lean_code(source)), [
            "innerAnodyneExtensions.rlp_pullbackObjObjπ",
            "homOrderHomEquiv", "homOrderHomEquiv_comp", "ordinary",
        ])

    def test_comments_examples_and_literals(self):
        source = '''
/- /- nested -/
@[simp] theorem hidden : True := trivial
-/
def text := r#"quoted "
theorem hiddenInString : True := trivial"#
-- theorem commentedOut
@[simp] example : True := trivial
lemma visible : True := trivial
'''
        self.assertEqual(LEAN_DECL_RE.findall(lean_code(source)), ["text", "visible"])


if __name__ == "__main__":
    unittest.main()
