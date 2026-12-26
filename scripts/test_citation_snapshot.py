import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from citation_snapshot import coverage, dependencies, git, mount_urls


class SnapshotTests(unittest.TestCase):
    def test_only_complete_rows_count(self):
        data = b"ref,status\n1,proved\n2,refuted\n3,reused\n4,planned\n5,blocked\n"
        self.assertEqual(coverage(data)["complete"], 2)
        self.assertEqual(coverage(data)["rows"], 5)
        for invalid in [b"1,reused\n", b"6,partial\n"]:
            with self.assertRaises(ValueError):
                coverage(data + invalid)

    def test_resolved_pins_and_sources(self):
        dep = dict(name="«lean-formalizations»", type="git", rev="a" * 40, inputRev="main",
                   url="https://github.com/owner/lib.git", subDir="lib")

        def read(*rows):
            return dependencies(json.dumps({"packages": rows}))

        revisions, sources = read(dep)
        self.assertEqual(revisions, {"lean-formalizations": "a" * 40})
        self.assertEqual(sources, {"lean-formalizations": {"url": dep["url"], "subDir": "lib"}})
        with self.assertRaises(ValueError):
            read(dep, dict(dep, name="lean-formalizations"))
        for fields in [dict(rev="main"), dict(rev="fc4f59e"), dict(rev=None), dict(rev="0"*40),
                       dict(type="path"), dict(url=None), dict(url=" "), dict(name="«»")]:
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                read(dict(dep, **fields))

    def test_original_git_objects_and_sources(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)

            def run(*args):
                return subprocess.check_output(["git", *args], cwd=root)

            run("init", "-q")
            run("config", "user.name", "Snapshot fixture")
            run("config", "user.email", "fixture@example.invalid")

            def commit(url, data):
                (root / ".gitmodules").write_text(
                    f'[submodule "renamed"]\n  path = external/book\n  url = {url}.git\n')
                (root / "ledger.csv").write_bytes(data)
                run("add", ".gitmodules", "ledger.csv")
                tree = run("write-tree").decode().strip()
                return run("commit-tree", tree, "-m", "fixture").decode().strip()

            old = commit("https://github.com/old/repo", b"planned")
            new = commit("https://github.com/new/repo", b"proved")
            run("config", "submodule.renamed.url", "https://github.com/local/override")
            run("replace", old, new)
            path = old + ":ledger.csv"
            self.assertEqual(run("cat-file", "blob", path), b"proved")
            self.assertEqual(git(root, "cat-file", "blob", path), b"planned")
            self.assertEqual(mount_urls(root, old), {"external/book": "https://github.com/old/repo"})
            self.assertEqual(mount_urls(root, new), {"external/book": "https://github.com/new/repo"})
