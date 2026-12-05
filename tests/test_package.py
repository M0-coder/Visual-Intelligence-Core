"""Tests for the scoped packaging contract; not a graphics runtime suite."""
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.package_skill import NAME, FILES, build, collect

SOURCE = Path(__file__).resolve().parents[1] / "skills" / NAME


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / NAME
        shutil.copytree(SOURCE, self.root)

    def test_collect(self):
        self.assertEqual(set(collect(self.root)), set(FILES))

    def test_reproducible(self):
        a, b = self.base / "a.zip", self.base / "b.zip"
        self.assertEqual(build(self.root, a), build(self.root, b))
        self.assertEqual(a.read_bytes(), b.read_bytes())

    def test_archive(self):
        out = self.base / "a.zip"
        build(self.root, out)
        with zipfile.ZipFile(out) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.namelist(), [NAME + "/" + n for n in sorted(FILES)])
            self.assertEqual(z.read(NAME + "/SKILL.md"), (self.root / "SKILL.md").read_bytes())

    def test_no_overwrite(self):
        out = self.base / "a.zip"
        out.write_bytes(b"preserve")
        with self.assertRaises(FileExistsError):
            build(self.root, out)
        self.assertEqual(out.read_bytes(), b"preserve")

    def test_extra(self):
        (self.root / "secret.txt").write_text("fixture")
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_missing(self):
        (self.root / FILES[1]).unlink()
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_symlink(self):
        p = self.root / "link"
        try:
            p.symlink_to(self.root / "SKILL.md")
        except OSError as e:
            self.skipTest(str(e))
        with self.assertRaises(ValueError):
            collect(self.root)

    def edit(self, old, new):
        p = self.root / "SKILL.md"
        p.write_bytes(p.read_bytes().replace(old, new, 1))

    def test_name(self):
        self.edit(b"name: visual-intelligence-core", b"name: incorrect")
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_version(self):
        self.edit(b'  version: "0.3.1"', b'  version: "0.0.0"')
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_reference(self):
        self.edit(b"references/activation.md", b"references/absent.md")
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_frontmatter(self):
        self.edit(b"---\n", b"invalid\n")
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_reference_version(self):
        p = self.root / "references/visual-inspection.md"
        p.write_bytes(p.read_bytes().replace(b"0.3.1", b"0.2.0", 1))
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_empty(self):
        (self.root / FILES[1]).write_bytes(b"")
        with self.assertRaises(ValueError):
            collect(self.root)


if __name__ == "__main__":
    unittest.main()
