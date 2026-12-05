"""Tests for identity checks and routing, not graphics performance."""
import types
import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.package_skill import build, NAME

ROOT = Path(__file__).resolve().parents[1] / "skills" / NAME
runtime = types.ModuleType("vic_runtime")
source = ROOT / "scripts/runtime.py"
exec(compile(source.read_bytes(), str(source), "exec"), runtime.__dict__)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.archive = Path(tmp.name) / "skill.zip"
        self.expected = build(ROOT, self.archive)

    def test_identity(self):
        out = runtime.verify(self.archive, self.expected)
        self.assertEqual(out["archive_identity_control_result"], "PASS")
        self.assertEqual(len(out["members"]), 5)
        self.assertEqual(out["native_installation_control_result"], "NOT_VERIFIED")
        self.assertEqual(out["authenticity_control_result"], "NOT_VERIFIED")

    def test_wrong_digest(self):
        with self.assertRaises(ValueError):
            runtime.verify(self.archive, "0" * 64)

    def test_no_digest(self):
        with self.assertRaises(ValueError):
            runtime.verify(self.archive, "")

    def test_extra_member(self):
        with zipfile.ZipFile(self.archive, "a") as z:
            z.writestr("../escape.txt", "bad")
        with self.assertRaises(ValueError):
            runtime.verify(self.archive, runtime.digest(self.archive.read_bytes()))

    def test_discovery_not_execution(self):
        self.assertTrue(all(x["control_result"] == "NOT_VERIFIED" for x in runtime.discover().values()))

    def test_route_fallback(self):
        o = {"webgpu": {"control_result": "FAIL", "context": "lab", "evidence": "log"},
             "canvas2d": {"control_result": "PASS", "context": "lab", "evidence": "log"}}
        out = runtime.route("web_scene", o, "lab")
        self.assertEqual(out["suggested_engine"], "canvas2d")
        self.assertEqual(out["execution_control_result"], "NOT_VERIFIED")

    def test_stale_context(self):
        o = {"webgpu": {"control_result": "PASS", "context": "old", "evidence": "log"}}
        self.assertIsNone(runtime.route("web_scene", o, "new")["suggested_engine"])

    def test_missing_evidence(self):
        o = {"webgpu": {"control_result": "PASS", "context": "lab", "evidence": " "}}
        self.assertIsNone(runtime.route("web_scene", o, "lab")["suggested_engine"])

    def test_no_flat_3d(self):
        o = {"static": {"control_result": "PASS", "context": "lab", "evidence": "log"}}
        self.assertIsNone(runtime.route("editable_3d", o, "lab", True)["suggested_engine"])
        self.assertIsNone(runtime.route("web_scene", o, "lab")["suggested_engine"])
        self.assertEqual(runtime.route("web_scene", o, "lab", True)["suggested_engine"], "static")

    def test_unknown_intent(self):
        with self.assertRaises(ValueError):
            runtime.route("unknown", {}, "lab")

    def test_invalid_observation(self):
        with self.assertRaises(ValueError):
            runtime.route("web_scene", [], "lab")


if __name__ == "__main__":
    unittest.main()
