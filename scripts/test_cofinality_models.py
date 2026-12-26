"""Small semantic controls for the correspondence in comparisons/cofinality.md."""
from itertools import combinations_with_replacement
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "external"


def maps(m, n):
    # The domain and codomain are chains with m and n elements respectively.
    return combinations_with_replacement(range(n), m)


def comma_test(f, n, *, dual=False):
    # In a chain each nonempty comma category here has an initial object.
    return all(any((y <= d if dual else d <= y) for y in f) for d in range(n))


def section_test(f, n):
    # Subterminal presheaves on [n] are initial segments, including the empty one.
    # A section exists iff every value lies in the support. It is then unique.
    return all(all(x < cut for x in range(n)) == all(y < cut for y in f)
               for cut in range(n + 1))


class CofinalityTests(unittest.TestCase):
    def test_both_readings_on_chains(self):
        cases = 0
        for n in range(5):
            for m in range(5):
                for f in maps(m, n):
                    self.assertEqual(comma_test(f, n), section_test(f, n), (f, n))
                    cases += 1
        self.assertEqual(cases, 126)

    def test_direction_and_empty_domain(self):
        for f, expected in [((1,), True), ((0,), False)]:
            self.assertEqual(comma_test(f, 2), expected)
            self.assertNotEqual(comma_test(f, 2, dual=True), expected)
        self.assertTrue(section_test((), 0))
        self.assertFalse(section_test((), 1))

    def test_composition_and_failed_cancellation(self):
        for m in range(5):
            self.assertTrue(comma_test(tuple(range(m)), m))
            for n in range(5):
                for f in maps(m, n):
                    if not comma_test(f, n):
                        continue
                    for k in range(5):
                        for g in maps(n, k):
                            self.assertEqual(comma_test(tuple(g[y] for y in f), k),
                                             comma_test(g, k), (f, g))
        self.assertTrue(comma_test((0, 0), 1))
        self.assertTrue(comma_test((0,), 1))
        self.assertFalse(comma_test((0,), 2))

    def test_connected_is_too_weak(self):
        # Height-one poset with every minimal element below every maximal one.
        edges = {(a, b) for a in (0, 1) for b in (2, 3)}
        vertices = set(range(4))
        seen = {0}
        for _ in vertices:
            seen.update(v for edge in edges if seen.intersection(edge) for v in edge)
        self.assertEqual(seen, vertices)
        self.assertFalse(any(b == c for a, b in edges for c, d in edges))
        self.assertEqual(len(edges) - len(vertices) + 1, 1)  # first Betti number

    def test_mounted_orientations(self):
        # Lexical drift alarms. The finite tests above are independent of the source.
        book = ROOT / "higher-topos-theory/HigherToposTheory/Chapter4"
        rzk = ROOT / "rzk-formalizations/src/categories"
        if not (book.is_dir() and rzk.is_dir()):
            self.skipTest("requires mounted Book and Rzk sources")
        for file, start, stop, needles in [
            (book / "Cofinality.lean", "def IsCofinal ", "theorem isCofinal_iff",
             ["IsRightFibration q", "sectionSpaceRestriction p q"]),
            (book / "QuillenTheoremA.lean", "theorem isCofinal_iff_isWeaklyContractible_pullback",
             ":= by", ["[D.Quasicategory]", "simplicialUndercategoryProjection", "∀ d"]),
            (rzk / "04-pointwise-right-kan-extensions.rzk.md", "#def comma-under\n",
             "#def comma-under-proj", ["hom B b (u a)"]),
            (rzk / "05-quillen-theorem-a.rzk.md", "#def is-final-functor\n",
             "#def", ["is-contravariant B P", "restrict-sections A B u P"]),
            (rzk / "05-quillen-theorem-a.rzk.md", "#def quillen-theorem-A-final\n",
             ":=", ["is-segal B", "FunExt", "ExtExt", "comma-under A B u b"]),
        ]:
            with self.subTest(file=file):
                text = file.read_text()
                self.assertIn(start, text)
                block, sep, _ = text.split(start, 1)[1].partition(stop)
                self.assertTrue(sep)
                for needle in needles:
                    self.assertIn(needle, block)
